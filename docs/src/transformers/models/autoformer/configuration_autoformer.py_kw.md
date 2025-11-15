# Keywords: configuration_autoformer.py

**File**: `src/transformers/models/autoformer/configuration_autoformer.py`
**Keywords extracted**: 53

---

## Keyword Index

### `AutoCorrelation`

Occurrences: 1

Context: ...l*, defaults to 3):             "Attention" (i.e. AutoCorrelation mechanism) factor which is used to find top k aut...

[View in documentation](configuration_autoformer.py_docs.md)

### `AutoformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class AutoformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_autoformer.py_docs.md)

### `AutoformerModel`

Occurrences: 3

Context: ...guration class to store the configuration of an [`AutoformerModel`]. It is used to instantiate an     Autoformer mo...

[View in documentation](configuration_autoformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_autoformer.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...former model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_autoformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_autoformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...tatic_categorical_features:                 raise ValueError(                     "The cardinality should be a...

[View in documentation](configuration_autoformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._hidden_layers": "encoder_layers",     }      def __init__(         self,         prediction_length: Optiona...

[View in documentation](configuration_autoformer.py_docs.md)

### `_number_of_features`

Occurrences: 2

Context: ...ize = input_size * len(self.lags_sequence) + self._number_of_features         self.d_model = d_model         self.encod...

[View in documentation](configuration_autoformer.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...bability for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_autoformer.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_autoformer.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... connected layers for each decoder layer.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_autoformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...fig     ```"""      model_type = "autoformer"     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_autoformer.py_docs.md)

### `autocorrelation_factor`

Occurrences: 4

Context: ...d of the Decomposition             Layer.         autocorrelation_factor (`int`, *optional*, defaults to 3):             "...

[View in documentation](configuration_autoformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_autoformer.py_docs.md)

### `context_length`

Occurrences: 5

Context: ...rds, the prediction horizon of the model.         context_length (`int`, *optional*, defaults to `prediction_lengt...

[View in documentation](configuration_autoformer.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...`num_static_categorical_features` is > 0.         d_model (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_autoformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_autoformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in encoder.         decoder_ffn_dim (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_autoformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ... connected layers for each encoder layer.         decoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_autoformer.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...2):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_autoformer.py_docs.md)

### `distribution_output`

Occurrences: 5

Context: ...e as the             `prediction_length`.         distribution_output (`string`, *optional*, defaults to `"student_t"`)...

[View in documentation](configuration_autoformer.py_docs.md)

### `embedding_dimension`

Occurrences: 8

Context: ...`num_static_categorical_features` is > 0.         embedding_dimension (`list[int]`, *optional*):             The dimens...

[View in documentation](configuration_autoformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_autoformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_autoformer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...ected layers in the encoder, and decoder.         encoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_autoformer.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...Dimensionality of the transformer layers.         encoder_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_autoformer.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ansformer architecture configuration         self.feature_size = input_size * len(self.lags_sequence) + self._nu...

[View in documentation](configuration_autoformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class AutoformerConfig(PreTrainedConf...

[View in documentation](configuration_autoformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ype = "autoformer"     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](configuration_autoformer.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...parallel for each time step of inference.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_autoformer.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...hich currently is the only supported one.         input_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_autoformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...t = 0.02,         use_cache: bool = True,         is_encoder_decoder=True,         # Autoformer arguments         labe...

[View in documentation](configuration_autoformer.py_docs.md)

### `label_length`

Occurrences: 4

Context: ...cable to the model) to speed up decoding.         label_length (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_autoformer.py_docs.md)

### `lags_sequence`

Occurrences: 5

Context: ...case of             multivariate targets.         lags_sequence (`list[int]`, *optional*, defaults to `[1, 2, 3, ...

[View in documentation](configuration_autoformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_autoformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "autoformer"     attribute_map = {         "hid...

[View in documentation](configuration_autoformer.py_docs.md)

### `moving_average`

Occurrences: 4

Context: ...          non-autoregressive generation).         moving_average (`int`, *optional*, defaults to 25):             ...

[View in documentation](configuration_autoformer.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ... model. Could be either "student_t", "normal" or "negative_binomial".         loss (`string`, *optional*, defaults to...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",         "num_hidden_...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_dynamic_real_features`

Occurrences: 5

Context: ...f time features in the input time series.         num_dynamic_real_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ntion_heads": "encoder_attention_heads",         "num_hidden_layers": "encoder_layers",     }      def __init__(     ...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_parallel_samples`

Occurrences: 4

Context: ... two layers of the feed-forward networks.         num_parallel_samples (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_static_categorical_features`

Occurrences: 14

Context: ...e number of dynamic real valued features.         num_static_categorical_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_static_real_features`

Occurrences: 5

Context: ...he number of static categorical features.         num_static_real_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_autoformer.py_docs.md)

### `num_time_features`

Occurrences: 5

Context: ...      Whether to scale the input targets.         num_time_features (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_autoformer.py_docs.md)

### `prediction_length`

Occurrences: 7

Context: ...Config`] for more information.      Args:         prediction_length (`int`):             The prediction length for th...

[View in documentation](configuration_autoformer.py_docs.md)

### `student_t`

Occurrences: 3

Context: ...ution_output (`string`, *optional*, defaults to `"student_t"`):             The distribution emission head fo...

[View in documentation](configuration_autoformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...5.           Example:      ```python     >>> from transformers import AutoformerConfig, AutoformerModel      >>>...

[View in documentation](configuration_autoformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """Autoformer model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_autoformer.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ormal weight initialization distribution.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_autoformer.py_docs.md)

