# Keywords: docker-compose.yml

**File**: `examples/metrics-monitoring/docker-compose.yml`
**Keywords extracted**: 2

---

## Keyword Index

### `container_name`

Occurrences: 1

Context: ...ces:   memcached:     image: memcached:1.6.29     container_name: memcached     ports:       - "11211:11211"     e...

[View in documentation](docker-compose.yml_docs.md)

### `depends_on`

Occurrences: 2

Context: ...318" # otlp http       - "9411:9411" # zipkin     depends_on:       - memcached    grafana:     image: grafana...

[View in documentation](docker-compose.yml_docs.md)

