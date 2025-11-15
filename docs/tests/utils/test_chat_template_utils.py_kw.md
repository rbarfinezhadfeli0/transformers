# Keywords: test_chat_template_utils.py

**File**: `tests/utils/test_chat_template_utils.py`
**Keywords extracted**: 33

---

## Keyword Index

### `DocstringParsingException`

Occurrences: 3

Context: ..., Optional, Union  from transformers.utils import DocstringParsingException, TypeHintParsingException, get_json_schema   clas...

[View in documentation](test_chat_template_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_chat_template_utils.py_docs.md)

### `JsonSchemaGeneratorTest`

Occurrences: 1

Context: ...TypeHintParsingException, get_json_schema   class JsonSchemaGeneratorTest(unittest.TestCase):     def test_simple_function(...

[View in documentation](test_chat_template_utils.py_docs.md)

### `Literal`

Occurrences: 3

Context: ... the License.  import unittest from typing import Literal, Optional, Union  from transformers.utils import ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...n_schema   class JsonSchemaGeneratorTest(unittest.TestCase):     def test_simple_function(self):         def...

[View in documentation](test_chat_template_utils.py_docs.md)

### `TypeHintParsingException`

Occurrences: 4

Context: ...nsformers.utils import DocstringParsingException, TypeHintParsingException, get_json_schema   class JsonSchemaGeneratorTest(...

[View in documentation](test_chat_template_utils.py_docs.md)

### `expected_schema`

Occurrences: 32

Context: ...n x          schema = get_json_schema(fn)         expected_schema = {             "name": "fn",             "descri...

[View in documentation](test_chat_template_utils.py_docs.md)

### `get_json_schema`

Occurrences: 22

Context: ...stringParsingException, TypeHintParsingException, get_json_schema   class JsonSchemaGeneratorTest(unittest.TestCase...

[View in documentation](test_chat_template_utils.py_docs.md)

### `temperature_format`

Occurrences: 8

Context: ...   def test_enum_extraction(self):         def fn(temperature_format: str):             """             Test function ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_default_arg`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_default_arg(self):         def fn(x: int = 42):             "...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_ellipsis_type_fails`

Occurrences: 1

Context: ...eption):             get_json_schema(fn)      def test_ellipsis_type_fails(self):         def fn(x: tuple[int, ...]):       ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_enum_extraction`

Occurrences: 1

Context: ...eption):             get_json_schema(fn)      def test_enum_extraction(self):         def fn(temperature_format: str):  ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_everything_all_at_once`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_everything_all_at_once(self):         def fn(             x: str, y: Opt...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_literal`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_literal(self):         def fn(             temperature_fo...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_missing_docstring`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_missing_docstring(self):         def fn(x: int):             return...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_missing_param_docstring`

Occurrences: 1

Context: ...eption):             get_json_schema(fn)      def test_missing_param_docstring(self):         def fn(x: int):             """   ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_missing_type_hint`

Occurrences: 1

Context: ...eption):             get_json_schema(fn)      def test_missing_type_hint(self):         def fn(x):             """        ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_multiline_docstring_with_types`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_multiline_docstring_with_types(self):         def fn(x: int, y: int):           ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_multiple_arguments`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_multiple_arguments(self):         def fn(x: int, y: str):           ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_multiple_complex_arguments`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_multiple_complex_arguments(self):         def fn(x: list[Union[int, float]],...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_nested_list`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_nested_list(self):         def fn(x: list[list[Union[str, int...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_no_arguments`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_no_arguments(self):         def fn():             """         ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_optional`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_optional(self):         def fn(x: Optional[int]):         ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_return_none`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_return_none(self):         def fn(x: int) -> None:           ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_return_value`

Occurrences: 1

Context: ...eption):             get_json_schema(fn)      def test_return_value(self):         def fn(x: int) -> int:            ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_return_value_docstring`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_return_value_docstring(self):         def fn(x: int) -> int:            ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_simple_function`

Occurrences: 1

Context: ...onSchemaGeneratorTest(unittest.TestCase):     def test_simple_function(self):         def fn(x: int):             """   ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_single_element_tuple_fails`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_single_element_tuple_fails(self):         def fn(x: tuple[int]):            ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_tuple`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_tuple(self):         def fn(x: tuple[int, str]):       ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `test_union`

Occurrences: 1

Context: ...ual(schema["function"], expected_schema)      def test_union(self):         def fn(x: Union[int, float]):     ...

[View in documentation](test_chat_template_utils.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...from typing import Literal, Optional, Union  from transformers.utils import DocstringParsingException, TypeHintParsing...

[View in documentation](test_chat_template_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...itations under the License.  import unittest from typing import Literal, Optional, Union  from transformer...

[View in documentation](test_chat_template_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest from typing import Literal, Optional, Union  from...

[View in documentation](test_chat_template_utils.py_docs.md)

