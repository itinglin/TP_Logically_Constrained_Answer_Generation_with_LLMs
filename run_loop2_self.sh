#!/bin/bash
# Sprint 2: Loop 2 variants C and C+R (optionally A) on self-gate Loop 1 shapes (Hard), for one model.
# The counterpart of run_loop2_ac.sh, which used the gold-gate shapes.
#
# Usage (from the repo root, MAKI_API_KEY exported; Windows: Git Bash; macOS: prefix caffeinate -i):
#   bash run_loop2_self.sh MODEL                    # existing Loop 1 run -> decision -> C, C+R -> gold evaluation
#   bash run_loop2_self.sh MODEL --with-a           # also variant A (SHACL hidden)
#   NAMING=free bash run_loop2_self.sh MODEL        # Loop 1 shapes with the model's own names (default: fixed)
#   NAMING=free MAPPING_MODEL=qwen3.5-122b bash run_loop2_self.sh MODEL
#                                                   # free naming: after Loop 2, call C writes mapping.json
#                                                   # for the gold evaluation (else it waits for a mapping)
#   RUN_LOOP1=1 bash run_loop2_self.sh MODEL        # run a new Loop 1 first
#   FALLBACK_FROM=qwen3.8-27b-thinking bash run_loop2_self.sh maki-chat
#                                                   # MODEL failed Loop 1: answer with another model's shapes
#   VARIANTS="CR" bash run_loop2_self.sh MODEL     # only some variants: any of C, CR, A (default "C CR",
#                                                   # "C CR A" with --with-a)
#   WORDINGS="pv1 pv2a" bash run_loop2_self.sh MODEL
#   DATASET=heldout bash run_loop2_self.sh MODEL     # the held-out problems (Problem Sets Heldout); default: dev
#   VERBALIZER_MODEL=qwen3.8-27b-thinking bash run_loop2_self.sh MODEL
#                                                   # a second LLM rewrites the raw SHACL report in plain English
#                                                   # (FEEDBACK_MODE raw by default then); output folder gets _verbalizer
#   PYTHON=python3 bash run_loop2_self.sh MODEL     # another Python executable
#   LOOP1_BUNDLE="Shape synthesis loop/Loop1_output_J/qwen3.8-27b-thinking/free/Hard/run1" NAMING=free \
#       bash run_loop2_self.sh maki-chat            # one fixed Loop 1 folder (e.g. setting J), no decision step;
#                                                   # output: loop_pipeline/results_bundle/<bundle model>_<run>/MODEL/
# The models can run in parallel, one terminal each.
#
# Naming
#   fixed  the Loop 1 prompt gives our names (Book, storedOn, capacity, ...); no mapping is needed
#   free   the model chooses its own names in Loop 1. Loop 2 is mapping-first (default since 2026-12-13,
#          --loop-mapping call_b): every answer gives a ### MAPPING from the names of the rules text to its
#          own ontology terms and only its :storedOn placements; the loop adds the problem facts through
#          that mapping and checks them with the Loop 1 SHACL. LOOP_MAPPING=none restores the older own-
#          vocabulary runs (the answer restates every fact, checked with consistency.py). Either way the
#          gold score uses a separate mapping.json written after the run (MAPPING_MODEL = call C, or later
#          with rescore_loop2.py and the evaluation team's mapping)
#
# No gold before the answers: nothing gold-derived is computed until every Loop 2 answer is written.
# Loop 2 runs with --defer-gold (no gold score, not even for logging), and every gold step (call C
# mapping, gold score of the answers and C+R choices, gold evaluation of the shapes) comes after it.
#
# Steps
#   1. Loop 1 (only with RUN_LOOP1=1): self-test gate, NAMING, Hard, 1 run, at most 8 rounds
#      -> Shape synthesis loop/Loop1_output_self/MODEL/NAMING/Hard/<experiment>_r1/
#   D. Decision point (loop1_decision.py, no gold knowledge) on the latest Loop 1 run of MODEL:
#        verified  passed the self-test gate                                          -> Loop 2
#        partial   failed only its own examples, all other checks passed, and at least
#                  MIN_RULES_OK rules agree with their examples                        -> Loop 2 (--allow-unverified)
#        blocked   anything else                                                       -> no Loop 2 (exit code 2),
#                  unless FALLBACK_FROM names a model whose verified shapes MODEL then uses (reported apart)
#      Default MIN_RULES_OK=8: verified runs only (Loop 1 runs offline, so a failed model gets new
#      Loop 1 attempts instead: shape_loop.py --repeats). MIN_RULES_OK=6 lets partial runs through.
#   2. Loop 2 on these shapes: VARIANTS (C, C+R, A); all 20 Hard problems; max 5 rounds; T = 0.7;
#      --defer-gold -> loop_pipeline/results_self[_free]/MODEL/   (fallback: results_self_fallback[_free]/MODEL/)
#   --- all answers written; gold steps only from here on ---
#   3. Free naming: call C writes mapping.json (MAPPING_MODEL; else wait for the evaluation team's mapping)
#   4. Gold score of every final answer and every C+R choice (rescore_loop2.py)
#   5. Gold evaluation of the Loop 1 shapes and of every accepted C+R revision (evaluate_shapes.py)
#      -> <Loop 1 run folder>/evaluation/evaluation.json, <case folder>/revisions/rev<n>/evaluation/
# Afterwards: python summarize_loop2_self.py --root loop_pipeline/results_self[_free] --out analysis/self[_free]

