# Keywords: fill_mask.py

**File**: `src/transformers/pipelines/fill_mask.py`
**Keywords extracted**: 54

---

## Keyword Index

### `FillMaskPipeline`

Occurrences: 1

Context: ...uments passed along to the tokenizer.""", ) class FillMaskPipeline(Pipeline):     _load_processor = False     _load_...

[View in documentation](fill_mask.py_docs.md)

### `GenericTensor`

Occurrences: 5

Context: ...gs, is_torch_available, logging from .base import GenericTensor, Pipeline, PipelineException, build_pipeline_init...

[View in documentation](fill_mask.py_docs.md)

### `PipelineException`

Occurrences: 3

Context: ...ogging from .base import GenericTensor, Pipeline, PipelineException, build_pipeline_init_args   if is_torch_available...

[View in documentation](fill_mask.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if len(target_ids) == 0:             raise ValueError("At least one target must be provided when passed...

[View in documentation](fill_mask.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ms, {}, postprocess_params      @overload     def __call__(self, inputs: str, **kwargs: Any) -> list[dict[st...

[View in documentation](fill_mask.py_docs.md)

### `_ensure_exactly_one_mask_token`

Occurrences: 3

Context: ...tuple=False)         return masked_index      def _ensure_exactly_one_mask_token(self, input_ids: GenericTensor) -> np.ndarray:   ...

[View in documentation](fill_mask.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...odel_inputs)         return model_inputs      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](fill_mask.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...ay(target_ids)         return target_ids      def _sanitize_parameters(self, top_k=None, targets=None, tokenizer_kwargs=...

[View in documentation](fill_mask.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...overload  import numpy as np  from ..utils import add_end_docstrings, is_torch_available, logging from .base import Ge...

[View in documentation](fill_mask.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...(                     target,                     add_special_tokens=False,                     return_attention_mask=...

[View in documentation](fill_mask.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ...onzero(input_ids == self.tokenizer.mask_token_id, as_tuple=False)         return masked_index      def _ensu...

[View in documentation](fill_mask.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...          "fill-mask",                 self.model.base_model_prefix,                 f"No mask_token ({self.tokenizer...

[View in documentation](fill_mask.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...mport GenericTensor, Pipeline, PipelineException, build_pipeline_init_args   if is_torch_available():     import torch   log...

[View in documentation](fill_mask.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...                f"Replacing with `{self.tokenizer.convert_ids_to_tokens(id_)}`."                 )             target_ids...

[View in documentation](fill_mask.py_docs.md)

### `ensure_exactly_one_mask_token`

Occurrences: 2

Context: ...ken}) found on the input",             )      def ensure_exactly_one_mask_token(self, model_inputs: GenericTensor):         if is...

[View in documentation](fill_mask.py_docs.md)

### `fill_masker`

Occurrences: 4

Context: ...   >>> from transformers import pipeline      >>> fill_masker = pipeline(model="google-bert/bert-base-uncased")...

[View in documentation](fill_mask.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   @add_end_docstrings(     build_pipeli...

[View in documentation](fill_mask.py_docs.md)

### `get_masked_index`

Occurrences: 2

Context: ...    ... )     ```       </Tip>       """      def get_masked_index(self, input_ids: GenericTensor) -> np.ndarray:   ...

[View in documentation](fill_mask.py_docs.md)

### `get_target_ids`

Occurrences: 2

