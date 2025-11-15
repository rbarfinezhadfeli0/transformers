# Keywords: text_generation.py

**File**: `src/transformers/pipelines/text_generation.py`
**Keywords extracted**: 101

---

## Keyword Index

### `Chat`

Occurrences: 5

Context: ...RS = 0     NEW_TEXT = 1     FULL_TEXT = 2   class Chat:     """This class is intended to just be used in...

[View in documentation](text_generation.py_docs.md)

### `ChatType`

Occurrences: 5

Context: ...PPING_NAMES     from .pt_utils import KeyDataset  ChatType = list[dict[str, str]]   class ReturnType(enum.En...

[View in documentation](text_generation.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ng import Any, overload  from ..generation import GenerationConfig from ..utils import ModelOutput, add_end_docstrin...

[View in documentation](text_generation.py_docs.md)

### `GeneratorType`

Occurrences: 4

Context: ...     text_inputs,             (list, tuple, types.GeneratorType, KeyDataset)             if is_torch_available() ...

[View in documentation](text_generation.py_docs.md)

### `KeyDataset`

Occurrences: 2

Context: ...CAUSAL_LM_MAPPING_NAMES     from .pt_utils import KeyDataset  ChatType = list[dict[str, str]]   class ReturnTy...

[View in documentation](text_generation.py_docs.md)

### `MODEL_FOR_CAUSAL_LM_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES     from .pt_utils import KeyDataset  ChatType = ...

[View in documentation](text_generation.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ation import GenerationConfig from ..utils import ModelOutput, add_end_docstrings, is_torch_available from .bas...

[View in documentation](text_generation.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ..._docstrings, is_torch_available from .base import Pipeline, build_pipeline_init_args   if is_torch_available...

[View in documentation](text_generation.py_docs.md)

### `ReturnType`

Occurrences: 9

Context: ...yDataset  ChatType = list[dict[str, str]]   class ReturnType(enum.Enum):     TENSORS = 0     NEW_TEXT = 1     ...

[View in documentation](text_generation.py_docs.md)

### `TextGenerationPipeline`

Occurrences: 1

Context: ...ild_pipeline_init_args(has_tokenizer=True)) class TextGenerationPipeline(Pipeline):     """     Language generation pipeli...

