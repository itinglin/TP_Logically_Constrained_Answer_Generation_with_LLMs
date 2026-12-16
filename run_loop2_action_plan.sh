#!/usr/bin/env bash
# Loop 2 (variants C and C+R) on Loop 1 bundle folders, e.g. the verifier-level-2 runs of the action plan
# (condition D, run_action_plan.sh), then the gold score and one summary for all of them.
#
# Usage (repo root; MAKI_API_KEY exported or in ~/.maki_env):
#   bash run_loop2_action_plan.sh DIR [DIR ...]      # these bundle folders (each with status.json)
#   TAG=<tag> bash run_loop2_action_plan.sh          # every verified bundle of an action-plan tag:
#        Shape synthesis loop/results/*_<tag>_<COND>_*/*/Hard/run*/final   (and .../Hard/final)
#        with status.json "verified": true (the level-2 own-examples gate; level3_score is never read)
#
# Environment (all optional):
#   TAG          name of this batch (default: the action-plan tag, else level2_<date>)
#   COND         action-plan condition whose runs are used (default D: verifier level 2, prompt v2)
#   MODELS       Loop 1 models whose bundles are used (default: all found)
#   ANSWER_MODEL model that answers in Loop 2 (default "same": each bundle's own Loop 1 model)
#   VARIANTS     Loop 2 variants: any of C, CR, A (default "C CR")
#   WORDINGS     Hard wordings: pv1 pv2a pv2b pv2c pv3a pv3b (default "pv1", as run_loop2_self.sh)
#   CASES        only these problems, e.g. "hard_001 hard_002" (default: all 20)
#   MAX_ROUNDS   Loop 2 rounds per problem (default 5)
#   ONLY_VERIFIED=0  also pass unverified bundles to the decision (partial runs need MIN_RULES_OK, e.g. 6)
#   MIN_RULES_OK, USE_TRUSTED=1   passed to run_loop2_self.sh (decision / SHACL_trusted.ttl)
#   PARALLEL=0   run the bundles one after another (default: one process per Loop 1 model)
#   PY           Python executable (default .venv/bin/python, else python3)
#   RESULTS_ROOT, LOG_ROOT, ANALYSIS_DIR   other output folders (defaults below)
#
# Smoke run (one wording, 5 problems, both variants; about 10-60 LLM calls per bundle):
#   CASES="hard_001 hard_002 hard_003 hard_004 hard_005" WORDINGS=pv1 MAX_ROUNDS=2 \
#       bash run_loop2_action_plan.sh "Shape synthesis loop/results/<exp>/<model>/Hard/run1/final"
#
# Output
#   loop_pipeline/results_level2/<TAG>/<answer model>/<run folder>/<case>/result.json   (Loop 2)
#   analysis/level2/<TAG>/summary.md, per_run.csv, per_case.csv                         (summary)
#   logs/loop2_level2/<TAG>/                                                             (logs)
set -uo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
SHAPES="$ROOT/Shape synthesis loop"
PY="${PY:-$ROOT/.venv/bin/python}"
[ -x "$PY" ] || PY=python3
COND="${COND:-D}"
TAG="${TAG:-}"
export VARIANTS="${VARIANTS:-C CR}"
export WORDINGS="${WORDINGS:-pv1}"
export CASES="${CASES:-}"
export MAX_ROUNDS="${MAX_ROUNDS:-5}"
ANSWER_MODEL="${ANSWER_MODEL:-same}"
ONLY_VERIFIED="${ONLY_VERIFIED:-1}"

if [ -z "${MAKI_API_KEY:-}" ] && [ -f "$HOME/.maki_env" ]; then . "$HOME/.maki_env"; fi
[ -z "${MAKI_API_KEY:-}" ] && { echo "Set MAKI_API_KEY first (or put it in ~/.maki_env)." >&2; exit 1; }
export MAKI_API_KEY