Context: ...  return result[0]         return result      def get_target_ids(self, targets):         if isinstance(targets, st...

[View in documentation](fill_mask.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...]         try:             vocab = self.tokenizer.get_vocab()         except Exception:             vocab = {...

[View in documentation](fill_mask.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_tokenizer=True),     r"""         top_k (`int`, *optional*,...

[View in documentation](fill_mask.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ... </Tip>       """      def get_masked_index(self, input_ids: GenericTensor) -> np.ndarray:         masked_ind...

[View in documentation](fill_mask.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...py as np  from ..utils import add_end_docstrings, is_torch_available, logging from .base import GenericTensor, Pipelin...

[View in documentation](fill_mask.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...elf.model.base_model_prefix,                 f"No mask_token ({self.tokenizer.mask_token}) found on the input"...

[View in documentation](fill_mask.py_docs.md)

### `mask_token_id`

Occurrences: 3

Context: ...index = torch.nonzero(input_ids == self.tokenizer.mask_token_id, as_tuple=False)         return masked_index     ...

[View in documentation](fill_mask.py_docs.md)

### `masked_index`

Occurrences: 7

Context: ... input_ids: GenericTensor) -> np.ndarray:         masked_index = torch.nonzero(input_ids == self.tokenizer.mask_...

[View in documentation](fill_mask.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... return_token_type_ids=False,                     max_length=1,                     truncation=True,          ...

[View in documentation](fill_mask.py_docs.md)

### `model_input`

Occurrences: 2

Context: ...f isinstance(model_inputs, list):             for model_input in model_inputs:                 self._ensure_exa...

[View in documentation](fill_mask.py_docs.md)

### `model_inputs`

Occurrences: 10

Context: ...   )      def ensure_exactly_one_mask_token(self, model_inputs: GenericTensor):         if isinstance(model_inpu...

[View in documentation](fill_mask.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...ts      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         model_output...

[View in documentation](fill_mask.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...from typing import Any, overload  import numpy as np  from ..utils import add_end_docstrings, is...

[View in documentation](fill_mask.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...tokens = tokens[np.where(tokens != self.tokenizer.pad_token_id)]                 # Originally we skip special to...

[View in documentation](fill_mask.py_docs.md)

### `pipeline`

Occurrences: 13

Context: ...      """     Masked language modeling prediction pipeline using any `ModelWithLMHead`. See the [masked lang...

[View in documentation](fill_mask.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This mask filling pipeline can currently be...

[View in documentation](fill_mask.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...input_ids"]         return model_outputs      def postprocess(self, model_outputs, top_k=5, target_ids=None):  ...

[View in documentation](fill_mask.py_docs.md)

### `postprocess_params`

Occurrences: 4

Context: ...s["tokenizer_kwargs"] = tokenizer_kwargs          postprocess_params = {}          if targets is not None:            ...

[View in documentation](fill_mask.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...ensure_exactly_one_mask_token(input_ids)      def preprocess(         self, inputs, return_tensors=None, token...

[View in documentation](fill_mask.py_docs.md)

### `preprocess_parameters`

Occurrences: 1

Context: ...ts, return_tensors=None, tokenizer_kwargs=None, **preprocess_parameters     ) -> dict[str, GenericTensor]:         if ret...

[View in documentation](fill_mask.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...ne, targets=None, tokenizer_kwargs=None):         preprocess_params = {}          if tokenizer_kwargs is not None:   ...

[View in documentation](fill_mask.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...    add_special_tokens=False,                     return_attention_mask=False,                     return_token_type_ids=...

[View in documentation](fill_mask.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...t_ids)      def preprocess(         self, inputs, return_tensors=None, tokenizer_kwargs=None, **preprocess_paramet...

[View in documentation](fill_mask.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ... return_attention_mask=False,                     return_token_type_ids=False,                     max_length=1,         ...

[View in documentation](fill_mask.py_docs.md)

### `single_mask`

Occurrences: 3

Context: ... = probs.topk(top_k)          result = []         single_mask = values.shape[0] == 1         for i, (_values, _...

[View in documentation](fill_mask.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         sequence = self.tokenizer.decode(tokens, skip_special_tokens=single_mask)                 proposition = {"scor...

[View in documentation](fill_mask.py_docs.md)

### `target_ids`

Occurrences: 19

Context: ...    def postprocess(self, model_outputs, top_k=5, target_ids=None):         # Cap top_k if there are targets  ...

[View in documentation](fill_mask.py_docs.md)

### `task_summary`

Occurrences: 1

Context: ...ee the [masked language modeling     examples](../task_summary#masked-language-modeling) for more information.  ...

[View in documentation](fill_mask.py_docs.md)

### `token_str`

Occurrences: 7

Context: ...e [MASK].")     [{'score': 0.042, 'token': 3291, 'token_str': 'problem', 'sequence': 'this is a simple proble...

[View in documentation](fill_mask.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 13

Context: ...ith a warning, and that might be slower).         tokenizer_kwargs (`dict`, *optional*):             Additional dict...

[View in documentation](fill_mask.py_docs.md)

### `top_k`

Occurrences: 11

Context: ...e_init_args(has_tokenizer=True),     r"""         top_k (`int`, *optional*, defaults to 5):             T...

[View in documentation](fill_mask.py_docs.md)

### `torch`

Occurrences: 3

Context: ...e_init_args   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   @add_en...

[View in documentation](fill_mask.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mation.      Example:      ```python     >>> from transformers import pipeline      >>> fill_masker = pipeline(m...

[View in documentation](fill_mask.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Any, overload  import numpy as np  from .....

[View in documentation](fill_mask.py_docs.md)

