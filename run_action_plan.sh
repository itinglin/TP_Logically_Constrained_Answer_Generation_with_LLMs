#!/usr/bin/env bash
# Loop 1 action plan: compare four SHACL generation conditions on Hard (fixed naming, 4 models, 3 repeats),
# then score every final bundle the same way with the gold battery (evaluate_shapes.py, held-out seeds).
#
#   A  self gate, prompt v1                    (today's main pipeline)
#   B  gold-gate path at verifier level 2, v1  (PR #38; the LLM's own examples decide)
#   C  self gate, prompt v2 + own mutations    (action plan steps 3 and 4)
#   D  verifier level 2, prompt v2
#   F  as D, the LLM writes a SPEC + rule queries, compile_spec.py writes the SHACL (method 5)
#   G  as D, the LLM writes a SPEC + template calls (method 6)   e.g. CONDITIONS="F G" bash run_action_plan.sh
#   JN  J with the syntax check only
#   DS / JS  as D / J (owl2shacl + clause examples), but with the self gate: no concept list and no mapping
#
# Free naming without a mapping in Loop 1 (self gate): after the loop, call C (MAPPING_MODEL) writes
# final/mapping_<model>.json for the gold score only. Loop 2 does not read that file, and the published
# bundle (loop1_self_dir) never contains it.
#
# Usage (repo root, MAKI_API_KEY set):
#   bash run_action_plan.sh                    # all conditions, then scoring + summary
#   CONDITIONS="A C" bash run_action_plan.sh   # a subset
#   SCORE_ONLY=1 TAG=<tag> bash run_action_plan.sh   # only score the runs of an earlier tag
#   nohup bash run_action_plan.sh > logs/action_plan.out 2>&1 &   # on a server, detached
# Each model runs in its own process; the conditions run one after another.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SHAPES="$ROOT/Shape synthesis loop"
PY="${PY:-$ROOT/.venv/bin/python}"
[ -x "$PY" ] || PY=python3
CONDITIONS="${CONDITIONS:-A B C D}"
MODELS="${MODELS:-maki-chat qwen3.8-27b qwen3.8-27b-short qwen3.8-27b-thinking}"
TAG="${TAG:-plan_$(date +%Y%m%d_%H%M)}"
NAMING="${NAMING:-}"               # "free" to override the configs' fixed naming
DIFFICULTIES="${DIFFICULTIES:-}"   # e.g. "Easy Medium" to override the configs' Hard
MAPPING_MODEL="${MAPPING_MODEL:-qwen3.5-122b}"   # call C, scoring of free-naming runs without a mapping.json
SCORE_ARGS="${SCORE_ARGS:-}"       # e.g. --behaviour-only: ontology differences are listed, the SHACL is still tested
SCORE_JOBS="${SCORE_JOBS:-1}"      # bundles scored at the same time
LOOP1_ROOT="${LOOP1_ROOT:-}"       # publish the bundles under this folder of "Shape synthesis loop"
REPEATS="${REPEATS:-}"             # runs per model, to override the configs' 3
MAX_TOKENS="${MAX_TOKENS:-}"       # completion token limit per reply, also for call C (default: the configs' value, none sent)
PARALLEL_MODELS="${PARALLEL_MODELS:-99}"   # models running at the same time (default: all)
EXTRA=()
[ -n "$LOOP1_ROOT" ] && EXTRA+=(--loop1-root "$LOOP1_ROOT")
[ -n "$NAMING" ] && EXTRA+=(--naming "$NAMING")
[ -n "$MAX_TOKENS" ] && EXTRA+=(--max-tokens "$MAX_TOKENS")
[ -n "$REPEATS" ] && EXTRA+=(--repeats "$REPEATS")
[ -n "$DIFFICULTIES" ] && EXTRA+=(--difficulties $DIFFICULTIES)
LOGS="$ROOT/logs/action_plan/$TAG"
mkdir -p "$LOGS"

