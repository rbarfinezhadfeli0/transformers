# Keywords: configuration_time_series_transformer.py

**File**: `src/transformers/models/time_series_transformer/configuration_time_series_transformer.py`
**Keywords extracted**: 50

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...former model configuration"""  from typing import Optional, Union  from ...configuration_utils import PreTra...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TimeSeriesTransformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`TimeSeriesTransformerModel`]. It is used to     instantiate a Time Series Tr...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...tatic_categorical_features:                 raise ValueError(                     "The cardinality should be a...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._hidden_layers": "encoder_layers",     }      def __init__(         self,         prediction_length: Optiona...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `_number_of_features`

Occurrences: 2

Context: ...ure_size = input_size * len(lags_sequence) + self._number_of_features         self.d_model = d_model         self.encod...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...bability for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... connected layers for each decoder layer.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..."      model_type = "time_series_transformer"     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n"""  from typing import Optional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `context_length`

Occurrences: 4

Context: ...and we recommend to set it appropriately.         context_length (`int`, *optional*, defaults to `prediction_lengt...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...`num_static_categorical_features` is > 0.         d_model (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in encoder.         decoder_ffn_dim (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ... connected layers for each encoder layer.         decoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...2):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `distribution_output`

Occurrences: 5

Context: ...e as the             `prediction_length`.         distribution_output (`string`, *optional*, defaults to `"student_t"`)...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `embedding_dimension`

Occurrences: 8

Context: ...`num_static_categorical_features` is > 0.         embedding_dimension (`list[int]`, *optional*):             The dimens...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...ected layers in the encoder, and decoder.         encoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...Dimensionality of the transformer layers.         encoder_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ansformer architecture configuration         self.feature_size = input_size * len(lags_sequence) + self._number_...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class TimeSeriesTransformerConfig(Pre...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...eries_transformer"     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...parallel for each time step of inference.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...hich currently is the only supported one.         input_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...int = 2,         decoder_layers: int = 2,         is_encoder_decoder: bool = True,         activation_function: str = ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `lags_sequence`

Occurrences: 5

Context: ... the             scaler is set to "mean".         lags_sequence (`list[int]`, *optional*, defaults to `[1, 2, 3, ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "time_series_transformer"     attribute_map = {...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ... model. Could be either "student_t", "normal" or "negative_binomial".         loss (`string`, *optional*, defaults to...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",         "num_hidden_...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_dynamic_real_features`

Occurrences: 5

Context: ...f time features in the input time series.         num_dynamic_real_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ntion_heads": "encoder_attention_heads",         "num_hidden_layers": "encoder_layers",     }      def __init__(     ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_parallel_samples`

Occurrences: 4

Context: ... two layers of the feed-forward networks.         num_parallel_samples (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_static_categorical_features`

Occurrences: 14

Context: ...e number of dynamic real valued features.         num_static_categorical_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_static_real_features`

Occurrences: 5

Context: ...he number of static categorical features.         num_static_real_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `num_time_features`

Occurrences: 5

Context: ...ge it based on the dataset appropriately.         num_time_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `prediction_length`

Occurrences: 8

Context: ...Config`] for more information.      Args:         prediction_length (`int`):             The prediction length for th...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `student_t`

Occurrences: 3

Context: ...ution_output (`string`, *optional*, defaults to `"student_t"`):             The distribution emission head fo...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `time_series_transformer`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "time_series_transformer"     attribute_map = {         "hidden_size": "d_...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ng.          Example:      ```python     >>> from transformers import TimeSeriesTransformerConfig, TimeSeriesTra...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e Series Transformer model configuration"""  from typing import Optional, Union  from ...configuration_uti...

[View in documentation](configuration_time_series_transformer.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ormal weight initialization distribution.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_time_series_transformer.py_docs.md)

