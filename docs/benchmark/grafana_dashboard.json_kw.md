# Keywords: grafana_dashboard.json

**File**: `benchmark/grafana_dashboard.json`
**Keywords extracted**: 27

---

## Keyword Index

### `EndTime`

Occurrences: 2

Context: ...formers-benchmarks?orgId=1&from=${StartTime}&to=${EndTime}"     }   ],   "liveNow": true,   "panels": [    ...

[View in documentation](grafana_dashboard.json_docs.md)

### `StartTime`

Occurrences: 2

Context: ...3iyzln9c0a/transformers-benchmarks?orgId=1&from=${StartTime}&to=${EndTime}"     }   ],   "liveNow": true,   "...

[View in documentation](grafana_dashboard.json_docs.md)

### `YlBl`

Occurrences: 10

Context: ...       "color": {             "mode": "continuous-YlBl"           },           "custom": {             "...

[View in documentation](grafana_dashboard.json_docs.md)

### `benchmark_id`

Occurrences: 47

Context: ...ND metadata->>'gpu_name' = '${gpu_name}' ORDER BY benchmark_id DESC LIMIT ${last_n_commits};",           "refId"...

[View in documentation](grafana_dashboard.json_docs.md)

### `commit_id`

Occurrences: 24

Context: ...        "id": "byName",               "options": "commit_id"             },             "properties": [      ...

[View in documentation](grafana_dashboard.json_docs.md)

### `commit_message`

Occurrences: 2

Context: ...        "id": "byName",               "options": "commit_message"             },             "properties": [      ...

[View in documentation](grafana_dashboard.json_docs.md)

### `cpu_util`

Occurrences: 5

Context: ...uery": true,               "rawSql": "SELECT\n  d.cpu_util,\n  d.time\nFROM\n  benchmarks AS b\n  JOIN devic...

[View in documentation](grafana_dashboard.json_docs.md)

### `created_at`

Occurrences: 3

Context: ...' as gpu_name, metadata->>'model_id' as model_id, created_at AS date FROM benchmarks WHERE branch = '${branch}...

[View in documentation](grafana_dashboard.json_docs.md)

### `device_measurements`

Occurrences: 6

Context: ..._util,\n  d.time\nFROM\n  benchmarks AS b\n  JOIN device_measurements AS d ON b.benchmark_id = d.benchmark_id\nWHERE\n ...

[View in documentation](grafana_dashboard.json_docs.md)

### `first_compile_generate_time_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'first_compile_generate_time_secs' AS double precision) AS first_compile_generate_t...

[View in documentation](grafana_dashboard.json_docs.md)

### `first_eager_forward_pass_time_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'first_eager_forward_pass_time_secs' AS double precision) AS first_eager_forward_pass...

[View in documentation](grafana_dashboard.json_docs.md)

### `fourth_compile_generate_time_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'fourth_compile_generate_time_secs' AS double precision) AS fourth_compile_generate_...

[View in documentation](grafana_dashboard.json_docs.md)

### `gpu_mem_megabytes`

Occurrences: 5

Context: ...               {                         "name": "gpu_mem_megabytes",                         "type": "functionParame...

[View in documentation](grafana_dashboard.json_docs.md)

### `gpu_name`

Occurrences: 29

Context: ...        "id": "byName",               "options": "gpu_name"             },             "properties": [      ...

[View in documentation](grafana_dashboard.json_docs.md)

### `gpu_util`

Occurrences: 5

Context: ...               {                         "name": "gpu_util",                         "type": "functionParame...

[View in documentation](grafana_dashboard.json_docs.md)

### `last_n_commits`

Occurrences: 12

Context: ... '${gpu_name}' ORDER BY benchmark_id DESC LIMIT ${last_n_commits};",           "refId": "A",           "sql": {   ...

[View in documentation](grafana_dashboard.json_docs.md)

### `measurement_id`

Occurrences: 2

Context: ...nch = '${branch}' ORDER BY b.benchmark_id DESC, d.measurement_id DESC LIMIT 1;",         "description": "",       ...

[View in documentation](grafana_dashboard.json_docs.md)

### `mem_megabytes`

Occurrences: 5

Context: ...               {                         "name": "mem_megabytes",                         "type": "functionParame...

[View in documentation](grafana_dashboard.json_docs.md)

### `model_id`

Occurrences: 3

Context: ...        "id": "byName",               "options": "model_id"             },             "properties": [      ...

[View in documentation](grafana_dashboard.json_docs.md)

### `model_measurements`

Occurrences: 10

Context: ...b.commit_id, 7), m.time FROM benchmarks as b JOIN model_measurements AS m ON b.benchmark_id = m.benchmark_id WHERE b.b...

[View in documentation](grafana_dashboard.json_docs.md)

### `second_compile_generate_time_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'second_compile_generate_time_secs' AS double precision) AS second_compile_generate_...

[View in documentation](grafana_dashboard.json_docs.md)

### `second_eager_forward_pass_time_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'second_eager_forward_pass_time_secs' AS double precision) AS second_eager_forward_pas...

[View in documentation](grafana_dashboard.json_docs.md)

### `third_compile_generate_time_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'third_compile_generate_time_secs' AS double precision) AS third_compile_generate_t...

[View in documentation](grafana_dashboard.json_docs.md)

### `time_to_first_token_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'time_to_first_token_secs' AS double precision) AS time_to_first_token_secs...

[View in documentation](grafana_dashboard.json_docs.md)

### `time_to_next_token_mean_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'time_to_next_token_mean_secs' AS double precision) AS time_to_next_token_mean_...

[View in documentation](grafana_dashboard.json_docs.md)

### `time_to_second_token_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'time_to_second_token_secs' AS double precision) AS time_to_second_token_sec...

[View in documentation](grafana_dashboard.json_docs.md)

### `time_to_third_token_secs`

Occurrences: 2

Context: ...          "rawSql": "SELECT CAST(m.measurements->'time_to_third_token_secs' AS double precision) AS time_to_third_token_secs...

[View in documentation](grafana_dashboard.json_docs.md)