set -o pipefail
MODEL="$1"; shift
[ -z "$MODEL" ] && { echo "usage: bash run_loop2_self.sh MODEL [--with-a]"; exit 1; }
VARIANTS="${VARIANTS:-C CR}"; [ "$1" = "--with-a" ] && VARIANTS="$VARIANTS A"
[ -z "$MAKI_API_KEY" ] && { echo "MAKI_API_KEY is not set"; exit 1; }
NAMING="${NAMING:-fixed}"
case "$NAMING" in fixed) SUFFIX="" ;; free) SUFFIX="_free" ;; *) echo "NAMING must be fixed or free"; exit 1 ;; esac
PY="${PYTHON:-python}"
WORDINGS="${WORDINGS:-pv1}"
ROOT="$(pwd)"
SHAPES="$ROOT/Shape synthesis loop"
LOGS="logs/self${SUFFIX}_$MODEL"
mkdir -p "$LOGS"
log() { echo "=== $(date '+%F %T')  $MODEL ($NAMING naming)  $*" | tee -a "$LOGS/steps.log"; }

# The latest verified Loop 1 run of a model (folder names start with the date and time), or "".
latest_verified() {
  "$PY" - "$SHAPES/Loop1_output_self/$1/$NAMING/Hard" <<'PYEOF'
import json, sys
from pathlib import Path
level = Path(sys.argv[1])
runs = sorted(d for d in level.iterdir() if (d / "status.json").is_file()) if level.is_dir() else []
runs = [d for d in runs if json.loads((d / "status.json").read_text(encoding="utf-8")).get("verified") is True]
print(runs[-1].name if runs else "")
PYEOF
}

# Gold evaluation of one Loop 1 result or revision folder ($1, absolute), unless done before.
# Free naming needs a mapping ($2); without one the step is skipped.
evaluate() {
  [ -f "$1/evaluation/evaluation.json" ] && return 0
  if [ "$NAMING" = "free" ]; then
    [ -z "$2" ] && { log "no mapping for $1: gold evaluation skipped"; return 0; }
    (cd "$SHAPES" && "$PY" evaluate_shapes.py --bundle "$1" --mapping "$2")
  else
    (cd "$SHAPES" && "$PY" evaluate_shapes.py --bundle "$1")
  fi
}

# 1. Loop 1 (opt-in: existing Loop 1 runs are reused by default)
if [ -n "$RUN_LOOP1" ]; then
  log "Loop 1: self-test gate, $NAMING naming, Hard"
  (cd "$SHAPES" && "$PY" shape_loop.py configs/self_gate_hard_4models.toml --models "$MODEL" \
      --naming "$NAMING" --tag "self_${NAMING}_hard_$MODEL") 2>&1 | tee -a "$LOGS/loop1.log"
fi

# D. Decision point (see the header): verified or partial runs go to Loop 2.
SHAPE_MODEL="$MODEL"
OUT="loop_pipeline/results_self${SUFFIX}/$MODEL"
EXTRA=()
if [ -n "$LOOP1_BUNDLE" ]; then
  # One fixed Loop 1 folder (e.g. setting J): it must have passed its own gate; no decision step.
  BUNDLE="$(cd "$LOOP1_BUNDLE" && pwd)" || { echo "LOOP1_BUNDLE not found: $LOOP1_BUNDLE"; exit 1; }
  grep -q '"verified": true' "$BUNDLE/status.json" || { log "LOOP1_BUNDLE did not pass its own gate: no Loop 2"; exit 2; }
  grep -q "\"naming\": \"$NAMING\"" "$BUNDLE/status.json" || { echo "LOOP1_BUNDLE naming is not $NAMING"; exit 1; }
  SHAPE_MODEL="$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8"))["model"])' "$BUNDLE/status.json")"
  OUT="loop_pipeline/results_bundle/${SHAPE_MODEL}_$(basename "$BUNDLE")/$MODEL"
  EXTRA=(--bundle "$BUNDLE")
  RUN="$(basename "$BUNDLE")"
  log "Loop 1 folder: $BUNDLE"
else
read -r DECISION RUN <<< "$("$PY" loop1_decision.py --naming "$NAMING" --model "$MODEL" \
    --min-rules-ok "${MIN_RULES_OK:-8}" --line 2>/dev/null | tail -1)"
log "DECISION: $DECISION ($RUN)"
if [ "$DECISION" = "partial" ]; then
  EXTRA=(--allow-unverified)