# The key may live in ~/.maki_env (one line: export MAKI_API_KEY=...; chmod 600), never in the repo.
if [ -z "${MAKI_API_KEY:-}" ] && [ -f "$HOME/.maki_env" ]; then . "$HOME/.maki_env"; fi
if [ -z "${MAKI_API_KEY:-}" ] && [ -z "${SCORE_ONLY:-}" ]; then
  echo "Set MAKI_API_KEY first." >&2; exit 1
fi

config_of() { ls "$SHAPES"/configs/plan_"$1"_*.toml; }

if [ -z "${SCORE_ONLY:-}" ]; then
  for c in $CONDITIONS; do
    cfg="$(config_of "$c")"
    echo "=== condition $c ($(basename "$cfg")) tag ${TAG}_$c"
    pids=()
    for m in $MODELS; do
      (cd "$SHAPES" && "$PY" shape_loop.py "$cfg" --models "$m" --tag "${TAG}_${c}_${m}" \
        --note "action plan condition $c" ${EXTRA[@]+"${EXTRA[@]}"} > "$LOGS/${c}_${m}.log" 2>&1) &
      pids+=($!)
      if [ "${#pids[@]}" -ge "$PARALLEL_MODELS" ]; then   # this group first, then the next models
        for p in "${pids[@]}"; do wait "$p" || echo "a model run of condition $c failed (see $LOGS)"; done
        pids=()
      fi
    done
    for p in ${pids[@]+"${pids[@]}"}; do wait "$p" || echo "a model run of condition $c failed (see $LOGS)"; done
  done
fi

echo "=== scoring every final bundle with evaluate_shapes.py (seeds 9000-9009) $SCORE_ARGS"
score_one() {
  bundle="$1"
  [ -f "$bundle/evaluation/evaluation.json" ] && return 0
  MAP=()   # free naming: score through call A's own mapping (gold term -> its term)
  if grep -q '"naming": "free"' "$bundle/status.json" 2>/dev/null; then
    if [ -f "$bundle/mapping.json" ]; then
      MAP=(--mapping "$bundle/mapping.json")
    else   # call C, completed from the model's own ontology (align_mapping.py -> mapping_checked.json)
      CALLC="$bundle/mapping_$MAPPING_MODEL.json"
      [ -f "$CALLC" ] || (cd "$ROOT" && "$PY" -m loop_pipeline.answer_loop.mapping_call --bundle "$bundle" \
        --model "$MAPPING_MODEL" --out "$CALLC" ${MAX_TOKENS:+--max-tokens "$MAX_TOKENS"} < /dev/null) >> "$LOGS/mapping.log" 2>&1 || true
      if [ ! -f "$CALLC" ]; then echo "no mapping, not scored: $bundle" >> "$LOGS/score.log"; return 0; fi
      echo "$bundle: $("$PY" "$ROOT/align_mapping.py" --bundle "$bundle" --mapping "$(basename "$CALLC")")" >> "$LOGS/align.log" 2>&1
      MAP=(--mapping "$bundle/mapping_checked.json")
    fi
  fi
  "$PY" "$SHAPES/evaluate_shapes.py" --bundle "$bundle" ${MAP[@]+"${MAP[@]}"} $SCORE_ARGS > "$bundle/score.log" 2>&1 \
    || echo "scoring failed: $bundle" >> "$LOGS/score.log"
}
export -f score_one
export ROOT SHAPES PY LOGS MAPPING_MODEL SCORE_ARGS MAX_TOKENS
for c in $CONDITIONS; do
  for exp in "$SHAPES"/results/*_"${TAG}_${c}"_*; do
    [ -d "$exp" ] && find "$exp" -type d -name final -print0
  done
done | xargs -0 -n 1 -P "$SCORE_JOBS" bash -c 'score_one "$1"' _

"$PY" "$ROOT/summarize_action_plan.py" --tag "$TAG" --out "$LOGS/summary.md"
echo "Summary: $LOGS/summary.md"
