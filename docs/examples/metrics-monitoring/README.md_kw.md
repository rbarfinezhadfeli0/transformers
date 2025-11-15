# Keywords: README.md

**File**: `examples/metrics-monitoring/README.md`
**Keywords extracted**: 14

---

## Keyword Index

### `BatchSpanProcessor`

Occurrences: 2

Context: ...ovider from opentelemetry.sdk.trace.export import BatchSpanProcessor  resource = Resource.create({"service.name": "tra...

[View in documentation](README.md_docs.md)

### `MeterProvider`

Occurrences: 3

Context: ...your script running CB, you will need to create a MeterProvider and TracerProvider as follows:  ```py from opente...

[View in documentation](README.md_docs.md)

### `PeriodicExportingMetricReader`

Occurrences: 2

Context: ...ider from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader from opentelemetry.sdk.resources import Resource ...

[View in documentation](README.md_docs.md)

### `TracerProvider`

Occurrences: 3

Context: ...g CB, you will need to create a MeterProvider and TracerProvider as follows:  ```py from opentelemetry import metr...

[View in documentation](README.md_docs.md)

### `add_span_processor`

Occurrences: 1

Context: ...TracerProvider(resource=resource) tracer_provider.add_span_processor(BatchSpanProcessor(trace_exporter)) trace.set_tra...

[View in documentation](README.md_docs.md)

### `export_interval_millis`

Occurrences: 1

Context: ...s OTEL_EXPORTER_OTLP_METRICS_ENDPOINT env var     export_interval_millis=1000 ) meter_provider = MeterProvider(resource=re...

[View in documentation](README.md_docs.md)

### `meter_provider`

Occurrences: 2

Context: ...NDPOINT env var     export_interval_millis=1000 ) meter_provider = MeterProvider(resource=resource, metric_readers...

[View in documentation](README.md_docs.md)

### `metric_exporter`

Occurrences: 1

Context: ...trace from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter from opentelemetry.expo...

[View in documentation](README.md_docs.md)

### `metric_readers`

Occurrences: 1

Context: ...meter_provider = MeterProvider(resource=resource, metric_readers=[metrics_exporter]) metrics.set_meter_provider(me...

[View in documentation](README.md_docs.md)

### `metrics_exporter`

Occurrences: 2

Context: ...esource.create({"service.name": "transformers"})  metrics_exporter = PeriodicExportingMetricReader(     OTLPMetricEx...

[View in documentation](README.md_docs.md)

### `set_meter_provider`

Occurrences: 1

Context: ...ource, metric_readers=[metrics_exporter]) metrics.set_meter_provider(meter_provider)  trace_exporter = OTLPSpanExporte...

[View in documentation](README.md_docs.md)

### `set_tracer_provider`

Occurrences: 1

Context: ...ocessor(BatchSpanProcessor(trace_exporter)) trace.set_tracer_provider(tracer_provider) ``` ...

[View in documentation](README.md_docs.md)

### `trace_exporter`

Occurrences: 3

Context: ...orter from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter from opentelemetry.sdk.me...

[View in documentation](README.md_docs.md)

### `tracer_provider`

Occurrences: 3

Context: ...# Uses OTEL_EXPORTER_OTLP_TRACES_ENDPOINT env var tracer_provider = TracerProvider(resource=resource) tracer_provid...

[View in documentation](README.md_docs.md)

