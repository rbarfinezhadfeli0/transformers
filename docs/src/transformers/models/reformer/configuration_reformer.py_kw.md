# Keywords: configuration_reformer.py

**File**: `src/transformers/models/reformer/configuration_reformer.py`
**Keywords extracted**: 61

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2020 The Trax Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_reformer.py_docs.md)

### `LocalSelfAttention`

Occurrences: 6

Context: ...SHSelfAttention layer             (`"lsh"`) and a LocalSelfAttention layer (`"local"`).              For more informat...

[View in documentation](configuration_reformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_reformer.py_docs.md)

### `ReFormer`

Occurrences: 1

Context: ...will yield a similar configuration to that of the ReFormer     [google/reformer-crime-and-punishment](https:...

[View in documentation](configuration_reformer.py_docs.md)

### `ReformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ReformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_reformer.py_docs.md)

### `ReformerModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`ReformerModel`]. It is used to instantiate a     Reformer model...

[View in documentation](configuration_reformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._buckets_states"]     attribute_map = {}      def __init__(         self,         attention_head_size=64,   ...

[View in documentation](configuration_reformer.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         attention_head_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_reformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...r or not to use a causal mask in addition to the `attention_mask` passed to [`ReformerModel`]. When             us...

[View in documentation](configuration_reformer.py_docs.md)

### `attn_layers`

Occurrences: 5

Context: ...he projected key, query and value vectors         attn_layers (`list[str]`, *optional*, defaults to `["local", ...

[View in documentation](configuration_reformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ignore_at_inference = ["past_buckets_states"]     attribute_map = {}      def __init__(         self,         att...

[View in documentation](configuration_reformer.py_docs.md)

### `axial_norm_std`

Occurrences: 4

Context: ...gs](reformer#axial-positional-encodings).         axial_norm_std (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_reformer.py_docs.md)

### `axial_pos_embds`

Occurrences: 4

Context: ...ttention](reformer#local-self-attention).         axial_pos_embds (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_reformer.py_docs.md)

### `axial_pos_embds_dim`

Occurrences: 4

Context: ...gs](reformer#axial-positional-encodings).         axial_pos_embds_dim (`list[int]`, *optional*, defaults to `[64, 192]`...

[View in documentation](configuration_reformer.py_docs.md)

### `axial_pos_shape`

Occurrences: 4

Context: ...e axial             positional encodings.         axial_pos_shape (`list[int]`, *optional*, defaults to `[64, 64]`)...

[View in documentation](configuration_reformer.py_docs.md)

### `chunk_size_lm_head`

Occurrences: 4

Context: ...gs](reformer#axial-positional-encodings).         chunk_size_lm_head (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_reformer.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...lues attentions (not used by all models).         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_reformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """Reformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_reformer.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ork?](../glossary#feed-forward-chunking).         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_reformer.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ...faults to 512):             Dimensionality of the feed_forward layer in the residual attention block.         ha...

[View in documentation](configuration_reformer.py_docs.md)

### `feed_forward_size`

Occurrences: 4

Context: ...e token id for the end-of-sentence token.         feed_forward_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_reformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ck. If string, `"gelu"`, `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_reformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ReformerConfig(PreTrainedConfig...

[View in documentation](configuration_reformer.py_docs.md)

### `hash_seed`

Occurrences: 5

Context: ...rd layer in the residual attention block.         hash_seed (`int`, *optional*):             Seed that can be...

[View in documentation](configuration_reformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ations in local sensitive hashing scheme.         hidden_act (`str` or `Callable`, *optional*, defaults to `"r...

[View in documentation](configuration_reformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_reformer.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_reformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... states of the residual attention blocks.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_reformer.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`ReformerModel`].         t...

[View in documentation](configuration_reformer.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_reformer.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nfig     ``` """      model_type = "reformer"     keys_to_ignore_at_inference = ["past_buckets_states"]     attribute_map = {} ...

[View in documentation](configuration_reformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...g, this argument should be set to `True`.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_reformer.py_docs.md)

### `local_attention_probs_dropout_prob`

Occurrences: 4

Context: ...lfAttention` layer in addition to itself.         local_attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_reformer.py_docs.md)

### `local_attn_chunk_length`

Occurrences: 3

Context: ... local_attention_probs_dropout_prob=0.05,         local_attn_chunk_length=64,         lsh_attn_chunk_length=64,         lsh...

[View in documentation](configuration_reformer.py_docs.md)

### `local_chunk_length`

Occurrences: 1

Context: ...n used by the layer normalization layers.         local_chunk_length (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_reformer.py_docs.md)

### `local_num_chunks_after`

Occurrences: 4

Context: ... in `LocalSelfAttention` layer to itself.         local_num_chunks_after (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_reformer.py_docs.md)

### `local_num_chunks_before`

Occurrences: 4

Context: ...         length (chunked self attention).         local_num_chunks_before (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_reformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_reformer.py_docs.md)

### `lsh_attention_probs_dropout_prob`

Occurrences: 4

Context: ...to in `LSHSelfAttention` layer to itself.         lsh_attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_reformer.py_docs.md)

### `lsh_attn_chunk_length`

Occurrences: 4

Context: ...on probabilities in `LocalSelfAttention`.         lsh_attn_chunk_length (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_reformer.py_docs.md)

### `lsh_chunk_length`

Occurrences: 1

Context: ...approximately equal             sequence length / lsh_chunk_length. If `num_buckets` not set, a good value is calcul...

[View in documentation](configuration_reformer.py_docs.md)

### `lsh_num_chunks_after`

Occurrences: 4

Context: ...to in `LSHSelfAttention` layer to itself.         lsh_num_chunks_after (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_reformer.py_docs.md)

### `lsh_num_chunks_before`

Occurrences: 4

Context: ...         length (chunked self attention).         lsh_num_chunks_before (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_reformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tion probabilities in `LSHSelfAttention`.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_reformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...>>> configuration = model.config     ``` """      model_type = "reformer"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_reformer.py_docs.md)

### `normal_initializer`

Occurrences: 1

Context: ...o 1.0):             The standard deviation of the normal_initializer for initializing the weight matrices of the axial...

[View in documentation](configuration_reformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_reformer.py_docs.md)

### `num_buckets`

Occurrences: 12

Context: ...tention layer in the Transformer encoder.         num_buckets (`int` or `list[int]`, *optional*):             N...

[View in documentation](configuration_reformer.py_docs.md)

### `num_hashes`

Occurrences: 5

Context: ...t, a good value is calculated on the fly.         num_hashes (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_reformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        self.num_hashes = num_hashes         self.num_hidden_layers = len(attn_layers)         self.num_buckets = tup...

[View in documentation](configuration_reformer.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ntensive             the hashing becomes.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_reformer.py_docs.md)

### `past_buckets_states`

Occurrences: 1

Context: ... = "reformer"     keys_to_ignore_at_inference = ["past_buckets_states"]     attribute_map = {}      def __init__(      ...

[View in documentation](configuration_reformer.py_docs.md)

### `sequence`

Occurrences: 9

Context: ... position dims has to             be equal to the sequence length.              For more information on how ...

[View in documentation](configuration_reformer.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... the feed forward layer processes n <             sequence_length embeddings at a time.              For more infor...

[View in documentation](configuration_reformer.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...s` passed when calling [`ReformerModel`].         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_reformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... head.      Examples:      ```python     >>> from transformers import ReformerConfig, ReformerModel      >>> # I...

[View in documentation](configuration_reformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         is_...

[View in documentation](configuration_reformer.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ether to tie input and output embeddings.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_reformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...      The token id for the padding token.         vocab_size (`int`, *optional*, defaults to 320):\           ...

[View in documentation](configuration_reformer.py_docs.md)

