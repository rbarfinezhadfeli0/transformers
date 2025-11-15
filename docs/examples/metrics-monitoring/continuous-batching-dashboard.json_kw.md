# Keywords: continuous-batching-dashboard.json

**File**: `examples/metrics-monitoring/continuous-batching-dashboard.json`
**Keywords extracted**: 12

---

## Keyword Index

### `PagedAttentionCache`

Occurrences: 1

Context: ...,             "description": "Memory usage of the PagedAttentionCache",             "fieldConfig": {                 "d...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `active_requests_count`

Occurrences: 1

Context: ...torMode": "builder",                     "expr": "active_requests_count",                     "fullMetaSearch": false,   ...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `batch_fill_percentage_percent_bucket`

Occurrences: 3

Context: ...expr": "histogram_quantile(0.95, sum by(le) (rate(batch_fill_percentage_percent_bucket[$__rate_interval])))",                     "legen...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `decode_prefill_ratio`

Occurrences: 1

Context: ...torMode": "builder",                     "expr": "decode_prefill_ratio",                     "fullMetaSearch": false,   ...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `decode_tokens_processed_total`

Occurrences: 1

Context: ...rMode": "code",                     "expr": "rate(decode_tokens_processed_total[$__rate_interval])",                     "legendF...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `histogram_quantile`

Occurrences: 9

Context: ...editorMode": "code",                     "expr": "histogram_quantile(0.95, sum by(le) (rate(batch_fill_percentage_perc...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `kv_cache_free_memory_bytes`

Occurrences: 1

Context: ...torMode": "builder",                     "expr": "kv_cache_free_memory_bytes",                     "fullMetaSearch": false,   ...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `kv_cache_memory_bytes`

Occurrences: 2

Context: ...torMode": "builder",                     "expr": "kv_cache_memory_bytes",                     "fullMetaSearch": false,   ...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `prefill_tokens_processed_total`

Occurrences: 1

Context: ...rMode": "code",                     "expr": "rate(prefill_tokens_processed_total[$__rate_interval])",                     "legendF...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `request_latency_milliseconds_bucket`

Occurrences: 3

Context: ..."expr": "histogram_quantile(0.5, sum by(le) (rate(request_latency_milliseconds_bucket[$__rate_interval])))",                     "legen...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `ttft_milliseconds_bucket`

Occurrences: 3

Context: ...expr": "histogram_quantile(0.95, sum by(le) (rate(ttft_milliseconds_bucket[$__rate_interval])))",                     "fullM...

[View in documentation](continuous-batching-dashboard.json_docs.md)

### `waiting_requests_count`

Occurrences: 1

Context: ...torMode": "builder",                     "expr": "waiting_requests_count",                     "fullMetaSearch": false,   ...

[View in documentation](continuous-batching-dashboard.json_docs.md)

