# Keywords: configuration_bigbird_pegasus.py

**File**: `src/transformers/models/bigbird_pegasus/configuration_bigbird_pegasus.py`
**Keywords extracted**: 55

---

## Keyword Index

### `BigBirdPegasus`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """BigBirdPegasus model configuration"""  from ...configuration_uti...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BigBirdPegasusConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BigBirdPegasusModel`]. It is used to instantiate     an BigBirdPegasu...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright Google Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ropout_prob": "attention_dropout",     }      def __init__(         self,         vocab_size=96103,         ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "attention_probs_dropout_prob": "attention_dropout",     }      def __init__(  ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `attention_type`

Occurrences: 6

Context: ...lues attentions (not used by all models).         attention_type (`str`, *optional*, defaults to `"block_sparse"`)...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "encoder_atten...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `bigbird_pegasus`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "bigbird_pegasus"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `block_size`

Occurrences: 4

Context: ...Whether to use bias in query, key, value.         block_size (`int`, *optional*, defaults to 64)             S...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `block_sparse`

Occurrences: 5

Context: ... attention_type (`str`, *optional*, defaults to `"block_sparse"`)             Whether to use block sparse attent...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...e_embedding=True,         pad_token_id=0,         bos_token_id=2,         eos_token_id=1,         attention_type...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...vations inside the fully connected layer.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."""BigBirdPegasus model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...sed when calling [`BigBirdPegasusModel`].         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...6):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...ation_dropout=0.0,         init_std=0.02,         decoder_start_token_id=2,         classifier_dropout=0.0,         scale_...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...6):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...nsion of the layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=2,         eos_token_id=1,         attention_type="block_sparse",  # only...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BigBirdPegasusConfig(PreTrained...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...)             Whether to rescale embeddings with (hidden_size ** 0.5).      Example:      ```python     >>> fro...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...ust in case (e.g., 1024 or 2048 or 4096).         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`BigBirdPegasusModel`].    ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...er_layerdrop=0.0,         use_cache=True,         is_encoder_decoder=True,         activation_function="gelu_new",    ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...   ```"""      model_type = "bigbird_pegasus"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        The dropout ratio for classifier.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "bigbird_pegasus"     keys_to_ignore_at_inferen...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "encoder_attention_heads",         "hidden_size...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...t         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.scale_embedding = s...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `num_random_blocks`

Occurrences: 4

Context: ... when `attention_type == "block_sparse"`.         num_random_blocks (`int`, *optional*, defaults to 3)             Ea...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `original_full`

Occurrences: 1

Context: ...n^2 complexity) in encoder. Possible values are `"original_full"` and `"block_sparse"`.         use_bias (`bool`,...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ropout=0.0,         scale_embedding=True,         pad_token_id=0,         bos_token_id=2,         eos_token_id=1...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...bird_pegasus"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...ken_id=2,         classifier_dropout=0.0,         scale_embedding=True,         pad_token_id=0,         bos_token_i...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `scale_embeddings`

Occurrences: 1

Context: ...tion_type ==             "block_sparse"`.         scale_embeddings (`bool`, *optional*, defaults to `True`)         ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...* 0.5).      Example:      ```python     >>> from transformers import BigBirdPegasusConfig, BigBirdPegasusModel ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         enc...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...e `"original_full"` and `"block_sparse"`.         use_bias (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...1909.11556)             for more details.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 96103):          ...

[View in documentation](configuration_bigbird_pegasus.py_docs.md)

