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
EXTRA=()
[ -n "$NAMING" ] && EXTRA+=(--naming "$NAMING")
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
    done
    for p in "${pids[@]}"; do wait "$p" || echo "a model run of condition $c failed (see $LOGS)"; done
  done
fi

echo "=== scoring every final bundle with evaluate_shapes.py (seeds 9000-9009)"
for c in $CONDITIONS; do
  for exp in "$SHAPES"/results/*_"${TAG}_${c}"_*; do
    [ -d "$exp" ] || continue
    find "$exp" -type d -name final | while read -r bundle; do
      [ -f "$bundle/evaluation/evaluation.json" ] && continue
      MAP=()   # free naming: score through call A's own mapping (gold term -> its term)
      if grep -q '"naming": "free"' "$bundle/status.json" 2>/dev/null && [ -f "$bundle/mapping.json" ]; then
        MAP=(--mapping "$bundle/mapping.json")
      fi
      "$PY" "$SHAPES/evaluate_shapes.py" --bundle "$bundle" ${MAP[@]+"${MAP[@]}"} >> "$LOGS/score.log" 2>&1 \
        || echo "scoring failed: $bundle" >> "$LOGS/score.log"
    done
  done
done

"$PY" "$ROOT/summarize_action_plan.py" --tag "$TAG" --out "$LOGS/summary.md"
echo "Summary: $LOGS/summary.md"
