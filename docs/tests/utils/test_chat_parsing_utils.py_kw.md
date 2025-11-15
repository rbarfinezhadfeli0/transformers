# Keywords: test_chat_parsing_utils.py

**File**: `tests/utils/test_chat_parsing_utils.py`
**Keywords extracted**: 57

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 8

Context: ...empfile import unittest  from transformers import AutoTokenizer from transformers.testing_utils import require_jm...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `ChatSchemaParserTest`

Occurrences: 1

Context: ... },         },     }, }   @require_jmespath class ChatSchemaParserTest(unittest.TestCase):     def test_schema_save_load...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...ponse_schema = ernie_schema         with tempfile.TemporaryDirectory() as tmpdir:             tokenizer.save_pretraine...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...uire_jmespath class ChatSchemaParserTest(unittest.TestCase):     def test_schema_save_load(self):         # ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `allow_non_json`

Occurrences: 1

Context: ...                               "x-parser-args": {"allow_non_json": True},                                 },      ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `chat_parsing_utils`

Occurrences: 1

Context: ...s import require_jmespath from transformers.utils.chat_parsing_utils import recursive_parse   cohere_schema = {     "t...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `cohere_schema`

Occurrences: 8

Context: ...utils.chat_parsing_utils import recursive_parse   cohere_schema = {     "type": "object",     "properties": {    ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `ernie_schema`

Occurrences: 5

Context: ...           },             },         },     }, }  ernie_schema = {     "type": "object",     "properties": {    ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...hema by default         tokenizer = AutoTokenizer.from_pretrained("hf-internal-testing/tiny-random-gpt2")         t...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `get_current_temperature`

Occurrences: 4

Context: ...check the available tools. There\'s a tool called get_current_temperature which requires a location parameter. Since the us...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `get_current_weather`

Occurrences: 8

Context: ...ent weather in San Francisco, CA. We need to call get_current_weather function. The developer instruction says "Always ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `get_weather`

Occurrences: 4

Context: ...(self):         model_out = '<tool_call>{"name": "get_weather", "arguments": {"city": "Paris"}}</tool_call>'   ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `gpt_oss_schema`

Occurrences: 3

Context: ...           },             },         },     }, }  gpt_oss_schema = {     "type": "object",     "properties": {    ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `greet_user`

Occurrences: 2

Context: ...ne is positive.\n</think>\n\n<tool_call>{"name": "greet_user", "arguments": {"greeting": "Hello! I\'m doing we...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...ls>.+?)</tool_call>)?\s*(?P<content>.+?)?\s*(?:<\|im_end\|>|$)",     "type": "object",     "properties": {...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...out)         tokenized_out = tokenizer(model_out).input_ids         self.assertEqual(tokenizer.parse_response...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `model_out`

Occurrences: 34

Context: ...d("hf-internal-testing/tiny-random-gpt2")         model_out = '<|START_THINKING|>I should call a tool.<|END_T...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `parse_response`

Occurrences: 12

Context: ..._schema         tokenizer_parsed_chat = tokenizer.parse_response(model_out)         self.assertEqual(tokenizer_par...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `parsed_chat`

Occurrences: 31

Context: ...}}\n]<|END_ACTION|><|END_OF_TURN_TOKEN|>'         parsed_chat = recursive_parse(model_out, cohere_schema)      ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `recursive_parse`

Occurrences: 11

Context: ...from transformers.utils.chat_parsing_utils import recursive_parse   cohere_schema = {     "type": "object",     "pr...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `reloaded_tokenizer`

Occurrences: 2

Context: ...    tokenizer.save_pretrained(tmpdir)             reloaded_tokenizer = AutoTokenizer.from_pretrained(tmpdir)         s...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `require_jmespath`

Occurrences: 2

Context: ...oTokenizer from transformers.testing_utils import require_jmespath from transformers.utils.chat_parsing_utils import...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `response_schema`

Occurrences: 7

Context: ...rnal-testing/tiny-random-gpt2")         tokenizer.response_schema = ernie_schema         with tempfile.TemporaryDir...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...out)         tokenized_out = tokenizer(model_out, return_tensors="np").input_ids         self.assertEqual(tokenize...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...oraryDirectory() as tmpdir:             tokenizer.save_pretrained(tmpdir)             reloaded_tokenizer = AutoToke...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `simple_tool`

Occurrences: 7

Context: ...CTION|>[\n    {"tool_call_id": "0", "tool_name": "simple_tool", "parameters": {"temperature_format": "Celsius"}...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `smollm_schema`

Occurrences: 4

Context: ...           },             },         },     }, }  smollm_schema = {     "x-regex": r"(?:<think>\n?(?P<thinking>.+...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `temp_units`

Occurrences: 2

Context: ...nce", "city": "Paris"}]\n</parameter>\n<parameter=temp_units>\ncelsius\n</parameter>\n</function>\n</tool_call...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `temperature_format`

Occurrences: 7

Context: ... "0", "tool_name": "simple_tool", "parameters": {"temperature_format": "Celsius"}}\n]<|END_ACTION|><|END_OF_TURN_TOKEN...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest  from transformers import AutoTok...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_batched_inputs`

Occurrences: 1

Context: ...qual(tokenizer_parsed_chat, parsed_chat)      def test_batched_inputs(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_cohere_template`

