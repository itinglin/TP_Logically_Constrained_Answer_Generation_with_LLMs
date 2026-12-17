#!/bin/bash
# Pilot (2026-12-18): G1 + C+R vs J + C on 10 dev problems (hard_001-hard_010), PV1, 3 models.
# Run from the repo root with MAKI_API_KEY exported.
CASES="hard_001 hard_002 hard_003 hard_004 hard_005 hard_006 hard_007 hard_008 hard_009 hard_010"
for m in maki-chat qwen3.8-27b qwen3.8-27b-thinking; do
  G1="Shape synthesis loop/Loop1_output_G1/$m/free/Hard/2026-12-17_2203_G1_syntax_${m}_r1"
  J="Shape synthesis loop/Loop1_output_J/$m/free/Hard/run1"
  LOOP1_BUNDLE="$G1" VARIANTS="CR" CASES="$CASES" WORDINGS="pv1" MAPPING_MODEL=qwen3.5-122b \
    RESULTS_ROOT="loop_pipeline/results_pilot_g1cr/G1_CR" LOG_DIR="logs/pilot_g1cr/G1_CR_$m" \
    bash run_loop2_self.sh "$m" > "logs/pilot_g1cr/G1_CR_$m.txt" 2>&1 &
  LOOP1_BUNDLE="$J" VARIANTS="C" CASES="$CASES" WORDINGS="pv1" MAPPING_MODEL=qwen3.5-122b \
    RESULTS_ROOT="loop_pipeline/results_pilot_g1cr/J_C" LOG_DIR="logs/pilot_g1cr/J_C_$m" \
    bash run_loop2_self.sh "$m" > "logs/pilot_g1cr/J_C_$m.txt" 2>&1 &
done
wait
