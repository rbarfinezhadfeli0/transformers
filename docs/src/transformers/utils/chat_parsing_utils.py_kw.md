# Keywords: chat_parsing_utils.py

**File**: `src/transformers/utils/chat_parsing_utils.py`
**Keywords extracted**: 29

---

## Keyword Index

### `ImportError`

Occurrences: 1

Context: ...   if jmespath is None:                     raise ImportError(                         "Chat response schema in...

[View in documentation](chat_parsing_utils.py_docs.md)

### `TypeError`

Occurrences: 11

Context: ... not isinstance(node_content, str):         raise TypeError(             "Schema node got a non-string input,...

[View in documentation](chat_parsing_utils.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...())         if len(groups) > 1:             raise ValueError(f"Regex has multiple unnamed groups!\nGroups: {gr...

[View in documentation](chat_parsing_utils.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...from __future__ import annotations  import json import re  from t...

[View in documentation](chat_parsing_utils.py_docs.md)

### `_parse_re_match`

Occurrences: 4

Context: ...  import jmespath else:     jmespath = None   def _parse_re_match(node_match: re.Match) -> dict | str:     # If the...

[View in documentation](chat_parsing_utils.py_docs.md)

### `allow_non_json`

Occurrences: 4

Context: ...nsform = parser_args.get("transform")             allow_non_json = parser_args.get("allow_non_json", False)       ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...from __future__ import annotations  import json import re  from transformers.utils i...

[View in documentation](chat_parsing_utils.py_docs.md)

### `child_node`

Occurrences: 7

Context: ...e_schema}"                 )             for key, child_node in node_schema["properties"].items():            ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `child_node_content`

Occurrences: 3

Context: ...ode_schema["properties"].items():                 child_node_content = recursive_parse(node_content, node_schema["prop...

[View in documentation](chat_parsing_utils.py_docs.md)

### `has_regex`

Occurrences: 2

Context: ...ation     node_type = node_schema.get("type")     has_regex = "x-regex" in node_schema or "x-regex-iterator" ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `is_jmespath_available`

Occurrences: 2

Context: ...rt json import re  from transformers.utils import is_jmespath_available   if is_jmespath_available():     import jmespath...

[View in documentation](chat_parsing_utils.py_docs.md)

### `item_schema`

Occurrences: 2

Context: ..._schema}"                 )             for item, item_schema in zip(node_content, node_schema["prefixItems"]):...

[View in documentation](chat_parsing_utils.py_docs.md)

### `jmespath`

Occurrences: 7

Context: ...vailable   if is_jmespath_available():     import jmespath else:     jmespath = None   def _parse_re_match(n...

[View in documentation](chat_parsing_utils.py_docs.md)

### `json`

Occurrences: 4

Context: ...from __future__ import annotations  import json import re  from transformers.utils import is_jmes...

[View in documentation](chat_parsing_utils.py_docs.md)

### `mapping_regex`

Occurrences: 2

Context: ...   f"Schema: {node_schema}"             )         mapping_regex = node_schema["x-mapping-regex"]         for patt...

[View in documentation](chat_parsing_utils.py_docs.md)

### `match_groups`

Occurrences: 7

Context: ...dict, node_content, flags=re.DOTALL):             match_groups = _parse_re_match(node_match)             if not ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_content`

Occurrences: 58

Context: ...      return groups[0]   def recursive_parse(     node_content: str | list | dict,     node_schema: dict, ):    ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_match`

Occurrences: 12

Context: ...h else:     jmespath = None   def _parse_re_match(node_match: re.Match) -> dict | str:     # If the regex has ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_regex`

Occurrences: 3

Context: ...          f"Schema: {node_schema}"         )      node_regex = node_schema.get("x-regex")     node_regex_itera...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_regex_iterator`

Occurrences: 3

Context: ...      node_regex = node_schema.get("x-regex")     node_regex_iterator = node_schema.get("x-regex-iterator")     node_re...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_regex_to_dict`

Occurrences: 3

Context: ...terator = node_schema.get("x-regex-iterator")     node_regex_to_dict = node_schema.get("x-regex-key-value")     if nod...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_schema`

Occurrences: 43

Context: ...e_parse(     node_content: str | list | dict,     node_schema: dict, ):     """     This function takes content...

[View in documentation](chat_parsing_utils.py_docs.md)

### `node_type`

Occurrences: 16

Context: ... First, set some vars and do basic validation     node_type = node_schema.get("type")     has_regex = "x-rege...

[View in documentation](chat_parsing_utils.py_docs.md)

### `output_content`

Occurrences: 3

Context: ...pplied after a standard node-regex search         output_content = {}         for node_match in re.finditer(node_r...

[View in documentation](chat_parsing_utils.py_docs.md)

### `parsed_json`

Occurrences: 5

Context: ...on_json", False)             try:                 parsed_json = json.loads(node_content)             except jso...

[View in documentation](chat_parsing_utils.py_docs.md)

### `parsed_schema`

Occurrences: 13

Context: ...if required     if node_type == "object":         parsed_schema = {}         if isinstance(node_content, str):   ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `parser_args`

Occurrences: 4

Context: ...ema: {node_schema}"                 )             parser_args = node_schema.get("x-parser-args", {})           ...

[View in documentation](chat_parsing_utils.py_docs.md)

### `recursive_parse`

Occurrences: 6

Context: ..._match.group(0)}")         return groups[0]   def recursive_parse(     node_content: str | list | dict,     node_sc...

[View in documentation](chat_parsing_utils.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..._ import annotations  import json import re  from transformers.utils import is_jmespath_available   if is_jmespath_ava...

[View in documentation](chat_parsing_utils.py_docs.md)

