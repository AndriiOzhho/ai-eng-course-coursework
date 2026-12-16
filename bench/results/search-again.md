# Benchmark: search-again

2026-12-16T22:53:38+00:00, openai/gpt-4o-mini, 72 requests (24 queries x 3 runs).

Start of the process: search models and index 3.4 s. First request after it (cold): TTFT 4.32 s, total 5.40 s.

| seconds | p50 | p99 | mean |
| --- | --- | --- | --- |
| TTFT | 3.72 | 17.59 | 4.57 |
| end to end | 5.08 | 17.59 | 5.6 |
| stage: model | 3.72 | 10.13 | 4.11 |
| stage: retrieval | 0.04 | 0.2 | 0.04 |
| stage: rerank | 1.28 | 7.24 | 1.44 |
| stage: tools | 0.0 | 0.03 | 0.0 |
| stage: guardrails | 0.0 | 0.01 | 0.0 |

| TTFT by path | requests | p50 | p99 |
| --- | --- | --- | --- |
| streamed as written | 57 | 3.48 | 8.14 |
| checked first, or no text to stream | 15 | 6.66 | 17.59 |

| per request | value |
| --- | --- |
| model calls | 2.39 |
| input tokens (of them cached) | 6989 (5986) |
| output tokens | 171 |
| **USD per 1000 requests, charged by the provider** | **0.702** |
| USD per 1000 requests, by the price list | 1.151 |
| answered by the spare model | 0 |
| not finished normally | 0 |
