# Keywords: token_classification.py

**File**: `src/transformers/pipelines/token_classification.py`
**Keywords extracted**: 113

---

## Keyword Index

### `AggregationStrategy`

Occurrences: 26

Context: ...lit_into_words, offset_mapping, delimiter   class AggregationStrategy(ExplicitEnum):     """All the valid aggregation s...

[View in documentation](token_classification.py_docs.md)

### `ArgumentHandler`

Occurrences: 2

Context: ...ings,     is_torch_available, ) from .base import ArgumentHandler, ChunkPipeline, Dataset, build_pipeline_init_args...

[View in documentation](token_classification.py_docs.md)

### `BasicTokenizer`

Occurrences: 2

Context: ...s np  from ..models.bert.tokenization_bert import BasicTokenizer from ..utils import (     ExplicitEnum,     add_e...

[View in documentation](token_classification.py_docs.md)

### `ChunkPipeline`

Occurrences: 2

Context: ...h_available, ) from .base import ArgumentHandler, ChunkPipeline, Dataset, build_pipeline_init_args   if is_torch_...

[View in documentation](token_classification.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...t import BasicTokenizer from ..utils import (     ExplicitEnum,     add_end_docstrings,     is_torch_available, ...

[View in documentation](token_classification.py_docs.md)

### `GeneratorType`

Occurrences: 1

Context: ...ance(inputs, Dataset) or isinstance(inputs, types.GeneratorType):             return inputs, is_split_into_words,...

[View in documentation](token_classification.py_docs.md)

### `MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING_NAMES   class TokenClassificationArgumentHandler(Argume...

[View in documentation](token_classification.py_docs.md)

### `ModelForTokenClassification`

Occurrences: 1

Context: ...     Named Entity Recognition pipeline using any `ModelForTokenClassification`. See the [named entity recognition     examples]...

[View in documentation](token_classification.py_docs.md)

### `NerPipeline`

Occurrences: 1

Context: ...ty_group_disagg))          return entity_groups   NerPipeline = TokenClassificationPipeline ...

[View in documentation](token_classification.py_docs.md)

### `TokenClassificationArgumentHandler`

Occurrences: 2

Context: ...EL_FOR_TOKEN_CLASSIFICATION_MAPPING_NAMES   class TokenClassificationArgumentHandler(ArgumentHandler):     """     Handles arguments f...

[View in documentation](token_classification.py_docs.md)

### `TokenClassificationPipeline`

Occurrences: 3

Context: ...:     """All the valid aggregation strategies for TokenClassificationPipeline"""      NONE = "none"     SIMPLE = "simple"     F...

