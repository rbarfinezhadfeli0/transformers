# Keywords: zero_shot_classification.py

**File**: `src/transformers/pipelines/zero_shot_classification.py`
**Keywords extracted**: 59

---

## Keyword Index

### `ArgumentHandler`

Occurrences: 2

Context: ...ort add_end_docstrings, logging from .base import ArgumentHandler, ChunkPipeline, build_pipeline_init_args   logger...

[View in documentation](zero_shot_classification.py_docs.md)

### `ChunkPipeline`

Occurrences: 2

Context: ...rings, logging from .base import ArgumentHandler, ChunkPipeline, build_pipeline_init_args   logger = logging.get_...

[View in documentation](zero_shot_classification.py_docs.md)

### `ModelForSequenceClassification`

Occurrences: 1

Context: ...-based zero-shot classification pipeline using a `ModelForSequenceClassification` trained on NLI (natural     language inference) ...

[View in documentation](zero_shot_classification.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...ed in the model     config's :attr:*~transformers.PreTrainedConfig.label2id*.      Example:      ```python     >>> f...

[View in documentation](zero_shot_classification.py_docs.md)

### `TruncationStrategy`

Occurrences: 3

Context: ...ort numpy as np  from ..tokenization_utils import TruncationStrategy from ..utils import add_end_docstrings, logging f...

[View in documentation](zero_shot_classification.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...s) == 0 or len(sequences) == 0:             raise ValueError("You must include at least one label and at least...

[View in documentation](zero_shot_classification.py_docs.md)

### `ZeroShotClassificationArgumentHandler`

Occurrences: 2

Context: ...s   logger = logging.get_logger(__name__)   class ZeroShotClassificationArgumentHandler(ArgumentHandler):     """     Handles arguments f...

[View in documentation](zero_shot_classification.py_docs.md)

### `ZeroShotClassificationPipeline`

Occurrences: 2

Context: ...ild_pipeline_init_args(has_tokenizer=True)) class ZeroShotClassificationPipeline(ChunkPipeline):     """     NLI-based zero-shot c...

[View in documentation](zero_shot_classification.py_docs.md)

### `__call__`

Occurrences: 3

Context: ... if label.strip()]         return labels      def __call__(self, sequences, labels, hypothesis_template):   ...

[View in documentation](zero_shot_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...actor = False     _load_tokenizer = True      def __init__(self, args_parser=ZeroShotClassificationArgumentH...

[View in documentation](zero_shot_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...            **model_input,             }      def _forward(self, inputs):         candidate_label = inputs["...

[View in documentation](zero_shot_classification.py_docs.md)

### `_parse_and_tokenize`

Occurrences: 2

Context: ...            return ind         return -1      def _parse_and_tokenize(         self, sequence_pairs, padding=True, add_...

[View in documentation](zero_shot_classification.py_docs.md)

### `_parse_labels`

Occurrences: 2

Context: ...NLI     premise/hypothesis pair.     """      def _parse_labels(self, labels):         if isinstance(labels, str)...

[View in documentation](zero_shot_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...          raise e          return inputs      def _sanitize_parameters(self, **kwargs):         if kwargs.get("multi_cla...

[View in documentation](zero_shot_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...ils import TruncationStrategy from ..utils import add_end_docstrings, logging from .base import ArgumentHandler, Chunk...

[View in documentation](zero_shot_classification.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...nize(         self, sequence_pairs, padding=True, add_special_tokens=True, truncation=TruncationStrategy.ONLY_FIRST, *...

[View in documentation](zero_shot_classification.py_docs.md)

### `args_parser`

Occurrences: 2

Context: ...   _load_tokenizer = True      def __init__(self, args_parser=ZeroShotClassificationArgumentHandler(), **kwargs...

[View in documentation](zero_shot_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...from .base import ArgumentHandler, ChunkPipeline, build_pipeline_init_args   logger = logging.get_logger(__name__)   class Z...

[View in documentation](zero_shot_classification.py_docs.md)

### `candidate_label`

Occurrences: 8

Context: ...ate_labels, hypothesis_template)          for i, (candidate_label, sequence_pair) in enumerate(zip(candidate_labels...

[View in documentation](zero_shot_classification.py_docs.md)

### `candidate_labels`

Occurrences: 16

Context: ...ne that needs to be resolved asap!!",     ...     candidate_labels=["urgent", "not urgent", "phone", "tablet", "comp...

[View in documentation](zero_shot_classification.py_docs.md)

### `contradiction_id`

Occurrences: 2

Context: ...   entailment_id = self.entailment_id             contradiction_id = -1 if entailment_id == 0 else 0             ent...

[View in documentation](zero_shot_classification.py_docs.md)

### `entail_contr_logits`

Occurrences: 3

Context: ..._id = -1 if entailment_id == 0 else 0             entail_contr_logits = reshaped_outputs[..., [contradiction_id, entail...

[View in documentation](zero_shot_classification.py_docs.md)

### `entail_logits`

Occurrences: 3

Context: ...ent" logits over all candidate labels             entail_logits = reshaped_outputs[..., self.entailment_id]      ...

[View in documentation](zero_shot_classification.py_docs.md)

### `entailment_id`

Occurrences: 7

Context: ...       super().__init__(**kwargs)         if self.entailment_id == -1:             logger.warning(               ...

[View in documentation](zero_shot_classification.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ... attempting to use "                 " `pad_token=eos_token`"             )             self.tokenizer.pad_to...

[View in documentation](zero_shot_classification.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...line, build_pipeline_init_args   logger = logging.get_logger(__name__)   class ZeroShotClassificationArgumentH...

[View in documentation](zero_shot_classification.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...es   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True)) class ZeroShotClassificationPipeline(Chunk...

[View in documentation](zero_shot_classification.py_docs.md)

### `hypothesis_template`

Occurrences: 12

Context: ...labels      def __call__(self, sequences, labels, hypothesis_template):         if len(labels) == 0 or len(sequences) =...

[View in documentation](zero_shot_classification.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...import inspect  import numpy as np  from ..tokenization_utils im...

[View in documentation](zero_shot_classification.py_docs.md)

### `is_last`

Occurrences: 3

Context: ...       "sequence": sequences[0],                 "is_last": i == len(candidate_labels) - 1,                ...

[View in documentation](zero_shot_classification.py_docs.md)

### `labels`

Occurrences: 23

Context: ...thesis pair.     """      def _parse_labels(self, labels):         if isinstance(labels, str):            ...

[View in documentation](zero_shot_classification.py_docs.md)

### `model_forward`

Occurrences: 2

Context: ...e `use_cache=True` even if it's supported         model_forward = self.model.forward         if "use_cache" in in...

[View in documentation](zero_shot_classification.py_docs.md)

### `model_input`

Occurrences: 2

Context: ...p(candidate_labels, sequence_pairs)):             model_input = self._parse_and_tokenize([sequence_pair])      ...

[View in documentation](zero_shot_classification.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...el_inputs = {k: inputs[k] for k in self.tokenizer.model_input_names}         # `XXXForSequenceClassification` models ...

[View in documentation](zero_shot_classification.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...l"]         sequence = inputs["sequence"]         model_inputs = {k: inputs[k] for k in self.tokenizer.model_inp...

[View in documentation](zero_shot_classification.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...    outputs = self.model(**model_inputs)          model_outputs = {             "candidate_label": candidate_labe...

[View in documentation](zero_shot_classification.py_docs.md)

### `multi_class`

Occurrences: 4

Context: ...arameters(self, **kwargs):         if kwargs.get("multi_class") is not None:             kwargs["multi_label"] ...

[View in documentation](zero_shot_classification.py_docs.md)

### `multi_label`

Occurrences: 8

Context: ...t("multi_class") is not None:             kwargs["multi_label"] = kwargs["multi_class"]             logger.warn...

[View in documentation](zero_shot_classification.py_docs.md)

### `num_sequences`

Occurrences: 2

Context: ...hape[0]         n = len(candidate_labels)         num_sequences = N // n         reshaped_outputs = logits.reshap...

[View in documentation](zero_shot_classification.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import inspect  import numpy as np  from ..tokenization_utils import Truncatio...

[View in documentation](zero_shot_classification.py_docs.md)

### `only_first`

Occurrences: 1

Context: ...         """         Parse arguments and tokenize only_first so that hypothesis (label) is not truncated      ...

[View in documentation](zero_shot_classification.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...  return_tensors = "pt"         if self.tokenizer.pad_token is None:             # Override for tokenizers no...

[View in documentation](zero_shot_classification.py_docs.md)

### `pipeline`

Occurrences: 8

Context: ...):     """     NLI-based zero-shot classification pipeline using a `ModelForSequenceClassification` trained ...

[View in documentation](zero_shot_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This NLI pipeline can currently be loaded f...

[View in documentation](zero_shot_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...,         }         return model_outputs      def postprocess(self, model_outputs, multi_label=False):         ...

[View in documentation](zero_shot_classification.py_docs.md)

### `postprocess_params`

Occurrences: 3

Context: ...mplate"] = kwargs["hypothesis_template"]          postprocess_params = {}         if "multi_label" in kwargs:         ...

[View in documentation](zero_shot_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...rn super().__call__(sequences, **kwargs)      def preprocess(self, inputs, candidate_labels=None, hypothesis_t...

[View in documentation](zero_shot_classification.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...e version of Transformers."             )         preprocess_params = {}         if "candidate_labels" in kwargs:    ...

[View in documentation](zero_shot_classification.py_docs.md)

### `reshaped_outputs`

Occurrences: 3

Context: ...te_labels)         num_sequences = N // n         reshaped_outputs = logits.reshape((num_sequences, n, -1))         ...

[View in documentation](zero_shot_classification.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...esis (label) is not truncated         """         return_tensors = "pt"         if self.tokenizer.pad_token is Non...

[View in documentation](zero_shot_classification.py_docs.md)

### `sequence_pair`

Occurrences: 2

Context: ...hesis_template)          for i, (candidate_label, sequence_pair) in enumerate(zip(candidate_labels, sequence_pair...

[View in documentation](zero_shot_classification.py_docs.md)

### `sequence_pairs`

Occurrences: 8

Context: ...tr):             sequences = [sequences]          sequence_pairs = []         for sequence in sequences:          ...

[View in documentation](zero_shot_classification.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...import inspect  import numpy as np  from ..tokenization_utils import TruncationStrategy from ..utils import add...

[View in documentation](zero_shot_classification.py_docs.md)

### `top_inds`

Occurrences: 3

Context: ...xp(entail_logits).sum(-1, keepdims=True)          top_inds = list(reversed(scores[0].argsort()))         ret...

[View in documentation](zero_shot_classification.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ust be included in the model     config's :attr:*~transformers.PreTrainedConfig.label2id*.      Example:      ``...

[View in documentation](zero_shot_classification.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ForSequenceClassification` models should not use `use_cache=True` even if it's supported         model_forwar...

[View in documentation](zero_shot_classification.py_docs.md)

