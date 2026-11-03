# Baseline timing audit

Audit target: `results/2026-10-25_0118_baseline/`.

## Finding

The original measurements were not double-counted. The ambiguous `total s` column is the time for
one model to process all ten problems, while each `stats.jsonl` row contains one LLM request's
latency. The old summary did not aggregate those round values by problem and no per-problem
end-to-end timer existed.

The apparent discrepancy between the experiment timestamps and `seconds = 6888.3` is caused by the
Europe/Berlin daylight-saving transition on 2026-10-25. The run crossed the clock change from CEST
to CET, but the old timestamps did not include UTC offsets. The monotonic duration is authoritative:

- experiment duration: 6888.3 seconds;
- sum of the fourteen sequential model batch durations: 6888.2 seconds;
- sum of model LLM durations: 6843.7 seconds.

## Recoverability

The existing baseline has 309 round rows and complete latency data for all 140 model/problem pairs.
Per-round and per-problem LLM times can therefore be recovered without rerunning models. Exact
per-problem end-to-end times cannot be recovered because no start-to-finish problem timer was
recorded.

## Repair

- Keep legacy `seconds` fields for compatibility.
- Add explicit `llm_seconds`, `problem_seconds`, `batch_seconds`, and `wall_seconds` fields.
- Record timezone-aware ISO 8601 timestamps.
- Add a per-problem timing table to generated summaries.
- Read old `seconds` fields as fallbacks, so existing experiment folders remain summarizable.

The original baseline result files are intentionally left unchanged.