[View in documentation](token_classification.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ... fallback heuristic",                             UserWarning,                         )                     is...

[View in documentation](token_classification.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ..., None, delimiter         else:             raise ValueError("At least one input is required.")          offse...

[View in documentation](token_classification.py_docs.md)

### `__call__`

Occurrences: 6

Context: ...uments for token classification.     """      def __call__(self, inputs: str | list[str], **kwargs):        ...

[View in documentation](token_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...actor = False     _load_tokenizer = True      def __init__(self, args_parser=TokenClassificationArgumentHand...

[View in documentation](token_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...hars_map              yield model_inputs      def _forward(self, model_inputs):         # Forward         sp...

[View in documentation](token_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...         self._args_parser = args_parser      def _sanitize_parameters(         self,         ignore_labels=None,       ...

[View in documentation](token_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...nizer from ..utils import (     ExplicitEnum,     add_end_docstrings,     is_torch_available, ) from .base import Argu...

[View in documentation](token_classification.py_docs.md)

### `aggregate`

Occurrences: 3

Context: ...            )             grouped_entities = self.aggregate(pre_entities, aggregation_strategy)             #...

[View in documentation](token_classification.py_docs.md)

### `aggregate_overlapping_entities`

Occurrences: 2

Context: ...f num_chunks > 1:             all_entities = self.aggregate_overlapping_entities(all_entities)         return all_entities      de...

[View in documentation](token_classification.py_docs.md)

### `aggregate_word`

Occurrences: 3

Context: ...    return self.group_entities(entities)      def aggregate_word(self, entities: list[dict], aggregation_strategy:...

[View in documentation](token_classification.py_docs.md)

### `aggregate_words`

Occurrences: 2

Context: ...entity)         else:             entities = self.aggregate_words(pre_entities, aggregation_strategy)          if a...

[View in documentation](token_classification.py_docs.md)

### `aggregated_entities`

Occurrences: 4

Context: ...orted(entities, key=lambda x: x["start"])         aggregated_entities = []         previous_entity = entities[0]       ...

[View in documentation](token_classification.py_docs.md)

### `aggregation_strategy`

Occurrences: 45

Context: ...efaults to `False`):             DEPRECATED, use `aggregation_strategy` instead. Whether or not to group the tokens corr...

[View in documentation](token_classification.py_docs.md)

### `all_entities`

Occurrences: 5

Context: ...s None:             ignore_labels = ["O"]         all_entities = []          # Get map from the first output, it...

[View in documentation](token_classification.py_docs.md)

### `all_outputs`

Occurrences: 5

Context: ...odel_inputs,         }      def postprocess(self, all_outputs, aggregation_strategy=AggregationStrategy.NONE, i...

[View in documentation](token_classification.py_docs.md)

### `args_parser`

Occurrences: 2

Context: ...   _load_tokenizer = True      def __init__(self, args_parser=TokenClassificationArgumentHandler(), **kwargs): ...

[View in documentation](token_classification.py_docs.md)

### `average_scores`

Occurrences: 3

Context: ...ty["scores"] for entity in entities])             average_scores = np.nanmean(scores, axis=0)             entity_i...

[View in documentation](token_classification.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ... 0:             inputs = list(inputs)             batch_size = len(inputs)         elif isinstance(inputs, str...

[View in documentation](token_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...e import ArgumentHandler, ChunkPipeline, Dataset, build_pipeline_init_args   if is_torch_available():     import torch      ...

[View in documentation](token_classification.py_docs.md)

### `char_offset`

Occurrences: 4

Context: ...       delimiter_len = len(delimiter)             char_offset = 0             for word in words:               ...

[View in documentation](token_classification.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...         super().__init__(**kwargs)          self.check_model_type(MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING_NAMES)    ...

[View in documentation](token_classification.py_docs.md)

### `continuing_subword_prefix`

Occurrences: 1

Context: ...                self.tokenizer._tokenizer.model, "continuing_subword_prefix", None                 ):                     # T...

[View in documentation](token_classification.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...      continue              word = self.tokenizer.convert_ids_to_tokens(int(input_ids[idx]))             if offset_mappin...

[View in documentation](token_classification.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...nStrategy) -> dict:         word = self.tokenizer.convert_tokens_to_string([entity["word"] for entity in entities])         ...

[View in documentation](token_classification.py_docs.md)

### `current_length`

Occurrences: 3

Context: ...start"] < previous_entity["end"]:                 current_length = entity["end"] - entity["start"]                ...

[View in documentation](token_classification.py_docs.md)

### `default_input_names`

Occurrences: 1

Context: ...models?filter=token-classification).     """      default_input_names = "sequences"      _load_processor = False     _l...

[View in documentation](token_classification.py_docs.md)

### `delimiter_len`

Occurrences: 2

Context: ...es             word_to_chars_map = []             delimiter_len = len(delimiter)             char_offset = 0     ...

[View in documentation](token_classification.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...)          self._basic_tokenizer = BasicTokenizer(do_lower_case=False)         self._args_parser = args_parser   ...

[View in documentation](token_classification.py_docs.md)

### `end_ind`

Occurrences: 7

Context: ...t_mapping is not None:                 start_ind, end_ind = offset_mapping[idx]                  # If the i...

[View in documentation](token_classification.py_docs.md)

### `entity_group`

Occurrences: 16

Context: ... token_classifier(sentence)     >>> tokens     [{'entity_group': 'PER', 'score': 0.9931, 'word': 'jean-baptiste'...

[View in documentation](token_classification.py_docs.md)

### `entity_group_disagg`

Occurrences: 9

Context: ....         """          entity_groups = []         entity_group_disagg = []          for entity in entities:            ...

[View in documentation](token_classification.py_docs.md)

### `entity_groups`

Occurrences: 4

Context: ...s predicted by the pipeline.         """          entity_groups = []         entity_group_disagg = []          fo...

[View in documentation](token_classification.py_docs.md)

### `entity_idx`

Occurrences: 6

Context: ...  for pre_entity in pre_entities:                 entity_idx = pre_entity["scores"].argmax()                 s...

[View in documentation](token_classification.py_docs.md)

### `entity_name`

Occurrences: 6

Context: ...       return entity_group      def get_tag(self, entity_name: str) -> tuple[str, str]:         if entity_name....

[View in documentation](token_classification.py_docs.md)

### `gather_pre_entities`

Occurrences: 2

Context: ..., keepdims=True)              pre_entities = self.gather_pre_entities(                 sentence,                 input_...

[View in documentation](token_classification.py_docs.md)

### `get_tag`

Occurrences: 3

Context: ...],         }         return entity_group      def get_tag(self, entity_name: str) -> tuple[str, str]:      ...

[View in documentation](token_classification.py_docs.md)

### `group_entities`

Occurrences: 2

Context: ...:             return entities         return self.group_entities(entities)      def aggregate_word(self, entities:...

[View in documentation](token_classification.py_docs.md)

### `group_sub_entities`

Occurrences: 3

Context: ..._strategy))         return word_entities      def group_sub_entities(self, entities: list[dict]) -> dict:         """ ...

[View in documentation](token_classification.py_docs.md)

### `grouped_entities`

Occurrences: 9

Context: ...:             A list of labels to ignore.         grouped_entities (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](token_classification.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_tokenizer=True),     r"""         ignore_labels (`list[str]...

[View in documentation](token_classification.py_docs.md)

### `ignore_labels`

Occurrences: 11

Context: ...e_init_args(has_tokenizer=True),     r"""         ignore_labels (`list[str]`, defaults to `["O"]`):             A...

[View in documentation](token_classification.py_docs.md)

### `ignore_subwords`

Occurrences: 6

Context: ...    grouped_entities: bool | None = None,         ignore_subwords: bool | None = None,         aggregation_strategy...

[View in documentation](token_classification.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ..._mapping", None)         num_chunks = len(inputs["input_ids"])          for i in range(num_chunks):          ...

[View in documentation](token_classification.py_docs.md)

### `is_fast`

Occurrences: 4

Context: ...y.AVERAGE}                 and not self.tokenizer.is_fast             ):                 raise ValueError( ...

[View in documentation](token_classification.py_docs.md)

### `is_last`

Occurrences: 5

Context: ...nce if i == 0 else None             model_inputs["is_last"] = i == num_chunks - 1             if word_to_ch...

[View in documentation](token_classification.py_docs.md)

### `is_split_into_words`

Occurrences: 21

Context: ...self, inputs: str | list[str], **kwargs):         is_split_into_words = kwargs.get("is_split_into_words", False)       ...

[View in documentation](token_classification.py_docs.md)

### `is_subword`

Occurrences: 7

Context: ...             # to fuse tokens                     is_subword = len(word) != len(word_ref)                 else...

[View in documentation](token_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...t (     ExplicitEnum,     add_end_docstrings,     is_torch_available, ) from .base import ArgumentHandler, ChunkPipeli...

[View in documentation](token_classification.py_docs.md)

### `last_bi`

Occurrences: 1

Context: ... tag = self.get_tag(entity["entity"])             last_bi, last_tag = self.get_tag(entity_group_disagg[-1][...

[View in documentation](token_classification.py_docs.md)

### `last_tag`

Occurrences: 2

Context: ...lf.get_tag(entity["entity"])             last_bi, last_tag = self.get_tag(entity_group_disagg[-1]["entity"])...

[View in documentation](token_classification.py_docs.md)

### `max_entity`

Occurrences: 2

Context: ..._strategy == AggregationStrategy.MAX:             max_entity = max(entities, key=lambda entity: entity["scores...

[View in documentation](token_classification.py_docs.md)

### `model_inputs`

Occurrences: 16

Context: ...          for i in range(num_chunks):             model_inputs = {k: v[i].unsqueeze(0) for k, v in inputs.items(...

[View in documentation](token_classification.py_docs.md)

### `model_max_length`

Occurrences: 6

Context: ...The text is split into chunks of size             model_max_length. Works only with fast tokenizers and `aggregation...

[View in documentation](token_classification.py_docs.md)

### `model_outputs`

Occurrences: 9

Context: ..._outputs[0].get("word_to_chars_map")          for model_outputs in all_outputs:             if model_outputs["log...

[View in documentation](token_classification.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING_NAM...

[View in documentation](token_classification.py_docs.md)

### `new_entity`

Occurrences: 2

Context: ...alueError("Invalid aggregation_strategy")         new_entity = {             "entity": entity,             "sc...

[View in documentation](token_classification.py_docs.md)

### `num_chunks`

Occurrences: 5

Context: ...s.pop("overflow_to_sample_mapping", None)         num_chunks = len(inputs["input_ids"])          for i in rang...

[View in documentation](token_classification.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...warnings from typing import Any, overload  import numpy as np  from ..models.bert.tokenization_bert impor...

[View in documentation](token_classification.py_docs.md)

### `offset_mapping`

Occurrences: 33

Context: ...Error("At least one input is required.")          offset_mapping = kwargs.get("offset_mapping")         if offset_...

[View in documentation](token_classification.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 1

Context: ...rted with fast tokenizers.")          inputs.pop("overflow_to_sample_mapping", None)         num_chunks = len(inputs["input_id...

[View in documentation](token_classification.py_docs.md)

### `pipeline`

Occurrences: 13

Context: ...ptional*):             If stride is provided, the pipeline is applied on all the text. The text is split int...

[View in documentation](token_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This token recognition pipeline can current...

[View in documentation](token_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...p,             **model_inputs,         }      def postprocess(self, all_outputs, aggregation_strategy=Aggregati...

[View in documentation](token_classification.py_docs.md)

### `postprocess_params`

Occurrences: 4

Context: ...arams["offset_mapping"] = offset_mapping          postprocess_params = {}         if grouped_entities is not None or i...

[View in documentation](token_classification.py_docs.md)

### `pre_entities`

Occurrences: 8

Context: ...fted_exp.sum(axis=-1, keepdims=True)              pre_entities = self.gather_pre_entities(                 sente...

[View in documentation](token_classification.py_docs.md)

### `pre_entity`

Occurrences: 9

Context: ...e                 is_subword = False              pre_entity = {                 "word": word,                ...

[View in documentation](token_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def preprocess(self, sentence, offset_mapping=None, **preprocess...

[View in documentation](token_classification.py_docs.md)

### `preprocess_params`

Occurrences: 10

Context: ...     delimiter: str | None = None,     ):         preprocess_params = {}         preprocess_params["is_split_into_wor...

[View in documentation](token_classification.py_docs.md)

### `previous_entity`

Occurrences: 10

Context: ...start"])         aggregated_entities = []         previous_entity = entities[0]         for entity in entities:    ...

[View in documentation](token_classification.py_docs.md)

### `previous_length`

Occurrences: 3

Context: ...= entity["end"] - entity["start"]                 previous_length = previous_entity["end"] - previous_entity["start...

[View in documentation](token_classification.py_docs.md)

### `previous_type`

Occurrences: 1

Context: ... "B":                 # Modify subword type to be previous_type                 entity_group_disagg.append(entity...

[View in documentation](token_classification.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ...     return_special_tokens_mask=True,             return_offsets_mapping=self.tokenizer.is_fast,             **tokenizer_p...

[View in documentation](token_classification.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...    tokenizer_params = {                         "return_overflowing_tokens": True,                         "padding": True, ...

[View in documentation](token_classification.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...",             truncation=truncation,             return_special_tokens_mask=True,             return_offsets_mapping=self.tok...

[View in documentation](token_classification.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...enizer(             text_to_tokenize,             return_tensors="pt",             truncation=truncation,         ...

[View in documentation](token_classification.py_docs.md)

### `shifted_exp`

Occurrences: 3

Context: ...p.max(logits, axis=-1, keepdims=True)             shifted_exp = np.exp(logits - maxes)             scores = shi...

[View in documentation](token_classification.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...scores in enumerate(scores):             # Filter special_tokens             if special_tokens_mask[idx]:         ...

[View in documentation](token_classification.py_docs.md)

### `special_tokens_mask`

Occurrences: 9

Context: ...rd(self, model_inputs):         # Forward         special_tokens_mask = model_inputs.pop("special_tokens_mask")        ...

[View in documentation](token_classification.py_docs.md)

### `start_char`

Occurrences: 3

Context: ...f word_index is not None:                         start_char, _ = word_to_chars_map[word_index]               ...

[View in documentation](token_classification.py_docs.md)

### `start_ind`

Occurrences: 11

Context: ...   if offset_mapping is not None:                 start_ind, end_ind = offset_mapping[idx]                  #...

[View in documentation](token_classification.py_docs.md)

### `task_summary`

Occurrences: 1

Context: ...ee the [named entity recognition     examples](../task_summary#named-entity-recognition) for more information.  ...

[View in documentation](token_classification.py_docs.md)

### `text_to_tokenize`

Occurrences: 3

Context: ...as the actual input for the tokenizer             text_to_tokenize = words             tokenizer_params["is_split_in...

[View in documentation](token_classification.py_docs.md)

### `token_classifier`

Occurrences: 2

Context: ...   >>> from transformers import pipeline      >>> token_classifier = pipeline(model="Jean-Baptiste/camembert-ner", a...

[View in documentation](token_classification.py_docs.md)

### `token_scores`

Occurrences: 2

Context: ...ion"""         pre_entities = []         for idx, token_scores in enumerate(scores):             # Filter specia...

[View in documentation](token_classification.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ... overload  import numpy as np  from ..models.bert.tokenization_bert import BasicTokenizer from ..utils import (     E...

[View in documentation](token_classification.py_docs.md)

### `tokenizer_params`

Occurrences: 7

Context: ...   if self.tokenizer.is_fast:                     tokenizer_params = {                         "return_overflowing_t...

[View in documentation](token_classification.py_docs.md)

### `torch`

Occurrences: 4

Context: ...e_init_args   if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](token_classification.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mation.      Example:      ```python     >>> from transformers import pipeline      >>> token_classifier = pipel...

[View in documentation](token_classification.py_docs.md)

### `types`

Occurrences: 2

Context: ...import types import warnings from typing import Any, overload ...

[View in documentation](token_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import types import warnings from typing import Any, overload  import numpy as np  from .....

[View in documentation](token_classification.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...         if int(input_ids[idx]) == self.tokenizer.unk_token_id:                     word = word_ref             ...

[View in documentation](token_classification.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...import types import warnings from typing import Any, overload  import numpy as...

[View in documentation](token_classification.py_docs.md)

### `word_entities`

Occurrences: 4

Context: ...egies are invalid for word aggregation")          word_entities = []         word_group = None         for entity...

[View in documentation](token_classification.py_docs.md)

### `word_group`

Occurrences: 8

Context: ...aggregation")          word_entities = []         word_group = None         for entity in entities:           ...

[View in documentation](token_classification.py_docs.md)

### `word_ids`

Occurrences: 13

Context: ...rs_map is not None:                 model_inputs["word_ids"] = inputs.word_ids(i)                 model_inpu...

[View in documentation](token_classification.py_docs.md)

### `word_index`

Occurrences: 3

Context: ...ord_to_chars_map is not None:                     word_index = word_ids[idx]                     if word_index...

[View in documentation](token_classification.py_docs.md)

### `word_ref`

Occurrences: 3

Context: ...         end_ind = end_ind.item()                 word_ref = sentence[start_ind:end_ind]                 if ...

[View in documentation](token_classification.py_docs.md)

### `word_to_chars_map`

Occurrences: 17

Context: ... and self.tokenizer.model_max_length > 0          word_to_chars_map = None         is_split_into_words = preprocess_p...

[View in documentation](token_classification.py_docs.md)

