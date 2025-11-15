# Keywords: chat_template_utils.py

**File**: `src/transformers/utils/chat_template_utils.py`
**Keywords extracted**: 124

---

## Keyword Index

### `AssistantTracker`

Occurrences: 3

Context: ...using `pip install jinja2`."         )      class AssistantTracker(Extension):         # This extension is used to t...

[View in documentation](chat_template_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import AutoTokenizer     >>> from transformers.utils import get_json_s...

[View in documentation](chat_template_utils.py_docs.md)

### `CallBlock`

Occurrences: 2

Context: ...lf, parser: jinja2.parser.Parser) -> jinja2.nodes.CallBlock:             lineno = next(parser.stream).lineno ...

[View in documentation](chat_template_utils.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...mport re import types from collections.abc import Callable from contextlib import contextmanager from copy i...

[View in documentation](chat_template_utils.py_docs.md)

### `DocstringParsingException`

Occurrences: 3

Context: ...ng type hints to generate JSON schemas"""   class DocstringParsingException(Exception):     """Exception raised for errors in...

[View in documentation](chat_template_utils.py_docs.md)

### `EvalContext`

Occurrences: 1

Context: ...f _generation_support(self, context: jinja2.nodes.EvalContext, caller: jinja2.runtime.Macro) -> str:           ...

[View in documentation](chat_template_utils.py_docs.md)

### `Extension`

Occurrences: 2

Context: ...e():     import jinja2     from jinja2.ext import Extension     from jinja2.sandbox import ImmutableSandboxed...

[View in documentation](chat_template_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](chat_template_utils.py_docs.md)

### `Image`

Occurrences: 3

Context: ...a2 = None  if is_vision_available():     from PIL.Image import Image  if is_torch_available():     from t...

[View in documentation](chat_template_utils.py_docs.md)

### `ImmutableSandboxedEnvironment`

Occurrences: 3

Context: ...t import Extension     from jinja2.sandbox import ImmutableSandboxedEnvironment else:     jinja2 = None  if is_vision_available()...

[View in documentation](chat_template_utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...):     if not is_jinja_available():         raise ImportError(             "apply_chat_template requires jinja2...

[View in documentation](chat_template_utils.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...return _get_json_schema_type(hint)         except KeyError:             raise TypeHintParsingException(     ...

[View in documentation](chat_template_utils.py_docs.md)

### `PIL.Image`

Occurrences: 1

Context: ...jinja2 = None  if is_vision_available():     from PIL.Image import Image  if is_torch_available():     from t...

[View in documentation](chat_template_utils.py_docs.md)

### `TemplateError`

Occurrences: 1

Context: ...ception(message):         raise jinja2.exceptions.TemplateError(message)      def tojson(x, ensure_ascii=False, i...

[View in documentation](chat_template_utils.py_docs.md)

### `Tensor`

Occurrences: 2

Context: ...e  if is_torch_available():     from torch import Tensor   BASIC_TYPES = (int, float, str, bool, Any, type...

[View in documentation](chat_template_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...isinstance(document, dict):                 raise TypeError("Documents should be a list of dicts with 'title'...

[View in documentation](chat_template_utils.py_docs.md)

### `TypeHintParsingException`

Occurrences: 7

Context: ...n\s*(.*?)[\n\s]*(Raises:|\Z)", re.DOTALL)   class TypeHintParsingException(Exception):     """Exception raised for errors in...

[View in documentation](chat_template_utils.py_docs.md)

### `UnionType`

Occurrences: 2

Context: ...  )      elif origin is Union or (hasattr(types, "UnionType") and origin is types.UnionType):         # Recur...

[View in documentation](chat_template_utils.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...   if self.is_active():                     raise ValueError("AssistantTracker should not be reused before clo...

[View in documentation](chat_template_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d chat         tags = {"generation"}          def __init__(self, environment: ImmutableSandboxedEnvironment)...

[View in documentation](chat_template_utils.py_docs.md)

### `_compile_jinja_template`

Occurrences: 2

Context: ...endered_chat, generation_indices   @lru_cache def _compile_jinja_template(chat_template):     if not is_jinja_available(): ...

[View in documentation](chat_template_utils.py_docs.md)

### `_convert_type_hints_to_json_schema`

Occurrences: 2

Context: ...y due to a custom class or object: ", hint)   def _convert_type_hints_to_json_schema(func: Callable) -> dict:     type_hints = get_typ...

[View in documentation](chat_template_utils.py_docs.md)

### `_generation_support`

Occurrences: 2

Context: ...  return jinja2.nodes.CallBlock(self.call_method("_generation_support"), [], [], body).set_lineno(lineno)          @jin...

[View in documentation](chat_template_utils.py_docs.md)

### `_get_json_schema_type`

Occurrences: 3

Context: ...sing docstrings to generate JSON schemas"""   def _get_json_schema_type(param_type: type) -> dict[str, str]:     type_map...

[View in documentation](chat_template_utils.py_docs.md)

### `_parse_type_hint`

Occurrences: 6

Context: ...mapping.get(param_type, {"type": "object"})   def _parse_type_hint(hint: str) -> dict:     origin = get_origin(hint)...

[View in documentation](chat_template_utils.py_docs.md)

### `_render_with_assistant_indices`

Occurrences: 2

Context: ...rn {"type": "function", "function": output}   def _render_with_assistant_indices(     compiled_template, messages, tools, document...

[View in documentation](chat_template_utils.py_docs.md)

### `activate_tracker`

Occurrences: 4

Context: ...dices = []     with compiled_template.environment.activate_tracker(rendered_blocks, generation_indices):         for...

[View in documentation](chat_template_utils.py_docs.md)

### `add_generation_prompt`

Occurrences: 9

Context: ...rue,     >>>     return_tensors="pt",     >>>     add_generation_prompt=True     >>> )     >>> # The formatted chat can n...

[View in documentation](chat_template_utils.py_docs.md)

### `all_generation_indices`

Occurrences: 3

Context: ...'title' and 'text' keys!")      rendered = []     all_generation_indices = []     continue_final_message_tag = "CONTINUE_F...

[View in documentation](chat_template_utils.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...179 x 4571?"}]     >>> formatted_chat = tokenizer.apply_chat_template(     >>>     messages,     >>>     tools=[multipl...

[View in documentation](chat_template_utils.py_docs.md)

### `arg_type`

Occurrences: 4

Context: ...ls can be listed in typing.Literal.")             arg_type = _get_json_schema_type(type(arg)).get("type")   ...

[View in documentation](chat_template_utils.py_docs.md)

### `args_dict`

Occurrences: 3

Context: ...s = args_split_re.findall(docstring_args)         args_dict = {match[0]: re.sub(r"\s*\n+\s*", " ", match[1].s...

[View in documentation](chat_template_utils.py_docs.md)

### `args_match`

Occurrences: 3

Context: ...tion_match = description_re.search(docstring)     args_match = args_re.search(docstring)     returns_match = r...

[View in documentation](chat_template_utils.py_docs.md)

### `args_re`

Occurrences: 2

Context: ...LL) # Extracts the Args: block from the docstring args_re = re.compile(r"\n\s*Args:\n\s*(.*?)[\n\s]*(Return...

[View in documentation](chat_template_utils.py_docs.md)

### `args_split_re`

Occurrences: 2

Context: ... Splits the Args: block into individual arguments args_split_re = re.compile(     r""" (?:^|\n)  # Match the star...

[View in documentation](chat_template_utils.py_docs.md)

### `args_types`

Occurrences: 6

Context: ...PES = (int, float, str, bool, type(None))         args_types = []         for arg in args:             if type...

[View in documentation](chat_template_utils.py_docs.md)

### `call_method`

Occurrences: 1

Context: ...e)             return jinja2.nodes.CallBlock(self.call_method("_generation_support"), [], [], body).set_lineno(...

[View in documentation](chat_template_utils.py_docs.md)

### `chat_template`

Occurrences: 6

Context: ...     >>>     tools=[multiply_schema],     >>>     chat_template="tool_use",     >>>     return_dict=True,     >>>...

[View in documentation](chat_template_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...t inspect import json import re import types from collections.abc import Callable from contextlib import contextman...

[View in documentation](chat_template_utils.py_docs.md)

### `compiled_template`

Occurrences: 7

Context: ...output}   def _render_with_assistant_indices(     compiled_template, messages, tools, documents, add_generation_promp...

[View in documentation](chat_template_utils.py_docs.md)

### `content_block`

Occurrences: 5

Context: ...inal_message, (list, tuple)):                 for content_block in reversed(final_message):                     i...

[View in documentation](chat_template_utils.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...t types from collections.abc import Callable from contextlib import contextmanager from copy import deepcopy f...

[View in documentation](chat_template_utils.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...ctions.abc import Callable from contextlib import contextmanager from copy import deepcopy from datetime import da...

[View in documentation](chat_template_utils.py_docs.md)

### `continue_final_message`

Occurrences: 5

Context: ...  return_assistant_tokens_mask: bool = False,     continue_final_message: bool = False,     add_generation_prompt: bool = ...

[View in documentation](chat_template_utils.py_docs.md)

### `continue_final_message_tag`

Occurrences: 7

Context: ...rendered = []     all_generation_indices = []     continue_final_message_tag = "CONTINUE_FINAL_MESSAGE_TAG "     for chat in c...

[View in documentation](chat_template_utils.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](chat_template_utils.py_docs.md)

### `datetime`

Occurrences: 3

Context: ...ort contextmanager from copy import deepcopy from datetime import datetime from functools import lru_cache f...

[View in documentation](chat_template_utils.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...contextlib import contextmanager from copy import deepcopy from datetime import datetime from functools impo...

[View in documentation](chat_template_utils.py_docs.md)

### `description_match`

Occurrences: 3

Context: ...cription.     """      # Extract the sections     description_match = description_re.search(docstring)     args_match...

[View in documentation](chat_template_utils.py_docs.md)

### `description_re`

Occurrences: 2

Context: ...he docstring, containing the function description description_re = re.compile(r"^(.*?)[\n\s]*(Args:|Returns:|Raise...

[View in documentation](chat_template_utils.py_docs.md)

### `docstring_args`

Occurrences: 5

Context: ...oup(1).strip() if description_match else None     docstring_args = args_match.group(1).strip() if args_match else ...

[View in documentation](chat_template_utils.py_docs.md)

### `drink_beverage`

Occurrences: 3

Context: ...t the end of the line:      ```python     >>> def drink_beverage(beverage: str):     >>>    '''     >>>    A funct...

[View in documentation](chat_template_utils.py_docs.md)

### `drop_needle`

Occurrences: 1

Context: ...= parser.parse_statements(["name:endgeneration"], drop_needle=True)             return jinja2.nodes.CallBlock(s...

[View in documentation](chat_template_utils.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...n("".join(self._rendered_blocks))                 end_index = start_index + len(rv)                 self._gen...

[View in documentation](chat_template_utils.py_docs.md)

### `ensure_ascii`

Occurrences: 3

Context: ...eptions.TemplateError(message)      def tojson(x, ensure_ascii=False, indent=None, separators=None, sort_keys=Fa...

[View in documentation](chat_template_utils.py_docs.md)

### `enum_choices`

Occurrences: 5

Context: ... )         desc = param_descriptions[arg]         enum_choices = re.search(r"\(choices:\s*(.*?)\)\s*$", desc, fl...

[View in documentation](chat_template_utils.py_docs.md)

### `final_message`

Occurrences: 5

Context: ...ge:             chat = deepcopy(chat)             final_message = chat[-1]["content"]             if isinstance(f...

[View in documentation](chat_template_utils.py_docs.md)

### `formatted_chat`

Occurrences: 1

Context: ...user", "content": "What is 179 x 4571?"}]     >>> formatted_chat = tokenizer.apply_chat_template(     >>>     mess...

[View in documentation](chat_template_utils.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...chema(multiply)     >>> tokenizer = AutoTokenizer.from_pretrained("CohereForAI/c4ai-command-r-v01")     >>> message...

[View in documentation](chat_template_utils.py_docs.md)

### `from_string`

Occurrences: 1

Context: ...trftime_now"] = strftime_now     return jinja_env.from_string(chat_template)   def render_jinja_template(     c...

[View in documentation](chat_template_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport deepcopy from datetime import datetime from functools import lru_cache from inspect import isfunction f...

[View in documentation](chat_template_utils.py_docs.md)

### `generation_indices`

Occurrences: 7

Context: ...**template_kwargs ):     rendered_blocks = []     generation_indices = []     with compiled_template.environment.activ...

[View in documentation](chat_template_utils.py_docs.md)

### `get_args`

Occurrences: 2

Context: ...ing import (     Any,     Literal,     Union,     get_args,     get_origin,     get_type_hints, )  from pack...

[View in documentation](chat_template_utils.py_docs.md)

### `get_json_schema`

Occurrences: 7

Context: ...     return description, args_dict, returns   def get_json_schema(func: Callable) -> dict:     """     This functio...

[View in documentation](chat_template_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...available, is_vision_available   logger = logging.get_logger(__name__)  if is_jinja_available():     import ji...

[View in documentation](chat_template_utils.py_docs.md)

### `get_origin`

Occurrences: 2

Context: ...   Any,     Literal,     Union,     get_args,     get_origin,     get_type_hints, )  from packaging import ver...

[View in documentation](chat_template_utils.py_docs.md)

### `get_type_hints`

Occurrences: 2

Context: ...ral,     Union,     get_args,     get_origin,     get_type_hints, )  from packaging import version  from . import ...

[View in documentation](chat_template_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...aging import version  from . import logging from .import_utils import is_jinja_available, is_torch_available, is...

[View in documentation](chat_template_utils.py_docs.md)

### `inspect`

Occurrences: 6

Context: ...ions and # limitations under the License.  import inspect import json import re import types from collectio...

[View in documentation](chat_template_utils.py_docs.md)

### `is_active`

Occurrences: 3

Context: ...tr:             rv = caller()             if self.is_active():                 # Only track generation indice...

[View in documentation](chat_template_utils.py_docs.md)

### `is_jinja_available`

Occurrences: 3

Context: ...  from . import logging from .import_utils import is_jinja_available, is_torch_available, is_vision_available   logger...

[View in documentation](chat_template_utils.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ing from .import_utils import is_jinja_available, is_torch_available, is_vision_available   logger = logging.get_logge...

[View in documentation](chat_template_utils.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ls import is_jinja_available, is_torch_available, is_vision_available   logger = logging.get_logger(__name__)  if is_ji...

[View in documentation](chat_template_utils.py_docs.md)

### `isfunction`

Occurrences: 2

Context: ...om functools import lru_cache from inspect import isfunction from typing import (     Any,     Literal,     Un...

[View in documentation](chat_template_utils.py_docs.md)

### `jinja2`

Occurrences: 17

Context: ...er(__name__)  if is_jinja_available():     import jinja2     from jinja2.ext import Extension     from jin...

[View in documentation](chat_template_utils.py_docs.md)

### `jinja2.ext`

Occurrences: 2

Context: ... is_jinja_available():     import jinja2     from jinja2.ext import Extension     from jinja2.sandbox import I...

[View in documentation](chat_template_utils.py_docs.md)

### `jinja2.sandbox`

Occurrences: 1

Context: ...ja2     from jinja2.ext import Extension     from jinja2.sandbox import ImmutableSandboxedEnvironment else:     ji...

[View in documentation](chat_template_utils.py_docs.md)

### `jinja_env`

Occurrences: 5

Context: ...      return datetime.now().strftime(format)      jinja_env = ImmutableSandboxedEnvironment(         trim_blo...

[View in documentation](chat_template_utils.py_docs.md)

### `json`

Occurrences: 3

Context: ...tations under the License.  import inspect import json import re import types from collections.abc impor...

[View in documentation](chat_template_utils.py_docs.md)

### `json_schema`

Occurrences: 4

Context: ...urn_doc = parse_google_format_docstring(doc)      json_schema = _convert_type_hints_to_json_schema(func)     if...

[View in documentation](chat_template_utils.py_docs.md)

### `logging`

Occurrences: 2

Context: ..., )  from packaging import version  from . import logging from .import_utils import is_jinja_available, is_...

[View in documentation](chat_template_utils.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...om datetime import datetime from functools import lru_cache from inspect import isfunction from typing import...

[View in documentation](chat_template_utils.py_docs.md)

### `lstrip_blocks`

Occurrences: 1

Context: ...leSandboxedEnvironment(         trim_blocks=True, lstrip_blocks=True, extensions=[AssistantTracker, jinja2.ext.lo...

[View in documentation](chat_template_utils.py_docs.md)

### `main_doc`

Occurrences: 2

Context: ...o docstring!"         )     doc = doc.strip()     main_doc, param_descriptions, return_doc = parse_google_fo...

[View in documentation](chat_template_utils.py_docs.md)

### `multiply`

Occurrences: 11

Context: ...unction.      Examples:     ```python     >>> def multiply(x: float, y: float):     >>>    '''     >>>    A ...

[View in documentation](chat_template_utils.py_docs.md)

### `multiply_schema`

Occurrences: 2

Context: ...>>    return x * y     >>>    '''     >>>     >>> multiply_schema = get_json_schema(multiply)     >>> tokenizer = A...

[View in documentation](chat_template_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...args,     get_origin,     get_type_hints, )  from packaging import version  from . import logging from .impor...

[View in documentation](chat_template_utils.py_docs.md)

### `param_descriptions`

Occurrences: 3

Context: ...g!"         )     doc = doc.strip()     main_doc, param_descriptions, return_doc = parse_google_format_docstring(doc) ...

[View in documentation](chat_template_utils.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...inspect.signature(func)     required = []     for param_name, param in signature.parameters.items():         i...

[View in documentation](chat_template_utils.py_docs.md)

### `param_type`

Occurrences: 4

Context: ...erate JSON schemas"""   def _get_json_schema_type(param_type: type) -> dict[str, str]:     type_mapping = {   ...

[View in documentation](chat_template_utils.py_docs.md)

### `parse`

Occurrences: 6

Context: ...peHintParsingException(                 "Couldn't parse this type hint, likely due to a custom class or o...

[View in documentation](chat_template_utils.py_docs.md)

### `parse_google_format_docstring`

Occurrences: 2

Context: ...a["required"] = required      return schema   def parse_google_format_docstring(docstring: str) -> tuple[str | None, dict | None,...

[View in documentation](chat_template_utils.py_docs.md)

### `parse_statements`

Occurrences: 1

Context: ...t(parser.stream).lineno             body = parser.parse_statements(["name:endgeneration"], drop_needle=True)        ...

[View in documentation](chat_template_utils.py_docs.md)

### `pass_eval_context`

Occurrences: 1

Context: ...[], [], body).set_lineno(lineno)          @jinja2.pass_eval_context         def _generation_support(self, context: ji...

[View in documentation](chat_template_utils.py_docs.md)

### `raise_exception`

Occurrences: 3

Context: ...sion is {jinja2.__version__}."         )      def raise_exception(message):         raise jinja2.exceptions.Templat...

[View in documentation](chat_template_utils.py_docs.md)

### `render_jinja_template`

Occurrences: 1

Context: ...return jinja_env.from_string(chat_template)   def render_jinja_template(     conversations: list[list[dict[str, str]]],  ...

[View in documentation](chat_template_utils.py_docs.md)

### `rendered_blocks`

Occurrences: 6

Context: ..., add_generation_prompt, **template_kwargs ):     rendered_blocks = []     generation_indices = []     with compile...

[View in documentation](chat_template_utils.py_docs.md)

### `rendered_chat`

Occurrences: 13

Context: ...            rendered_blocks.append(block)         rendered_chat = "".join(rendered_blocks)     return rendered_ch...

[View in documentation](chat_template_utils.py_docs.md)

### `return_assistant_tokens_mask`

Occurrences: 4

Context: ...= None,     chat_template: str | None = None,     return_assistant_tokens_mask: bool = False,     continue_final_message: bool =...

[View in documentation](chat_template_utils.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...n-null type can be expressed directly             return_dict = subtypes[0]         elif all(isinstance(subtype...

[View in documentation](chat_template_utils.py_docs.md)

### `return_doc`

Occurrences: 3

Context: ...c = doc.strip()     main_doc, param_descriptions, return_doc = parse_google_format_docstring(doc)      json_sc...

[View in documentation](chat_template_utils.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...l_use",     >>>     return_dict=True,     >>>     return_tensors="pt",     >>>     add_generation_prompt=True     ...

[View in documentation](chat_template_utils.py_docs.md)

### `returns_match`

Occurrences: 3

Context: ...g)     args_match = args_re.search(docstring)     returns_match = returns_re.search(docstring)      # Clean and s...

[View in documentation](chat_template_utils.py_docs.md)

### `returns_re`

Occurrences: 2

Context: ...t most chat templates ignore the return type/doc! returns_re = re.compile(r"\n\s*Returns:\n\s*(.*?)[\n\s]*(Rai...

[View in documentation](chat_template_utils.py_docs.md)

### `set_lineno`

Occurrences: 1

Context: ...call_method("_generation_support"), [], [], body).set_lineno(lineno)          @jinja2.pass_eval_context       ...

[View in documentation](chat_template_utils.py_docs.md)

### `sort_keys`

Occurrences: 3

Context: ...ensure_ascii=False, indent=None, separators=None, sort_keys=False):         # We override the built-in tojson...

[View in documentation](chat_template_utils.py_docs.md)

### `start_index`

Occurrences: 3

Context: ... indices if the tracker is active                 start_index = len("".join(self._rendered_blocks))            ...

[View in documentation](chat_template_utils.py_docs.md)

### `strftime_now`

Occurrences: 3

Context: ...arators=separators, sort_keys=sort_keys)      def strftime_now(format):         return datetime.now().strftime(f...

[View in documentation](chat_template_utils.py_docs.md)

### `tag_loc`

Occurrences: 5

Context: ...ey are compatible."                 )             tag_loc = rendered_chat.rindex(continue_final_message_tag...

[View in documentation](chat_template_utils.py_docs.md)

### `template_kwargs`

Occurrences: 2

Context: ...sages, tools, documents, add_generation_prompt, **template_kwargs ):     rendered_blocks = []     generation_indice...

[View in documentation](chat_template_utils.py_docs.md)

### `tojson`

Occurrences: 4

Context: ...jinja2.exceptions.TemplateError(message)      def tojson(x, ensure_ascii=False, indent=None, separators=No...

[View in documentation](chat_template_utils.py_docs.md)

### `tool_schemas`

Occurrences: 6

Context: ...them to schemas     if tools is not None:         tool_schemas = []         for tool in tools:             if is...

[View in documentation](chat_template_utils.py_docs.md)

### `tool_use`

Occurrences: 1

Context: ...ols=[multiply_schema],     >>>     chat_template="tool_use",     >>>     return_dict=True,     >>>     retur...

[View in documentation](chat_template_utils.py_docs.md)

### `torch`

Occurrences: 1

Context: ...e import Image  if is_torch_available():     from torch import Tensor   BASIC_TYPES = (int, float, str, b...

[View in documentation](chat_template_utils.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...upport them, like so:      ```python     >>> from transformers import AutoTokenizer     >>> from transformers.ut...

[View in documentation](chat_template_utils.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...om transformers import AutoTokenizer     >>> from transformers.utils import get_json_schema     >>>     >>> def multip...

[View in documentation](chat_template_utils.py_docs.md)

### `trim_blocks`

Occurrences: 1

Context: ...inja_env = ImmutableSandboxedEnvironment(         trim_blocks=True, lstrip_blocks=True, extensions=[AssistantTr...

[View in documentation](chat_template_utils.py_docs.md)

### `type_hints`

Occurrences: 2

Context: ...hints_to_json_schema(func: Callable) -> dict:     type_hints = get_type_hints(func)     signature = inspect.si...

[View in documentation](chat_template_utils.py_docs.md)

### `type_mapping`

Occurrences: 4

Context: ...ema_type(param_type: type) -> dict[str, str]:     type_mapping = {         int: {"type": "integer"},         flo...

[View in documentation](chat_template_utils.py_docs.md)

### `types`

Occurrences: 7

Context: ...nse.  import inspect import json import re import types from collections.abc import Callable from context...

[View in documentation](chat_template_utils.py_docs.md)

### `typing`

Occurrences: 3

Context: ...ort lru_cache from inspect import isfunction from typing import (     Any,     Literal,     Union,     get...

[View in documentation](chat_template_utils.py_docs.md)

### `version`

Occurrences: 4

Context: ...gin,     get_type_hints, )  from packaging import version  from . import logging from .import_utils import ...

[View in documentation](chat_template_utils.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...eration\s*-?\%\}", chat_template):         logger.warning_once(             "return_assistant_tokens_mask==True ...

[View in documentation](chat_template_utils.py_docs.md)

