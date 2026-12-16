# Benchmark: final

2026-12-16T22:16:10+00:00, openai/gpt-4o-mini, 72 requests (24 queries x 3 runs).

Start of the process: search models and index 1.9 s. First request after it (cold): TTFT 4.10 s, total 5.17 s.

| seconds | p50 | p99 | mean |
| --- | --- | --- | --- |
| TTFT | 3.8 | 20.96 | 4.9 |
| end to end | 5.35 | 20.96 | 5.97 |
| stage: model | 3.85 | 13.48 | 4.28 |
| stage: retrieval | 0.03 | 0.32 | 0.05 |
| stage: rerank | 1.25 | 8.46 | 1.63 |
| stage: tools | 0.0 | 0.2 | 0.01 |
| stage: guardrails | 0.0 | 0.01 | 0.0 |

| TTFT by path | requests | p50 | p99 |
| --- | --- | --- | --- |
| streamed as written | 57 | 3.56 | 12.31 |
| checked first, or no text to stream | 15 | 7.22 | 20.96 |

| per request | value |
| --- | --- |
| model calls | 2.42 |
| input tokens (of them cached) | 7213 (6254) |
| output tokens | 172 |
| **USD per 1000 requests, charged by the provider** | **0.716** |
| USD per 1000 requests, by the price list | 1.185 |
| answered by the spare model | 0 |
| not finished normally | 0 |
