# Keywords: text_classification.py

**File**: `src/transformers/pipelines/text_classification.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ClassificationFunction`

Occurrences: 10

Context: .../ shifted_exp.sum(axis=-1, keepdims=True)   class ClassificationFunction(ExplicitEnum):     SIGMOID = "sigmoid"     SOFTMA...

[View in documentation](text_classification.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...port Any  import numpy as np  from ..utils import ExplicitEnum, add_end_docstrings, is_torch_available from .bas...

[View in documentation](text_classification.py_docs.md)

### `GenericTensor`

Occurrences: 2

Context: ..._docstrings, is_torch_available from .base import GenericTensor, Pipeline, build_pipeline_init_args   if is_torch...

[View in documentation](text_classification.py_docs.md)

### `MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING_NAMES   def sigmoid(_outputs):     return 1.0 / (1.0 + ...

[View in documentation](text_classification.py_docs.md)

### `ModelForSequenceClassification`

Occurrences: 1

Context: ...  """     Text classification pipeline using any `ModelForSequenceClassification`. See the [sequence classification     examples](...

[View in documentation](text_classification.py_docs.md)

### `TextClassificationPipeline`

Occurrences: 1

Context: ...not apply any function on the output.""", ) class TextClassificationPipeline(Pipeline):     """     Text classification pipeli...

[View in documentation](text_classification.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...d of `return_all_scores=False`.",                 UserWarning,             )             if return_all_scores: ...

[View in documentation](text_classification.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... attempting to pass text pairs.             raise ValueError(                 "The pipeline received invalid i...

[View in documentation](text_classification.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...reprocess_params, {}, postprocess_params      def __call__(         self,         inputs: str | list[str] | ...

[View in documentation](text_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...n_to_apply = ClassificationFunction.NONE      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](text_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...sors=return_tensors, **tokenizer_kwargs)      def _forward(self, model_inputs):         # `XXXForSequenceCla...

[View in documentation](text_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 2

Context: ...R_SEQUENCE_CLASSIFICATION_MAPPING_NAMES)      def _sanitize_parameters(self, return_all_scores=None, function_to_apply=N...

[View in documentation](text_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...rt numpy as np  from ..utils import ExplicitEnum, add_end_docstrings, is_torch_available from .base import GenericTens...

[View in documentation](text_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...ilable from .base import GenericTensor, Pipeline, build_pipeline_init_args   if is_torch_available():     from ..models.auto...

[View in documentation](text_classification.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...         super().__init__(**kwargs)          self.check_model_type(MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING_NAMES) ...

[View in documentation](text_classification.py_docs.md)

### `dict_scores`

Occurrences: 5

Context: ...).item()], "score": scores.max().item()}          dict_scores = [             {"label": self.model.config.id2la...

[View in documentation](text_classification.py_docs.md)

### `function_to_apply`

Occurrences: 25

Context: ...s or just the one of the predicted class.         function_to_apply (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](text_classification.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_tokenizer=True),     r"""         return_all_scores (`bool`...

[View in documentation](text_classification.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...import inspect import warnings from typing import Any  import nu...

[View in documentation](text_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... ..utils import ExplicitEnum, add_end_docstrings, is_torch_available from .base import GenericTensor, Pipeline, build_...

[View in documentation](text_classification.py_docs.md)

### `model_forward`

Occurrences: 2

Context: ...e `use_cache=True` even if it's supported         model_forward = self.model.forward         if "use_cache" in in...

[View in documentation](text_classification.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...sors, **tokenizer_kwargs)      def _forward(self, model_inputs):         # `XXXForSequenceClassification` models...

[View in documentation](text_classification.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ....model(**model_inputs)      def postprocess(self, model_outputs, function_to_apply=None, top_k=1, _legacy=True): ...

[View in documentation](text_classification.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING_...

[View in documentation](text_classification.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...          elif self.model.config.problem_type == "multi_label_classification" or self.model.config.num_labels == 1:           ...

[View in documentation](text_classification.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...lassification labels are available (`model.config.num_labels >= 2`), the pipeline will run a softmax     over ...

[View in documentation](text_classification.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ct import warnings from typing import Any  import numpy as np  from ..utils import ExplicitEnum, add_end_...

[View in documentation](text_classification.py_docs.md)

### `pipeline`

Occurrences: 16

Context: ...peline(Pipeline):     """     Text classification pipeline using any `ModelForSequenceClassification`. See t...

[View in documentation](text_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This text classification pipeline can curre...

[View in documentation](text_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...       return self.model(**model_inputs)      def postprocess(self, model_outputs, function_to_apply=None, top_...

[View in documentation](text_classification.py_docs.md)

### `postprocess_params`

Occurrences: 7

Context: ...    preprocess_params = tokenizer_kwargs          postprocess_params = {}         if hasattr(self.model.config, "retur...

[View in documentation](text_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...         else:             return result      def preprocess(self, inputs, **tokenizer_kwargs) -> dict[str, Ge...

[View in documentation](text_classification.py_docs.md)

### `preprocess_params`

Occurrences: 2

Context: ...user code to declare         # "No top_k"         preprocess_params = tokenizer_kwargs          postprocess_params = ...

[View in documentation](text_classification.py_docs.md)

### `problem_type`

Occurrences: 4

Context: ...t. In case of regression     tasks (`model.config.problem_type == "regression"`), will not apply any function on...

[View in documentation](text_classification.py_docs.md)

### `return_all_scores`

Occurrences: 12

Context: ...e_init_args(has_tokenizer=True),     r"""         return_all_scores (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](text_classification.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...izer_kwargs) -> dict[str, GenericTensor]:         return_tensors = "pt"         if isinstance(inputs, dict):      ...

[View in documentation](text_classification.py_docs.md)

### `set_parameters`

Occurrences: 1

Context: ...taining the list.         # Default value before `set_parameters`         if function_to_apply is None:           ...

[View in documentation](text_classification.py_docs.md)

### `shifted_exp`

Occurrences: 3

Context: ...es = np.max(_outputs, axis=-1, keepdims=True)     shifted_exp = np.exp(_outputs - maxes)     return shifted_exp...

[View in documentation](text_classification.py_docs.md)

### `sigmoid`

Occurrences: 10

Context: ...L_FOR_SEQUENCE_CLASSIFICATION_MAPPING_NAMES   def sigmoid(_outputs):     return 1.0 / (1.0 + np.exp(-_outpu...

[View in documentation](text_classification.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...          elif self.model.config.problem_type == "single_label_classification" or self.model.config.num_labels > 1:            ...

[View in documentation](text_classification.py_docs.md)

### `softmax`

Occurrences: 10

Context: ...     return 1.0 / (1.0 + np.exp(-_outputs))   def softmax(_outputs):     maxes = np.max(_outputs, axis=-1, ...

[View in documentation](text_classification.py_docs.md)

### `task_summary`

Occurrences: 1

Context: ...See the [sequence classification     examples](../task_summary#sequence-classification) for more information.   ...

[View in documentation](text_classification.py_docs.md)

### `text_pair`

Occurrences: 3

Context: ...                 dictionary containing `{"text", "text_pair"}` keys, or a list of those.             top_k (`...

[View in documentation](text_classification.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 6

Context: ..._scores=None, function_to_apply=None, top_k="", **tokenizer_kwargs):         # Using "" as default argument because ...

[View in documentation](text_classification.py_docs.md)

### `top_k`

Occurrences: 19

Context: ..., return_all_scores=None, function_to_apply=None, top_k="", **tokenizer_kwargs):         # Using "" as de...

[View in documentation](text_classification.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mation.      Example:      ```python     >>> from transformers import pipeline      >>> classifier = pipeline(mo...

[View in documentation](text_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import inspect import warnings from typing import Any  import numpy as np  from ..utils impo...

[View in documentation](text_classification.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ForSequenceClassification` models should not use `use_cache=True` even if it's supported         model_forwar...

[View in documentation](text_classification.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...import inspect import warnings from typing import Any  import numpy as np  from ...

[View in documentation](text_classification.py_docs.md)

