# Keywords: configuration_nllb_moe.py

**File**: `src/transformers/models/nllb_moe/configuration_nllb_moe.py`
**Keywords extracted**: 63

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023, HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `NllbMoe`

Occurrences: 2

Context: ...lts to 50265):             Vocabulary size of the NllbMoe model. Defines the number of different tokens tha...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `NllbMoeConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class NllbMoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `NllbMoeModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`NllbMoeModel`]. It is used to instantiate an     NLLB-MoE mode...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `NllbMoeSparseMlp`

Occurrences: 1

Context: ...s to 128):             Number of experts for each NllbMoeSparseMlp layer.         expert_capacity (`int`, *optional*...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...oat32", "float16", "bfloat16"]:             raise ValueError(f"`router_dtype` must be one of 'float32', 'float...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ention_heads", "hidden_size": "d_model"}      def __init__(         self,         vocab_size=128112,        ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ten named feed-forward) layer in encoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "encoder_attention_head...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `batch_prioritized_routing`

Occurrences: 4

Context: ...capacity             (capacity dropping).         batch_prioritized_routing (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...oken_dropout=0.2,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         output_router_...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...vations inside the fully connected layer.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """NLLB-MoE model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...` passed when calling [`NllbMoeModel`] or         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...2):             Number of encoder layers.         decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 4

Context: ... that one out of 4 layers will be sparse.         decoder_sparse_step (`int`, *optional*, defaults to 4):             F...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...ation_dropout=0.0,         init_std=0.02,         decoder_start_token_id=2,         scale_embedding=True,         router_b...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of decoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         encoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         encoder_layerdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...ality of the layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `encoder_sparse_step`

Occurrences: 4

Context: ...tokens that can be stored in each expert.         encoder_sparse_step (`int`, *optional*, defaults to 4):             F...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         output_router_logits=False,         **...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `expert_capacity`

Occurrences: 4

Context: ... experts for each NllbMoeSparseMlp layer.         expert_capacity (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class NllbMoeConfig(PreTrainedConfig)...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...num_attention_heads": "encoder_attention_heads", "hidden_size": "d_model"}      def __init__(         self,    ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`NllbMoeModel`] or         ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...r_layerdrop=0.05,         use_cache=True,         is_encoder_decoder=True,         activation_function="relu",        ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "nllb-moe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_a...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class N...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        The dropout ratio for classifier.         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "nllb-moe"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `moe_eval_capacity_token_fraction`

Occurrences: 4

Context: ...t be further in             the sequence.         moe_eval_capacity_token_fraction (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `moe_token_dropout`

Occurrences: 4

Context: ...ssifier of the router should have a bias.         moe_token_dropout (`float`, *optional*, default to 0.2):           ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `normalize_router_prob_before_dropping`

Occurrences: 4

Context: ...ampled to a second expert for each token.         normalize_router_prob_before_dropping (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"num_attention_heads": "encoder_attention_heads", "hidden_size": "d_mo...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...ould be             in range: (0.0, 1.0].         num_experts (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...p         self.use_cache = use_cache         self.num_hidden_layers = encoder_layers         self.scale_embedding = s...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...pout2d on the expert             outputs.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ction=1.0,         moe_token_dropout=0.2,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "nllb-moe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "en...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...step=4,         router_z_loss_coef=0.001,         router_aux_loss_coef=0.001,         second_expert_policy="all",       ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `router_bias`

Occurrences: 4

Context: ...re not routed to any             experts.         router_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `router_dtype`

Occurrences: 7

Context: ... that one out of 4 layers will be sparse.         router_dtype (`str`, *optional*, default to `"float32"`):     ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 4

Context: ...ttps://huggingface.co/papers/2101.03961).         router_ignore_padding_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `router_z_loss_coef`

Occurrences: 3

Context: ...se_step=4,         decoder_sparse_step=4,         router_z_loss_coef=0.001,         router_aux_loss_coef=0.001,       ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...d=0.02,         decoder_start_token_id=2,         scale_embedding=True,         router_bias=False,         router_d...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `second_expert_policy`

Occurrences: 4

Context: ...1909.11556)             for more details.         second_expert_policy ( `str`, *optional*, default to `"all"`):        ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...odels).      Example:      ```python     >>> from transformers import NllbMoeModel, NllbMoeConfig      >>> # Ini...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         enc...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... to get the auxiliary loss when training.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_nllb_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_nllb_moe.py_docs.md)