# The bundle folders: given as arguments, or every bundle of TAG / COND.
BUNDLES=("$@")
if [ ${#BUNDLES[@]} -eq 0 ]; then
  [ -z "$TAG" ] && { echo "usage: bash run_loop2_action_plan.sh DIR [DIR ...]   or   TAG=<tag> bash $0" >&2; exit 1; }
  for b in "$SHAPES"/results/*_"${TAG}_${COND}"_*/*/Hard/run*/final "$SHAPES"/results/*_"${TAG}_${COND}"_*/*/Hard/final; do
    [ -f "$b/status.json" ] && BUNDLES+=("$b")
  done
fi
TAG="${TAG:-level2_$(date +%Y%m%d_%H%M)}"
RESULTS="${RESULTS_ROOT:-loop_pipeline/results_level2/$TAG}"
LOGS="${LOG_ROOT:-logs/loop2_level2/$TAG}"
OUT="${ANALYSIS_DIR:-analysis/level2/$TAG}"
mkdir -p "$LOGS"

# "<model>\t<bundle>" for every bundle that goes on (MODELS filter, verified filter).
LIST="$LOGS/bundles.tsv"
"$PY" - "$ONLY_VERIFIED" "${MODELS:-}" "${BUNDLES[@]}" > "$LIST" <<'PYEOF'
import json, sys
from pathlib import Path
only_verified, models, bundles = sys.argv[1] != "0", sys.argv[2].split(), sys.argv[3:]
for b in bundles:
    status_file = Path(b) / "status.json"
    if not status_file.is_file():
        print(f"skipped (no status.json): {b}", file=sys.stderr)
        continue
    status = json.loads(status_file.read_text(encoding="utf-8"))
    if models and status.get("model") not in models:
        continue
    if only_verified and status.get("verified") is not True:   # the run's own gate, never level3_score
        print(f"skipped (not verified): {b}", file=sys.stderr)
        continue
    print(f"{status.get('model')}\t{Path(b).resolve()}")
PYEOF
N=$(wc -l < "$LIST" | tr -d ' ')
echo "=== $N bundle(s) for Loop 2 (tag $TAG, variants $VARIANTS, wordings $WORDINGS, cases ${CASES:-all 20})"
[ "$N" -eq 0 ] && { echo "No bundle to run." >&2; exit 1; }

run_bundle() {   # $1 Loop 1 model, $2 bundle folder
  local answer="$ANSWER_MODEL"; [ "$answer" = "same" ] && answer="$1"
  local id; id="$(echo "${2#"$SHAPES"/results/}" | tr '/ ' '__')"
  echo "--- $answer on $2"
  LOOP1_BUNDLE="$2" RESULTS_ROOT="$RESULTS" LOG_DIR="$LOGS/$id" PYTHON="$PY" \
    bash "$ROOT/run_loop2_self.sh" "$answer" > "$LOGS/$id.log" 2>&1 \
    || echo "Loop 2 failed or skipped (exit $?): $2 (see $LOGS/$id.log)"
}

if [ "${PARALLEL:-1}" = "0" ]; then
  while IFS=$'\t' read -r model bundle; do run_bundle "$model" "$bundle"; done < "$LIST"
else   # one process per Loop 1 model; the bundles of one model run one after another
  pids=()
  for model in $(cut -f1 "$LIST" | sort -u); do
    awk -F'\t' -v m="$model" '$1 == m' "$LIST" |
      while IFS=$'\t' read -r m bundle; do run_bundle "$m" "$bundle"; done &
    pids+=($!)
  done
  for p in "${pids[@]}"; do wait "$p"; done
fi

# Gold score of everything still pending (run_loop2_self.sh already scores its own runs), then the summary.
echo "=== gold score (rescore_loop2.py) and summary"
"$PY" rescore_loop2.py --results "$RESULTS" >> "$LOGS/rescore.log" 2>&1 || echo "rescore failed (see $LOGS/rescore.log)"
MIN_CASES=20; [ -n "$CASES" ] && MIN_CASES=$(echo $CASES | wc -w | tr -d ' ')
"$PY" summarize_loop2_self.py --root "$RESULTS" --out "$OUT" --by-bundle --min-cases "$MIN_CASES" \
    --title "Loop 2 on Loop 1 bundles ($TAG): C vs C+R" > "$LOGS/summary.log" 2>&1 \
  || { echo "summary failed (see $LOGS/summary.log)"; exit 1; }
echo "Summary: $OUT/summary.md"
