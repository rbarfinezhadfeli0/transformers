# Keywords: configuration_fsmt.py

**File**: `src/transformers/models/fsmt/configuration_fsmt.py`
**Keywords extracted**: 56

---

## Keyword Index

### `DecoderConfig`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class DecoderConfig(PreTrainedConfig):     r"""     Configuration cla...

[View in documentation](configuration_fsmt.py_docs.md)

### `FSMTConfig`

Occurrences: 4

Context: ...f.is_encoder_decoder = is_encoder_decoder   class FSMTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_fsmt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2019-present, Facebook, Inc and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_fsmt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_fsmt.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...    """      model_type = "fsmt_decoder"      def __init__(self, vocab_size=0, bos_token_id=0, is_encoder_de...

[View in documentation](configuration_fsmt.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fsmt.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         activation_function (`str` or `Callable`, *optional*, defaults to `"r...

[View in documentation](configuration_fsmt.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fsmt.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "fsmt"     attribute_map = {"num_attention_heads": "encoder_attention_head...

[View in documentation](configuration_fsmt.py_docs.md)

### `bos_token_id`

Occurrences: 8

Context: ...mt_decoder"      def __init__(self, vocab_size=0, bos_token_id=0, is_encoder_decoder=True, **kwargs):         su...

[View in documentation](configuration_fsmt.py_docs.md)

### `common_kwargs`

Occurrences: 4

Context: ...en_id=2,         forced_eos_token_id=2,         **common_kwargs,     ):         self.langs = langs         self.s...

[View in documentation](configuration_fsmt.py_docs.md)

### `config`

Occurrences: 4

Context: ... facebook/wmt19-en-ru style configuration     >>> config = FSMTConfig()      >>> # Initializing a model (w...

[View in documentation](configuration_fsmt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...er the License. """FSMT configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_fsmt.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...sed to the forward method in the decoder.         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_fsmt.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_fsmt.py_docs.md)

### `decoder_embed_dim`

Occurrences: 1

Context: ...  self.d_model = d_model  # encoder_embed_dim and decoder_embed_dim          self.encoder_ffn_dim = encoder_ffn_dim  ...

[View in documentation](configuration_fsmt.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_fsmt.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...xiv", as its not explainable in one line.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fsmt.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...2):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_fsmt.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...to 2)             End of stream token id.         decoder_start_token_id (`int`, *optional*):             This model start...

[View in documentation](configuration_fsmt.py_docs.md)

### `early_stopping`

Occurrences: 4

Context: ...alty` < 0.0 encourages shorter sequences.         early_stopping (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](configuration_fsmt.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_fsmt.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ... tgt_vocab_size         self.d_model = d_model  # encoder_embed_dim and decoder_embed_dim          self.encoder_ffn_d...

[View in documentation](configuration_fsmt.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_fsmt.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...model starts decoding with `eos_token_id`         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fsmt.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_fsmt.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...aults to 1)             Padding token id.         eos_token_id (`int`, *optional*, defaults to 2)             En...

[View in documentation](configuration_fsmt.py_docs.md)

### `forced_eos_token_id`

Occurrences: 4

Context: ...lues attentions (not used by all models).         forced_eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_fsmt.py_docs.md)

### `fsmt_decoder`

Occurrences: 1

Context: ...a private helper class     """      model_type = "fsmt_decoder"      def __init__(self, vocab_size=0, bos_token_...

[View in documentation](configuration_fsmt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_fsmt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DecoderConfig(PreTrainedConfig)...

[View in documentation](configuration_fsmt.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_attention_heads": "encoder_attention_heads", "hidden_size": "d_model"}     sub_configs = {"decoder": Decode...

[View in documentation](configuration_fsmt.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_fsmt.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed to the forward method in the encoder.    ...

[View in documentation](configuration_fsmt.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ... def __init__(self, vocab_size=0, bos_token_id=0, is_encoder_decoder=True, **kwargs):         super().__init__(**kwarg...

[View in documentation](configuration_fsmt.py_docs.md)

### `length_penalty`

Occurrences: 6

Context: ...odel. 1 means             no beam search.         length_penalty (`float`, *optional*, defaults to 1)             ...

[View in documentation](configuration_fsmt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_fsmt.py_docs.md)

### `max_length`

Occurrences: 4

Context: ... token to force as the last generated token when `max_length` is reached. Usually set to             `eos_toke...

[View in documentation](configuration_fsmt.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...vations inside the fully connected layer.         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_fsmt.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...note: this is a private helper class     """      model_type = "fsmt_decoder"      def __init__(self, vocab_si...

[View in documentation](configuration_fsmt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...""      model_type = "fsmt"     attribute_map = {"num_attention_heads": "encoder_attention_heads", "hidden_size": "d_mo...

[View in documentation](configuration_fsmt.py_docs.md)

### `num_beams`

Occurrences: 5

Context: ...ether to tie input and output embeddings.         num_beams (`int`, *optional*, defaults to 5)             Nu...

[View in documentation](configuration_fsmt.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ncoder_ffn_dim         self.encoder_layers = self.num_hidden_layers = encoder_layers         self.encoder_attention_h...

[View in documentation](configuration_fsmt.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         pad_token_id (`int`, *optional*, defaults to 1)             Pa...

[View in documentation](configuration_fsmt.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fsmt.py_docs.md)

### `src_vocab_size`

Occurrences: 4

Context: ...and target_language (e.g., ['en', 'ru']).         src_vocab_size (`int`):             Vocabulary size of the encod...

[View in documentation](configuration_fsmt.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...r_attention_heads", "hidden_size": "d_model"}     sub_configs = {"decoder": DecoderConfig}      # update the de...

[View in documentation](configuration_fsmt.py_docs.md)

### `target_language`

Occurrences: 1

Context: ...r]`):             A list with source language and target_language (e.g., ['en', 'ru']).         src_vocab_size (`in...

[View in documentation](configuration_fsmt.py_docs.md)

### `tgt_vocab_size`

Occurrences: 5

Context: ...sed to the forward method in the encoder.         tgt_vocab_size (`int`):             Vocabulary size of the decod...

[View in documentation](configuration_fsmt.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...Whether this is an encoder/decoder model.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fsmt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...n_id`.      Examples:      ```python     >>> from transformers import FSMTConfig, FSMTModel      >>> # Initializ...

[View in documentation](configuration_fsmt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_fsmt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... sentences are finished per batch or not.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fsmt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...del_type = "fsmt_decoder"      def __init__(self, vocab_size=0, bos_token_id=0, is_encoder_decoder=True, **kwa...

[View in documentation](configuration_fsmt.py_docs.md)