[View in documentation](text_generation.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... and "content" in message):                 raise ValueError("When passing chat dicts as input, each dict must...

[View in documentation](text_generation.py_docs.md)

### `__call__`

Occurrences: 10

Context: ..._tokenize(*args, **kwargs)      @overload     def __call__(self, text_inputs: str, **kwargs: Any) -> list[di...

[View in documentation](text_generation.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...an messages in the same conversation."""      def __init__(self, messages: dict):         for message in mes...

[View in documentation](text_generation.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...:, -keep_length:]          return inputs      def _forward(self, model_inputs, **generate_kwargs):         i...

[View in documentation](text_generation.py_docs.md)

### `_parse_and_tokenize`

Occurrences: 3

Context: ...ward_params, postprocess_params      # overriding _parse_and_tokenize to allow for unusual language-modeling tokenizer ...

[View in documentation](text_generation.py_docs.md)

### `_sanitize_parameters`

Occurrences: 2

Context: ...      preprocess_params, forward_params, _ = self._sanitize_parameters(prefix=prefix, **self._forward_params)           ...

[View in documentation](text_generation.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...GenerationConfig from ..utils import ModelOutput, add_end_docstrings, is_torch_available from .base import Pipeline, b...

[View in documentation](text_generation.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...            prompt_text.messages,                 add_generation_prompt=not continue_final_message,                 conti...

[View in documentation](text_generation.py_docs.md)

### `add_space_before_punct_symbol`

Occurrences: 1

Context: ...ransfoXLLMHeadModel":             kwargs.update({"add_space_before_punct_symbol": True})          return super()._parse_and_token...

[View in documentation](text_generation.py_docs.md)

### `add_special_tokens`

Occurrences: 13

Context: ...ess kwargs         preprocess_params = {}         add_special_tokens = False         if "add_special_tokens" in genera...

[View in documentation](text_generation.py_docs.md)

### `additional_outputs`

Occurrences: 2

Context: ...other_outputs:             model_outputs.update({"additional_outputs": other_outputs})         return model_outputs   ...

[View in documentation](text_generation.py_docs.md)

### `all_text`

Occurrences: 9

Context: ...         )                     )                  all_text = text[prompt_length:]                 if return_...

[View in documentation](text_generation.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...input is                 a chat, it is passed to `apply_chat_template`. Otherwise, it is passed to `__call__`.         ...

[View in documentation](text_generation.py_docs.md)

### `assistant_message`

Occurrences: 3

Context: ....response_schema:                                 assistant_message = self.tokenizer.parse_response(all_text)        ...

[View in documentation](text_generation.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ... forward_params = generate_kwargs         if self.assistant_model is not None:             forward_params["assistan...

[View in documentation](text_generation.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ...nt_model"] = self.assistant_model         if self.assistant_tokenizer is not None:             forward_params["tokenize...

[View in documentation](text_generation.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...input_ids"][:, -keep_length:]                 if "attention_mask" in inputs:                     inputs["attention...

[View in documentation](text_generation.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...s, is_torch_available from .base import Pipeline, build_pipeline_init_args   if is_torch_available():     import torch      ...

[View in documentation](text_generation.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   super().__init__(*args, **kwargs)         self.check_model_type(MODEL_FOR_CAUSAL_LM_MAPPING_NAMES)         if "pr...

[View in documentation](text_generation.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 10

Context: ...turn_text=None,         return_type=None,         clean_up_tokenization_spaces=None,         prefix=None,         handle_long_ge...

[View in documentation](text_generation.py_docs.md)

### `continue_final_message`

Occurrences: 18

Context: ...truncation=None,         max_length=None,         continue_final_message=None,         skip_special_tokens=None,         t...

[View in documentation](text_generation.py_docs.md)

### `cur_len`

Occurrences: 3

Context: ... if handle_long_generation == "hole":             cur_len = inputs["input_ids"].shape[-1]             if "m...

[View in documentation](text_generation.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...ues will be used:     - max_new_tokens: 256     - do_sample: True     - temperature: 0.7      Examples:      ...

[View in documentation](text_generation.py_docs.md)

### `enum`

Occurrences: 2

Context: ...import enum import itertools import types from typing import ...

[View in documentation](text_generation.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...pecial_tokens=False)             generate_kwargs["eos_token_id"] = stop_sequence_ids         forward_params = ge...

[View in documentation](text_generation.py_docs.md)

### `first_item`

Occurrences: 4

Context: ...ols.tee(text_inputs)                 text_inputs, first_item = (x for x in text_inputs), next(_)             e...

[View in documentation](text_generation.py_docs.md)

### `forward_params`

Occurrences: 7

Context: ...ked to prefix.                 preprocess_params, forward_params, _ = self._sanitize_parameters(prefix=prefix, **s...

[View in documentation](text_generation.py_docs.md)

### `generate_kwargs`

Occurrences: 34

Context: ...# It also defines both some preprocess_kwargs and generate_kwargs             # which is why we cannot put them in ...

[View in documentation](text_generation.py_docs.md)

### `generated_sequence`

Occurrences: 15

Context: ...  if isinstance(output, ModelOutput):             generated_sequence = output.sequences             other_outputs = {k...

[View in documentation](text_generation.py_docs.md)

### `generated_text`

Occurrences: 5

Context: ...believe you did such a ", do_sample=False)     [{'generated_text': "I can't believe you did such a icky thing to m...

[View in documentation](text_generation.py_docs.md)

### `generated_token_ids`

Occurrences: 3

Context: ...ination             of both `generated_text` and `generated_token_ids`):              - **generated_text** (`str`, pres...

[View in documentation](text_generation.py_docs.md)

### `generation_config`

Occurrences: 11

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](text_generation.py_docs.md)

### `generation_strategies`

Occurrences: 1

Context: ...ion parameters in [Text generation strategies](../generation_strategies) and [Text     generation](text_generation).     ...

[View in documentation](text_generation.py_docs.md)

### `handle_long_generation`

Occurrences: 10

Context: ...ization_spaces=None,         prefix=None,         handle_long_generation=None,         stop_sequence=None,         truncat...

[View in documentation](text_generation.py_docs.md)

### `has_max_new_tokens`

Occurrences: 2

Context: ...th", 0)         if prefix_length > 0:             has_max_new_tokens = "max_new_tokens" in generate_kwargs or (       ...

[View in documentation](text_generation.py_docs.md)

### `has_min_new_tokens`

Occurrences: 2

Context: ...kwargs["max_length"] += prefix_length             has_min_new_tokens = "min_new_tokens" in generate_kwargs or (       ...

[View in documentation](text_generation.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...es   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True)) class TextGenerationPipeline(Pipeline):   ...

[View in documentation](text_generation.py_docs.md)

### `in_b`

Occurrences: 6

Context: ...one             attention_mask = None             in_b = 1         else:             in_b = input_ids.sh...

[View in documentation](text_generation.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...generate_kwargs["prefix_length"] = prefix_inputs["input_ids"].shape[-1]          if handle_long_generation is...

[View in documentation](text_generation.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...m ..utils import ModelOutput, add_end_docstrings, is_torch_available from .base import Pipeline, build_pipeline_init_a...

[View in documentation](text_generation.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...import enum import itertools import types from typing import Any, overload  fr...

[View in documentation](text_generation.py_docs.md)

### `keep_length`

Occurrences: 4

Context: ... self.tokenizer.model_max_length:                 keep_length = self.tokenizer.model_max_length - new_tokens   ...

[View in documentation](text_generation.py_docs.md)

### `max_length`

Occurrences: 16

Context: ...p_sequence=None,         truncation=None,         max_length=None,         continue_final_message=None,       ...

[View in documentation](text_generation.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ... the following default values will be used:     - max_new_tokens: 256     - do_sample: True     - temperature: 0.7...

[View in documentation](text_generation.py_docs.md)

### `min_length`

Occurrences: 2

Context: ...     )             if not has_min_new_tokens and "min_length" in generate_kwargs:                 generate_kwa...

[View in documentation](text_generation.py_docs.md)

### `min_new_tokens`

Occurrences: 2

Context: ...= prefix_length             has_min_new_tokens = "min_new_tokens" in generate_kwargs or (                 "generat...

[View in documentation](text_generation.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...:]          return inputs      def _forward(self, model_inputs, **generate_kwargs):         input_ids = model_in...

[View in documentation](text_generation.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...         if cur_len + new_tokens > self.tokenizer.model_max_length:                 keep_length = self.tokenizer.mod...

[View in documentation](text_generation.py_docs.md)

### `model_outputs`

Occurrences: 8

Context: ... // in_b, *generated_sequence.shape[1:])          model_outputs = {             "generated_sequence": generated_s...

[View in documentation](text_generation.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES     from...

[View in documentation](text_generation.py_docs.md)

### `new_tokens`

Occurrences: 5

Context: ...x_new_tokens" in generate_kwargs:                 new_tokens = generate_kwargs["max_new_tokens"]             e...

[View in documentation](text_generation.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...    >>> outputs = generator("My tart needs some", num_return_sequences=4, return_full_text=False)     ```      ```python...

[View in documentation](text_generation.py_docs.md)

### `other_outputs`

Occurrences: 10

Context: ...generated_sequence = output.sequences             other_outputs = {k: v for k, v in output.items() if k not in {"...

[View in documentation](text_generation.py_docs.md)

### `out_b`

Occurrences: 6

Context: ... in {"sequences", "past_key_values"}}             out_b = generated_sequence.shape[0]              for ke...

[View in documentation](text_generation.py_docs.md)

### `parse_response`

Occurrences: 1

Context: ...               assistant_message = self.tokenizer.parse_response(all_text)                             else:      ...

[View in documentation](text_generation.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...k, v in output.items() if k not in {"sequences", "past_key_values"}}             out_b = generated_sequence.shape[0...

[View in documentation](text_generation.py_docs.md)

### `pipeline`

Occurrences: 18

Context: ...ss is intended to just be used internally in this pipeline and not exposed to users. We convert chats     to...

[View in documentation](text_generation.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial). You can pass text     generation parameters to ...

[View in documentation](text_generation.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...tokenizer"] = self.assistant_tokenizer          # postprocess kwargs         postprocess_params = {}         if...

[View in documentation](text_generation.py_docs.md)

### `postprocess_params`

Occurrences: 6

Context: ...t_tokenizer          # postprocess kwargs         postprocess_params = {}         if return_full_text is not None and ...

[View in documentation](text_generation.py_docs.md)

### `prefix_inputs`

Occurrences: 2

Context: ..."prefix"] = prefix         if prefix:             prefix_inputs = self.tokenizer(                 prefix, padding...

[View in documentation](text_generation.py_docs.md)

### `prefix_length`

Occurrences: 6

Context: ...s="pt"             )             generate_kwargs["prefix_length"] = prefix_inputs["input_ids"].shape[-1]         ...

[View in documentation](text_generation.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...None,         **generate_kwargs,     ):         # preprocess kwargs         preprocess_params = {}         add...

[View in documentation](text_generation.py_docs.md)

### `preprocess_kwargs`

Occurrences: 1

Context: ...default".             # It also defines both some preprocess_kwargs and generate_kwargs             # which is why we...

[View in documentation](text_generation.py_docs.md)

### `preprocess_params`

Occurrences: 15

Context: ...generate_kwargs linked to prefix.                 preprocess_params, forward_params, _ = self._sanitize_parameters(pr...

[View in documentation](text_generation.py_docs.md)

### `prompt_length`

Occurrences: 3

Context: ...        if input_ids is None:                     prompt_length = 0                 else:                     pro...

[View in documentation](text_generation.py_docs.md)

### `prompt_text`

Occurrences: 21

Context: ...wargs)      def preprocess(         self,         prompt_text,         prefix="",         handle_long_generatio...

[View in documentation](text_generation.py_docs.md)

### `pt_utils`

Occurrences: 1

Context: ...mport MODEL_FOR_CAUSAL_LM_MAPPING_NAMES     from .pt_utils import KeyDataset  ChatType = list[dict[str, str]...

[View in documentation](text_generation.py_docs.md)

### `response_schema`

Occurrences: 1

Context: ...age                             if self.tokenizer.response_schema:                                 assistant_messag...

[View in documentation](text_generation.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...l_message=continue_final_message,                 return_dict=True,                 return_tensors="pt",       ...

[View in documentation](text_generation.py_docs.md)

### `return_full_text`

Occurrences: 7

Context: ...tor("My tart needs some", num_return_sequences=4, return_full_text=False)     ```      ```python     >>> from transf...

[View in documentation](text_generation.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...     self,         return_full_text=None,         return_tensors=None,         return_text=None,         return_ty...

[View in documentation](text_generation.py_docs.md)

### `return_text`

Occurrences: 8

Context: ...l_text=None,         return_tensors=None,         return_text=None,         return_type=None,         clean_up_...

[View in documentation](text_generation.py_docs.md)

### `return_type`

Occurrences: 12

Context: ...n_tensors=None,         return_text=None,         return_type=None,         clean_up_tokenization_spaces=None, ...

[View in documentation](text_generation.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...one,         continue_final_message=None,         skip_special_tokens=None,         tokenizer_encode_kwargs=None,      ...

[View in documentation](text_generation.py_docs.md)

### `split_keys`

Occurrences: 3

Context: ...del_outputs.get("additional_outputs", {})         split_keys = {}         if other_outputs:             for k,...

[View in documentation](text_generation.py_docs.md)

### `stop_sequence`

Occurrences: 3

Context: ...one,         handle_long_generation=None,         stop_sequence=None,         truncation=None,         max_length...

[View in documentation](text_generation.py_docs.md)

### `stop_sequence_ids`

Occurrences: 2

Context: ...        if stop_sequence is not None:             stop_sequence_ids = self.tokenizer.encode(stop_sequence, add_specia...

[View in documentation](text_generation.py_docs.md)

### `text_generation`

Occurrences: 2

Context: .../generation_strategies) and [Text     generation](text_generation).      This language generation pipeline can curr...

[View in documentation](text_generation.py_docs.md)

### `text_inputs`

Occurrences: 17

Context: ..., **kwargs)      @overload     def __call__(self, text_inputs: str, **kwargs: Any) -> list[dict[str, str]]: ......

[View in documentation](text_generation.py_docs.md)

### `tokenizer_encode_kwargs`

Occurrences: 8

Context: ...e=None,         skip_special_tokens=None,         tokenizer_encode_kwargs=None,         tools=None,         documents=None,...

[View in documentation](text_generation.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 7

Context: ...so as to rely on the tokenizer's defaults         tokenizer_kwargs = {             "add_special_tokens": add_special...

[View in documentation](text_generation.py_docs.md)

### `torch`

Occurrences: 5

Context: ...e_init_args   if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](text_generation.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e: 0.7      Examples:      ```python     >>> from transformers import pipeline      >>> generator = pipeline(mod...

[View in documentation](text_generation.py_docs.md)

### `types`

Occurrences: 5

Context: ...import enum import itertools import types from typing import Any, overload  from ..generati...

[View in documentation](text_generation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import enum import itertools import types from typing import Any, overload  from ..generation import Ge...

[View in documentation](text_generation.py_docs.md)

