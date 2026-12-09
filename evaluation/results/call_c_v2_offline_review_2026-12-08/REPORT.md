# Offline Call C preparation and historical transport review

No new API requests were made to create this directory. The four prepared Eden
bundles have unknown mapping validity and unknown expected mappings. They are
input/prompt snapshots, not generated mappings or measured semantic performance.

The 63-row historical_transport_replay.csv changes only acceptance of a single
JSON fence, preserving the original two-array contract. Original outputs and
reported scores are unchanged. Qwen has 18/21 full-valid results, Llama 21/21 and
Gemma 17/21 under this format-only replay. This does not measure the v2 prompt.

See the separate [live pilot report](../call_c_v2_eden_pilot_2026-12-08/REPORT.md)
for the four new v2 responses and their limitations.

Reproduce the preparation and replay without API calls:

```bash
python -m evaluation.call_c_review --output /tmp/call-c-prepared
```
