# Keywords: configuration_speech_to_text_2.py

**File**: `src/transformers/models/deprecated/speech_to_text_2/configuration_speech_to_text_2.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the decoder. See the [LayerDrop p...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `Speech2Text2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Speech2Text2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ention_heads", "hidden_size": "d_model"}      def __init__(         self,         vocab_size=10000,         ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ted layers in the embeddings, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "decoder_attention_head...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...e_embedding=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         max_target_pos...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .... """Speech2Text model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `d_model`

Occurrences: 6

Context: ... passed when calling [`Speech2TextModel`]         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...o/papers/1909.11556>`__ for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...ation_dropout=0.0,         init_std=0.02,         decoder_start_token_id=2,         scale_embedding=True,         pad_toke...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         max_target_positions=1024,         **k...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class Speech2Text2Config(PreTrainedCo...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_attention_heads": "decoder_attention_heads", "hidden_size": "d_model"}      def __init__(         self,    ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...vations inside the fully connected layer.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Speech2TextModel`]        ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  ```"""      model_type = "speech_to_text_2"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_a...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `max_target_positions`

Occurrences: 4

Context: ...lues attentions (not used by all models).         max_target_positions (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "speech_to_text_2"     keys_to_ignore_at_infere...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"num_attention_heads": "decoder_attention_heads", "hidden_size": "d_mo...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...p         self.use_cache = use_cache         self.num_hidden_layers = decoder_layers         self.scale_embedding = s...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...token_id=2,         scale_embedding=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ch_to_text_2"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "de...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...d=0.02,         decoder_start_token_id=2,         scale_embedding=True,         pad_token_id=1,         bos_token_i...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... 2048).      Example:      ```python     >>> from transformers import Speech2Text2Config, Speech2Text2ForCausalL...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.            ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...1909.11556)             for more details.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_speech_to_text_2.py_docs.md)

