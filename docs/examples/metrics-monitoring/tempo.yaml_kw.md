# Keywords: tempo.yaml

**File**: `examples/metrics-monitoring/tempo.yaml`
**Keywords extracted**: 26

---

## Keyword Index

### `OpenTelemetry`

Occurrences: 1

Context: ...                 # the receives all come from the OpenTelemetry collector.  more configuration information can   ...

[View in documentation](tempo.yaml_docs.md)

### `block_retention`

Occurrences: 1

Context: ...left alone normally  compactor:   compaction:     block_retention: 720h                # overall Tempo trace retent...

[View in documentation](tempo.yaml_docs.md)

### `duration_slo`

Occurrences: 4

Context: ...ns+memcached:11211  query_frontend:   search:     duration_slo: 5s     throughput_bytes_slo: 1.073741824e+09    ...

[View in documentation](tempo.yaml_docs.md)

### `external_labels`

Occurrences: 1

Context: ...demo purposes  metrics_generator:   registry:     external_labels:       source: tempo       cluster: docker-compos...

[View in documentation](tempo.yaml_docs.md)

### `filter_server_spans`

Occurrences: 1

Context: ...rator/traces   processor:     local_blocks:       filter_server_spans: false       flush_to_storage: true  storage:   t...

[View in documentation](tempo.yaml_docs.md)

### `flush_to_storage`

Occurrences: 1

Context: ...al_blocks:       filter_server_spans: false       flush_to_storage: true  storage:   trace:     backend: local      ...

[View in documentation](tempo.yaml_docs.md)

### `generate_native_histograms`

Occurrences: 1

Context: ..., local-blocks] # enables metrics generator       generate_native_histograms: both ...

[View in documentation](tempo.yaml_docs.md)

### `http_listen_port`

Occurrences: 1

Context: ...stream_over_http_enabled: true server:   http_listen_port: 3200   log_level: info   cache:   background:   ...

[View in documentation](tempo.yaml_docs.md)

### `local_blocks`

Occurrences: 1

Context: ...ath: /var/tempo/generator/traces   processor:     local_blocks:       filter_server_spans: false       flush_to_...

[View in documentation](tempo.yaml_docs.md)

### `log_level`

Occurrences: 1

Context: ..._enabled: true server:   http_listen_port: 3200   log_level: info   cache:   background:     writeback_gorout...

[View in documentation](tempo.yaml_docs.md)

### `max_block_duration`

Occurrences: 1

Context: ...ensus:       endpoint: "tempo:55678"  ingester:   max_block_duration: 5m               # cut the headblock when this m...

[View in documentation](tempo.yaml_docs.md)

### `max_duration`

Occurrences: 1

Context: ...ace_by_id:     duration_slo: 100ms   metrics:     max_duration: 200h                # maximum duration of a metr...

[View in documentation](tempo.yaml_docs.md)

### `metadata_slo`

Occurrences: 1

Context: ... 5s     throughput_bytes_slo: 1.073741824e+09     metadata_slo:         duration_slo: 5s         throughput_byte...

[View in documentation](tempo.yaml_docs.md)

### `metrics_generator`

Occurrences: 2

Context: ...all Tempo trace retention. set for demo purposes  metrics_generator:   registry:     external_labels:       source: t...

[View in documentation](tempo.yaml_docs.md)

### `query_backend_after`

Occurrences: 1

Context: ...of a metrics query, increase for local setups     query_backend_after: 5m     duration_slo: 5s     throughput_bytes_slo...

[View in documentation](tempo.yaml_docs.md)

### `query_frontend`

Occurrences: 1

Context: ... memcached:       addresses: dns+memcached:11211  query_frontend:   search:     duration_slo: 5s     throughput_by...

[View in documentation](tempo.yaml_docs.md)

### `remote_write`

Occurrences: 1

Context: ...  storage:     path: /var/tempo/generator/wal     remote_write:       - url: http://prometheus:9090/api/v1/write...

[View in documentation](tempo.yaml_docs.md)

### `send_exemplars`

Occurrences: 1

Context: ... url: http://prometheus:9090/api/v1/write         send_exemplars: true   traces_storage:     path: /var/tempo/gene...

[View in documentation](tempo.yaml_docs.md)

### `stream_over_http_enabled`

Occurrences: 1

Context: ...stream_over_http_enabled: true server:   http_listen_port: 3200   log_leve...

[View in documentation](tempo.yaml_docs.md)

### `thrift_binary`

Occurrences: 1

Context: ...  grpc:           endpoint: "tempo:14250"         thrift_binary:           endpoint: "tempo:6832"         thrift_...

[View in documentation](tempo.yaml_docs.md)

### `thrift_compact`

Occurrences: 1

Context: ..._binary:           endpoint: "tempo:6832"         thrift_compact:           endpoint: "tempo:6831"     zipkin:    ...

[View in documentation](tempo.yaml_docs.md)

### `thrift_http`

Occurrences: 1

Context: ...pentelemetry-collector/tree/main/receiver         thrift_http:                   #           endpoint: "tempo:1...

[View in documentation](tempo.yaml_docs.md)

### `throughput_bytes_slo`

Occurrences: 3

Context: ...uery_frontend:   search:     duration_slo: 5s     throughput_bytes_slo: 1.073741824e+09     metadata_slo:         durati...

[View in documentation](tempo.yaml_docs.md)

### `trace_by_id`

Occurrences: 1

Context: ...s         throughput_bytes_slo: 1.073741824e+09   trace_by_id:     duration_slo: 100ms   metrics:     max_durat...

[View in documentation](tempo.yaml_docs.md)

### `traces_storage`

Occurrences: 1

Context: ...:9090/api/v1/write         send_exemplars: true   traces_storage:     path: /var/tempo/generator/traces   processo...

[View in documentation](tempo.yaml_docs.md)

### `writeback_goroutines`

Occurrences: 1

Context: ...3200   log_level: info   cache:   background:     writeback_goroutines: 5   caches:   - roles:     - frontend-search    ...

[View in documentation](tempo.yaml_docs.md)