elif [ "$DECISION" != "verified" ]; then
  RUN=""
  log "DECISION: $MODEL has no Loop 1 run that may go to Loop 2 -> no Loop 2 with its own shapes"
  if [ -z "$FALLBACK_FROM" ]; then
    log "Loop 2 skipped (report a Loop 1 failure; set FALLBACK_FROM=<model> to answer with its shapes)"
    exit 2
  fi
  SHAPE_MODEL="$FALLBACK_FROM"
  OUT="loop_pipeline/results_self_fallback${SUFFIX}/$MODEL"
  RUN=$(latest_verified "$SHAPE_MODEL")
  if [ -z "$RUN" ]; then
    log "fallback $SHAPE_MODEL has no verified Loop 1 run either: Loop 2 skipped"
    exit 2
  fi
  log "DECISION: fallback, $MODEL answers with the shapes of $SHAPE_MODEL"
fi
BUNDLE="$SHAPES/Loop1_output_self/$SHAPE_MODEL/$NAMING/Hard/$RUN"
fi
mkdir -p "$OUT"
log "Loop 1 run used: $SHAPE_MODEL / $RUN"

# Free naming: mapping-first by default (call B maps the rules' names to its own terms); no gold score
# while Loop 2 runs.
[ "$NAMING" = "free" ] && EXTRA+=(--loop-mapping "${LOOP_MAPPING:-call_b}")
EXTRA+=(--defer-gold)
if [ -n "$VERBALIZER_MODEL" ]; then
  EXTRA+=(--verbalizer-model "$VERBALIZER_MODEL" --feedback-mode "${FEEDBACK_MODE:-raw}")
  OUT="${OUT}_verbalizer"; mkdir -p "$OUT"
elif [ -n "$FEEDBACK_MODE" ]; then
  EXTRA+=(--feedback-mode "$FEEDBACK_MODE")
fi

# 2. Loop 2: C, C+R (and A) on the same shapes
COMMON=(--shape-gate self --naming "$NAMING" --difficulty Hard --all-cases --dataset "${DATASET:-dev}" --model "$MODEL"
        --shape-model "$SHAPE_MODEL" --shape-run "$RUN" --max-rounds 5 --output-dir "$OUT" "${EXTRA[@]}")
for v in $WORDINGS; do
  for variant in $VARIANTS; do
    log "Loop 2 $v $variant"
    case "$variant" in
      C)  "$PY" -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" --variant "$v" ;;
      CR) "$PY" -m loop_pipeline.answer_loop.revision_loop "${COMMON[@]}" --variant "$v" ;;
      A)  "$PY" -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" --variant "$v" --hide-shacl ;;
      *)  log "unknown variant $variant (use C, CR, A)"; continue ;;
    esac 2>&1 | tee -a "$LOGS/${v}_${variant}.log"
  done
done

# ---------- all Loop 2 answers are written; gold steps only from here on ----------

# 3. Free naming: the mapping to the standard names, written after the run (call C)
MAPPING=""
if [ "$NAMING" = "free" ] && [ -n "$MAPPING_MODEL" ]; then
  MAPPING="$BUNDLE/mapping_${MAPPING_MODEL}.json"
  if [ ! -f "$MAPPING" ]; then
    log "call C: $MAPPING_MODEL writes the mapping to the reference ontology"
    "$PY" -m loop_pipeline.answer_loop.mapping_call --bundle "$BUNDLE" --model "$MAPPING_MODEL" \
        2>&1 | tee -a "$LOGS/mapping.log"
  fi
  [ -f "$MAPPING" ] || { log "call C wrote no valid mapping"; MAPPING=""; }
fi

# 4. Gold score of the final answers and of every C+R choice
if [ "$NAMING" = "free" ] && [ -z "$MAPPING" ]; then
  log "no mapping yet: gold score pending (later: python rescore_loop2.py --results $OUT --mapping <mapping.json>)"
else
  log "gold score of the answers"
  RESCORE=(--results "$OUT"); [ -n "$MAPPING" ] && RESCORE+=(--mapping "$MAPPING")
  "$PY" rescore_loop2.py "${RESCORE[@]}" 2>&1 | tee -a "$LOGS/rescore.log"
fi

# 5. Gold evaluation of the Loop 1 shapes and of every accepted C+R revision (shape drift). With free
#    naming the Loop 1 mapping is reused: a revision must keep the existing term names.
log "gold evaluation of the Loop 1 shapes"
evaluate "$BUNDLE" "$MAPPING" 2>&1 | tee -a "$LOGS/evaluate.log"
log "gold evaluation of accepted C+R revisions"
find "$OUT" -path "*/revisions/rev*/status.json" | while read -r status; do
  grep -q '"verified": true' "$status" || continue
  evaluate "$ROOT/$(dirname "$status")" "$MAPPING" >> "$LOGS/evaluate_revisions.log" 2>&1
done
log "done"