Occurrences: 1

Context: ..._response(tokenized_out), [parsed_chat])      def test_cohere_template(self):         model_out = '<|START_THINKING|>I s...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_ernie_template_no_tools`

Occurrences: 1

Context: ...             ],             },         )      def test_ernie_template_no_tools(self):         model_out = "The user just greeted...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_ernie_template_with_tools`

Occurrences: 1

Context: ...             ],             },         )      def test_ernie_template_with_tools(self):         model_out = 'The user is asking ab...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_gpt_oss_template_no_tool_call`

Occurrences: 1

Context: ...             ],             },         )      def test_gpt_oss_template_no_tool_call(self):         model_out = "<|channel|>analysis<|...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_gpt_oss_template_with_tool_call`

Occurrences: 1

Context: ... should work.",             },         )      def test_gpt_oss_template_with_tool_call(self):         model_out = '<|channel|>analysis<|...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_numpy_inputs`

Occurrences: 1

Context: ...[tokenized_out] * 2), [parsed_chat] * 2)      def test_numpy_inputs(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_qwen3_tool_calls`

Occurrences: 1

Context: ...ome examples.',             },         )      def test_qwen3_tool_calls(self):         model_out = '<tool_call>\n<functio...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_schema_save_load`

Occurrences: 1

Context: ... ChatSchemaParserTest(unittest.TestCase):     def test_schema_save_load(self):         # Has no schema by default        ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_smollm_template_thinking_and_tool_call`

Occurrences: 1

Context: ...ovide answer.",             },         )      def test_smollm_template_thinking_and_tool_call(self):         model_out = '<think>\nOkay, the us...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_smollm_template_thinking_no_tool_call`

Occurrences: 1

Context: ...             ],             },         )      def test_smollm_template_thinking_no_tool_call(self):         model_out = '<think>\nOkay, the us...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_smollm_template_tool_call_no_thinking`

Occurrences: 1

Context: ...             ],             },         )      def test_smollm_template_tool_call_no_thinking(self):         model_out = '<tool_call>{"name": "...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_tensor_inputs`

Occurrences: 1

Context: ..._response(tokenized_out), [parsed_chat])      def test_tensor_inputs(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_token_id_inputs`

Occurrences: 1

Context: ...nse([model_out] * 2), [parsed_chat] * 2)      def test_token_id_inputs(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `test_tokenizer_method`

Occurrences: 1

Context: ...tokenizer.response_schema, ernie_schema)      def test_tokenizer_method(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ansformers import AutoTokenizer from transformers.testing_utils import require_jmespath from transformers.utils.c...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tokenized_out`

Occurrences: 8

Context: ...hat = tokenizer.parse_response(model_out)         tokenized_out = tokenizer(model_out).input_ids         self.ass...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tokenizer_parsed_chat`

Occurrences: 2

Context: ...tokenizer.response_schema = cohere_schema         tokenizer_parsed_chat = tokenizer.parse_response(model_out)         sel...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tool_call`

Occurrences: 14

Context: ..."tool_calls": {             "x-regex-iterator": "<tool_call>(.*?)</tool_call>",             "type": "array", ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tool_call_id`

Occurrences: 6

Context: ...l a tool.<|END_THINKING|><|START_ACTION|>[\n    {"tool_call_id": "0", "tool_name": "simple_tool", "parameters": ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tool_calls`

Occurrences: 13

Context: ...NKING\|>(.*?)(?:<\|END_THINKING\|>|$)"},         "tool_calls": {             "x-regex": r"<\|START_ACTION\|>(....

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `tool_name`

Occurrences: 7

Context: ...nsform": "[*].{type: 'function', function: {name: tool_name, arguments: parameters}}"             },         ...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e License.  import tempfile import unittest  from transformers import AutoTokenizer from transformers.testing_ut...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...test  from transformers import AutoTokenizer from transformers.testing_utils import require_jmespath from transformers.utils.c...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `transformers.utils.chat_parsing_utils`

Occurrences: 1

Context: ...ormers.testing_utils import require_jmespath from transformers.utils.chat_parsing_utils import recursive_parse   cohere_schema = {     "t...

[View in documentation](test_chat_parsing_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ations under the License.  import tempfile import unittest  from transformers import AutoTokenizer from tran...

[View in documentation](test_chat_parsing_utils.py_docs.md)

