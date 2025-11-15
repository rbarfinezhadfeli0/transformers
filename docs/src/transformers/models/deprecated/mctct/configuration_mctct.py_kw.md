# Keywords: configuration_mctct.py

**File**: `src/transformers/models/deprecated/mctct/configuration_mctct.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mctct.py_docs.md)

### `MCTCTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MCTCTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mctct.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_mctct.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ernel) != self.num_conv_layers:             raise ValueError(                 "Configuration for convolutional...

[View in documentation](configuration_mctct.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "mctct"      def __init__(         self,         vocab_size=8065,         h...

[View in documentation](configuration_mctct.py_docs.md)

### `attention_head_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         attention_head_dim (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_mctct.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.3):          ...

[View in documentation](configuration_mctct.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...    The tokenizer index of the pad token.         bos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_mctct.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """M-CTC-T model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_mctct.py_docs.md)

### `conv_channels`

Occurrences: 4

Context: ...hannels of the input to the Conv1D layer.         conv_channels (`list[int]`, *optional*):             Channel si...

[View in documentation](configuration_mctct.py_docs.md)

### `conv_dropout`

Occurrences: 4

Context: ...ed to 1 due to transposition differences.         conv_dropout (`int`, *optional*, defaults to 0.3):            ...

[View in documentation](configuration_mctct.py_docs.md)

### `conv_glu_dim`

Occurrences: 4

Context: ...    The tokenizer index of the eos token.         conv_glu_dim (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_mctct.py_docs.md)

### `conv_kernel`

Occurrences: 9

Context: ...fore applying transformer encoder layers.         conv_kernel (`Sequence[int]`, *optional*, defaults to `(7,)`)...

[View in documentation](configuration_mctct.py_docs.md)

### `conv_stride`

Occurrences: 5

Context: ...e equal             to `num_conv_layers`.         conv_stride (`Sequence[int]`, *optional*, defaults to `(3,)`)...

[View in documentation](configuration_mctct.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 4

Context: ...nnel sizes of intermediate Conv1D layers.         ctc_loss_reduction (`str`, *optional*, defaults to `"sum"`):        ...

[View in documentation](configuration_mctct.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 4

Context: ...             instance of [`MCTCTForCTC`].         ctc_zero_infinity (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mctct.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...    The tokenizer index of the bos token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mctct.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_mctct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class MCTCTConfig(PreTrainedConfig): ...

[View in documentation](configuration_mctct.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... the original             implementation.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_mctct.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         hidden_dropout_prob (`float`, *optional*, defaults to 0.3):          ...

[View in documentation](configuration_mctct.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`MCTCTModel`].         hidden_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_mctct.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mctct.py_docs.md)

### `input_channels`

Occurrences: 4

Context: ...hannels of the input to the Conv1D layer.         input_channels (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_mctct.py_docs.md)

### `input_feat_per_channel`

Occurrences: 4

Context: ...e equal             to `num_conv_layers`.         input_feat_per_channel (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_mctct.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MCTCTModel`].         hidd...

[View in documentation](configuration_mctct.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_mctct.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...h (after log-mel spectrogram extraction).         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mctct.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mctct.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 920):            ...

[View in documentation](configuration_mctct.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mctct"      def __init__(         self,       ...

[View in documentation](configuration_mctct.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_mctct.py_docs.md)

### `num_conv_layers`

Occurrences: 10

Context: ...`Conv1dSubsampler` layer during training.         num_conv_layers (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_mctct.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 36):             ...

[View in documentation](configuration_mctct.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...ut ratio for the attention probabilities.         pad_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_mctct.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rCTC`].      Example:      ```python     >>> from transformers import MCTCTConfig, MCTCTModel      >>> # Initial...

[View in documentation](configuration_mctct.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         hid...

[View in documentation](configuration_mctct.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 8065):           ...

[View in documentation](configuration_mctct.py_docs.md)

