# Keywords: tokenization_cohere_fast.py

**File**: `src/transformers/models/cohere/tokenization_cohere_fast.py`
**Keywords extracted**: 81

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...a spaces.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, defaults to `"<UNK>"`):            ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ....      ```python     >>> from transformers import AutoTokenizer      >>> tokenizer = AutoTokenizer.from_pretraine...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `ByteFallback`

Occurrences: 1

Context: ...-level Byte-Pair-Encoding.      This uses notably ByteFallback and NFC normalization.      ```python     >>> fro...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `CohereTokenizerFast`

Occurrences: 4

Context: ...proper grammar and spelling.""" # fmt: on   class CohereTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `Literal`

Occurrences: 2

Context: ..._fast.py file in transformers  from typing import Literal, Union  from tokenizers import processors  from ....

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...Tensor` objects.                 - `'np'`: Return NumPy `np.ndarray` objects.             return_dict (`b...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...     values are:                 - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=single, pair=pair, special_to...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...lt.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...is None and self.add_bos_token:             raise ValueError("add_bos_token = True but bos_token = None")     ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = None     # No `max_model_input_sizes`      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...self.add_prefix_space = add_prefix_space      def _batch_encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...er()._batch_encode_plus(*args, **kwargs)      def _encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `add_bos_token`

Occurrences: 14

Context: ...):             The end of sequence token.         add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `add_eos_token`

Occurrences: 14

Context: ...an `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ...ed) or not. Defaults to not required.             add_generation_prompt (bool, *optional*): Whether to end the prompt wit...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 17

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer, but sinc...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ... ```         >> inputs = tokenizer.encode(prompt, add_special_tokens=False, return_tensors='pt')         >> outputs = ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `apply_chat_format`

Occurrences: 2

Context: ...     Conceptually, this works in the same way as `apply_chat_format`, but takes an additional `tools` parameter.     ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...    ]         ```         """         return self.apply_chat_template(             conversation,             chat_templ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `apply_grounded_generation_template`

Occurrences: 2

Context: ...s=tools,             **kwargs,         )      def apply_grounded_generation_template(         self,         conversation: list[dict[st...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `apply_tool_use_template`

Occurrences: 2

Context: ...lue         self.update_post_processor()      def apply_tool_use_template(         self,         conversation: list[dict[st...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...e = "left"     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = None     # No `max_m...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...izers.Sequence`         for pre_tokenizer in self.backend_tokenizer.pre_tokenizer:             if hasattr(pre_tokeniz...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...71, 3282]     ```      If you want to change the `bos_token` or the `eos_token`, make sure to specify them wh...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `bos_token_id`

Occurrences: 7

Context: ...         """         bos = self.bos_token         bos_token_id = self.bos_token_id         if bos is None and se...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...sor instead, refactor all fast tokenizers     def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         bos...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...t_template(             conversation,             chat_template="tool_use",             tools=tools,             ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `citation_mode`

Occurrences: 5

Context: ...tr, str]],         documents: list[dict],         citation_mode: Literal["fast", "accurate"] = "accurate",       ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ... everything needed to load the tokenizer.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `default_tool_use_template`

Occurrences: 1

Context: ...ds.         This method will use the tokenizer's `default_tool_use_template` template specified at the class level.         Y...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `directly_answer`

Occurrences: 2

Context: ...        },             {                 "name': "directly_answer",                 "description": "Calls a standar...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `document`

Occurrences: 7

Context: ...       "description": "Returns a list of relevant document snippets for a textual query retrieved from the i...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...    If you want to change the `bos_token` or the `eos_token`, make sure to specify them when initializing the...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...en = None")          eos = self.eos_token         eos_token_id = self.eos_token_id         if eos is None and se...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... AutoTokenizer      >>> tokenizer = AutoTokenizer.from_pretrained("CohereForAI/c4ai-command-r-v01")     >>> tokeniz...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"tokenizer_file": ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `grounded_generation_prompt`

Occurrences: 2

Context: ... inspect, or for input into the model:         >> grounded_generation_prompt = tokenizer.apply_grounded_generation_template(co...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `grounded_generation_template`

Occurrences: 4

Context: ...        self.vocab_file = vocab_file         self.grounded_generation_template = kwargs.pop("grounded_generation_template", None...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = No...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `internet_search`

Occurrences: 3

Context: ... tools = [             {                 "name": "internet_search",                 "description": "Returns a list ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `level`

Occurrences: 3

Context: ..."     Construct a Cohere tokenizer. Based on byte-level Byte-Pair-Encoding.      This uses notably ByteFa...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging   logger = logging.get_logger(__name__) VOCAB_FIL...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...Has no effect if tokenize is `False`.             max_length (`int`, *optional*):                 Maximum leng...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ..._mask"]     slow_tokenizer_class = None     # No `max_model_input_sizes`      def __init__(         self,         vocab_f...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...'pt')         >> outputs = model.generate(inputs, max_new_tokens=128)         >> print(tokenizer.decode(outputs[0]...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...             Path to the vocabulary file.         merges_file (`str`, *optional*):             Path to the merg...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...NED_VOCAB_FILES_MAP     padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ..._vocab_files_map = PRETRAINED_VOCAB_FILES_MAP     padding_side = "left"     model_input_names = ["input_ids", "a...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `parameter_definitions`

Occurrences: 3

Context: ...nd how to call the function.                    * parameter_definitions (list[Dict]): The input parameters of the tool. A...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...pend((eos, eos_token_id))         self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `pre_tokenizer`

Occurrences: 4

Context: ... `tokenizers.pre_tokenizers.Sequence`         for pre_tokenizer in self.backend_tokenizer.pre_tokenizer:         ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `pre_tokenizers`

Occurrences: 1

Context: ...template", None)          # This is a `tokenizers.pre_tokenizers.Sequence`         for pre_tokenizer in self.backe...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     pretrained_vocab_files_map = PRETRAINED_VOCAB_FILES_MAP     padding_side = "...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `processors`

Occurrences: 4

Context: ...ing import Literal, Union  from tokenizers import processors  from ...tokenization_utils_base import BatchEnco...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...`: Return NumPy `np.ndarray` objects.             return_dict (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... attribute will be used as a default.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = None     # No `max_model_input_sizes`      def ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `special_tokens`

Occurrences: 5

Context: ... + ':1') if self.add_eos_token else ''}"          special_tokens = []         if self.add_bos_token:             s...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tokenization_llama_fast`

Occurrences: 1

Context: ...s under the License.  # This file is based on the tokenization_llama_fast.py file in transformers  from typing import Liter...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Union  from tokenizers import processors  from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_f...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...enization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 6

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"tokenizer_file": "tokenizer.json"}  PRETRAINED_VOCAB_FILES_MAP =...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 2

Context: ...s no effect if tokenize is `False`.             **tokenizer_kwargs: Additional kwargs to pass to the tokenizer.     ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tokenizers`

Occurrences: 9

Context: ...sformers  from typing import Literal, Union  from tokenizers import processors  from ...tokenization_utils_bas...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tool_name`

Occurrences: 2

Context: ...`\\`json         [             {                 "tool_name": title of the tool in the specification,        ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tool_use`

Occurrences: 1

Context: ...         conversation,             chat_template="tool_use",             tools=tools,             **kwargs, ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `tool_use_template`

Occurrences: 3

Context: ...grounded_generation_template", None)         self.tool_use_template = kwargs.pop("tool_use_template", None)          ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...s based on the tokenization_llama_fast.py file in transformers  from typing import Literal, Union  from tokenize...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nization_llama_fast.py file in transformers  from typing import Literal, Union  from tokenizers import pro...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... artifacts like             extra spaces.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `update_post_processor`

Occurrences: 5

Context: ...en initializing the model, or     call `tokenizer.update_post_processor()` to make sure that the post-processing is corre...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ...d an `eos_token` at the end of sequences.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...ation regarding those methods.      Args:         vocab_file (`str`, *optional*):             Path to the voca...

[View in documentation](tokenization_cohere_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...uld automatically add a prefix space     """      vocab_files_names = VOCAB_FILES_NAMES     pretrained_vocab_files_ma...

[View in documentation](tokenization_cohere_fast.py_docs.md)

