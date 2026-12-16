# Pilot for the Hardest tier (2026-12-16)

Purpose: choose the size of a harder tier before drawing held-out problems, so that the arms are not all at the
ceiling. Difficulty is set by size only (as in ZebraLogic); no problem is selected on model results.
The pilot problems (`generated_data/pilot_instances.csv`, `Problem Sets Pilot/`) are excluded from the held-out set.

Run: maki-chat, own J (run1), variant A, mapping-first, at most 5 rounds, T = 0.7, 10 problems × PV1/PV2a/PV3b.

| Pilot | Size | Final H | Solvable / unsolvable | Round 1 H | Avg rounds |
|---|---|---|---|---|---|
| 1 (pi_001-010) | 20-24 books, 8-10 shelves, 2-3 series | 88.9% | 12/15 · 15/15 | 72.7% | 2.00 |
| 2 (pi_011-020) | 28-32 books, 10-12 shelves, 3-4 series | 75.0% | 9/15 · 15/15 | 23.1% | 2.43 |

Reference, held-out Harder, maki-chat A: final 94.1%, round 1 71.5%.

Pilot 1 was about as hard as Harder (all errors on one problem), so pilot 2 used one size larger. Pilot 2 is in the
target range (final H 70-85%, errors spread over 5 problems, large loop gain), so its size was accepted and
26 Hardest problems (13 solvable, 13 unsolvable) were drawn as ho_067-ho_092 (`generate_hardest.py heldout`).
At this size the exact solver needs very long for some instances; Loop 2 and the scoring re-solve every
problem, so instances it cannot label within 200,000 placements are skipped (deterministic).

Scoring here is a direct check (final `:storedOn` placements + problem facts with the exact rule checker,
UNSOLVABLE with the exact solver), not the full evaluation pipeline; pilot answers are not committed.

    python evaluation/results/pilot_hardest_2026-12-16/score_pilot.py <pilot results>/maki-chat
    python evaluation/results/pilot_hardest_2026-12-16/score_pilot_round1.py <pilot results>/maki-chat \
        Problem_instance_generator/generated_data/pilot_instances.csv
