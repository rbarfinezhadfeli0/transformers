# Keywords: metrics_example.py

**File**: `examples/metrics-monitoring/metrics_example.py`
**Keywords extracted**: 16

---

## Keyword Index

### `ExampleClass`

Occurrences: 2

Context: ...rt attach_tracer, traced   @attach_tracer() class ExampleClass:     def __init__(self, name):         # The atta...

[View in documentation](metrics_example.py_docs.md)

### `OpenTelemetry`

Occurrences: 1

Context: ...   # Usage: if __name__ == "__main__":     # With OpenTelemetry configured, these will produce traces     example...

[View in documentation](metrics_example.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ed   @attach_tracer() class ExampleClass:     def __init__(self, name):         # The attach_tracer decorato...

[View in documentation](metrics_example.py_docs.md)

### `additional_attributes`

Occurrences: 1

Context: ...me         return value * 2      @traced(         additional_attributes=[             ("name", "object.name", lambda x: x...

[View in documentation](metrics_example.py_docs.md)

### `attach_tracer`

Occurrences: 4

Context: ...# Example usage of the trace and attach_tracer decorators  from transformers.utils.metrics impor...

[View in documentation](metrics_example.py_docs.md)

### `custom_operation`

Occurrences: 1

Context: ... {data} with {self.name}"      @traced(span_name="custom_operation")  # With custom span name     def special_operat...

[View in documentation](metrics_example.py_docs.md)

### `fixed_value`

Occurrences: 1

Context: ...a transform function             ("name", "object.fixed_value", "static_value"),  # Using a fixed value        ...

[View in documentation](metrics_example.py_docs.md)

### `instance`

Occurrences: 1

Context: ... # This method will use the tracer from the class instance     def process_data(self, data):         # This ...

[View in documentation](metrics_example.py_docs.md)

### `operation_with_attributes`

Occurrences: 2

Context: ...),  # Using a fixed value         ]     )     def operation_with_attributes(self):         # This will add the specified attr...

[View in documentation](metrics_example.py_docs.md)

### `process_data`

Occurrences: 2

Context: ...ll use the tracer from the class instance     def process_data(self, data):         # This method is traced and ...

[View in documentation](metrics_example.py_docs.md)

### `span_name`

Occurrences: 1

Context: ...f"Processed {data} with {self.name}"      @traced(span_name="custom_operation")  # With custom span name     ...

[View in documentation](metrics_example.py_docs.md)

### `special_operation`

Occurrences: 2

Context: ...stom_operation")  # With custom span name     def special_operation(self, value):         # Also traced, with a custo...

[View in documentation](metrics_example.py_docs.md)

### `standalone_function`

Occurrences: 2

Context: ...ass, the traced decorator still works @traced def standalone_function(arg1, arg2):     # For functions, a tracer is cre...

[View in documentation](metrics_example.py_docs.md)

### `static_value`

Occurrences: 1

Context: ...ction             ("name", "object.fixed_value", "static_value"),  # Using a fixed value         ]     )     def...

[View in documentation](metrics_example.py_docs.md)

### `test_object`

Occurrences: 1

Context: ...e will produce traces     example = ExampleClass("test_object")     example.process_data("sample")     example....

[View in documentation](metrics_example.py_docs.md)

### `transformers.utils.metrics`

Occurrences: 1

Context: ...e of the trace and attach_tracer decorators  from transformers.utils.metrics import attach_tracer, traced   @attach_tracer() c...

[View in documentation](metrics_example.py_docs.md)

