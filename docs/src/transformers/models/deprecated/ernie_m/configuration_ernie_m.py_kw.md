# Keywords: configuration_ernie_m.py

**File**: `src/transformers/models/deprecated/ernie_m/configuration_ernie_m.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ErnieMConfig`

Occurrences: 2

Context: ...nfiguration_utils import PreTrainedConfig   class ErnieMConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_ernie_m.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g, Yu Sun, Hao Tian, Hua Wu, Haifeng Wang and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_ernie_m.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ....1):             The dropout probability used in `MultiHeadAttention` in all encoder layers to drop some attention tar...

[View in documentation](configuration_ernie_m.py_docs.md)

### `PaddlePaddle`

Occurrences: 1

Context: ...original paddlenlp repository.(https://github.com/PaddlePaddle/PaddleNLP/blob/develop/paddlenlp/transformers/ern...

[View in documentation](configuration_ernie_m.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... annotations  from ....configuration_utils import PreTrainedConfig   class ErnieMConfig(PreTrainedConfig):     r""" ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...enlp/transformers/ernie_m/configuration.py)  from __future__ import annotations  from ....configuration_utils ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...r_dropout", "num_classes": "num_labels"}      def __init__(         self,         vocab_size: int = 250002, ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `act_dropout`

Occurrences: 4

Context: ...ropout ratio for the classification head.         act_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...ernie_m/configuration.py)  from __future__ import annotations  from ....configuration_utils import PreTrainedCo...

[View in documentation](configuration_ernie_m.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...eMModel`.     """      model_type = "ernie_m"     attribute_map: dict[str, str] = {"dropout": "classifier_dropout...

[View in documentation](configuration_ernie_m.py_docs.md)

### `base_pytorch`

Occurrences: 2

Context: ...ion to that of the `Ernie-M`     [susnato/ernie-m-base_pytorch](https://huggingface.co/susnato/ernie-m-base_pyto...

[View in documentation](configuration_ernie_m.py_docs.md)

### `classifier_dropout`

Occurrences: 5

Context: ...n used by the layer normalization layers.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_ernie_m.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...py)  from __future__ import annotations  from ....configuration_utils import PreTrainedConfig   class ErnieMConfig(PreT...

[View in documentation](configuration_ernie_m.py_docs.md)

### `ernie_m`

Occurrences: 2

Context: ...dle/PaddleNLP/blob/develop/paddlenlp/transformers/ernie_m/configuration.py)  from __future__ import annotat...

[View in documentation](configuration_ernie_m.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...rmediate_size is larger than hidden_size.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...orted activation functions are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...when calling             [`ErnieMModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... length             of an input sequence.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...aults to 250002):             Vocabulary size of `inputs_ids` in [`ErnieMModel`]. Also is the vocab size of to...

[View in documentation](configuration_ernie_m.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...der layers to drop some attention target.         max_position_embeddings (`int`, *optional*, defaults to 514):            ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ts are initialized in `ErnieMModel`.     """      model_type = "ernie_m"     attribute_map: dict[str, str] = {...

[View in documentation](configuration_ernie_m.py_docs.md)

### `normal_initializer`

Occurrences: 1

Context: ... in `ErnieMEncoderLayer` after activation.      A normal_initializer initializes weight matrices as normal distributio...

[View in documentation](configuration_ernie_m.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...ct[str, str] = {"dropout": "classifier_dropout", "num_classes": "num_labels"}      def __init__(         self, ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...g layer, encoder layers and pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_ernie_m.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...{"dropout": "classifier_dropout", "num_classes": "num_labels"}      def __init__(         self,         vocab_...

[View in documentation](configuration_ernie_m.py_docs.md)

### `original`

Occurrences: 1

Context: .... """ErnieM model configuration""" # Adapted from original paddlenlp repository.(https://github.com/PaddlePa...

[View in documentation](configuration_ernie_m.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...           token in the token vocabulary.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_ernie_m.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 250002):         ...

[View in documentation](configuration_ernie_m.py_docs.md)

