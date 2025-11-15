# Keywords: modular_glm4v_moe.py

**File**: `src/transformers/models/glm4v_moe/modular_glm4v_moe.py`
**Keywords extracted**: 197

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...import torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `DeepseekV3NaiveMoe`

Occurrences: 2

Context: ...ts from ..deepseek_v3.modeling_deepseek_v3 import DeepseekV3NaiveMoe from ..glm4.modeling_glm4 import Glm4Attention fr...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import MoeModelOutputWit...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4Attention`

Occurrences: 2

Context: ...epseekV3NaiveMoe from ..glm4.modeling_glm4 import Glm4Attention from ..glm4_moe.configuration_glm4_moe import Glm...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4MoeConfig`

Occurrences: 2

Context: ...ion from ..glm4_moe.configuration_glm4_moe import Glm4MoeConfig from ..glm4_moe.modeling_glm4_moe import (     Gl...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vConfig`

Occurrences: 2

Context: ...orward, ) from ..glm4v.configuration_glm4v import Glm4vConfig, Glm4vVisionConfig from ..glm4v.modeling_glm4v im...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...r, layer_name="mlp.gate", index=0),     }   class Glm4vMoeCausalLMOutputWithPast(Qwen3VLMoeCausalLMOutputWithPast):     pass   @au...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeConfig`

Occurrences: 7

Context: ...  >>> from transformers import Glm4vMoeTextModel, Glm4vMoeConfig      >>> # Initializing a GLM-4.5V style configur...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeForConditionalGeneration`

Occurrences: 4

Context: ....      ```python     >>> from transformers import Glm4vMoeForConditionalGeneration, Glm4vMoeConfig      >>> # Initializing a GLM-4.5...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeModelOutputWithPast`

Occurrences: 1

Context: ...kwargs,     ):         super().__init__()   class Glm4vMoeModelOutputWithPast(Qwen3VLMoeModelOutputWithPast):     pass   def ap...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoePreTrainedModel`

Occurrences: 2

Context: ...      super().__init__(config, layer_idx)   class Glm4vMoePreTrainedModel(Glm4MoePreTrainedModel):     config: Glm4vMoeConf...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeRMSNorm`

Occurrences: 1

Context: ...VisionConfig(Glm4vVisionConfig):     pass   class Glm4vMoeRMSNorm(Glm4MoeRMSNorm):     pass   class Glm4vMoeTextCon...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextAttention`

Occurrences: 2

Context: ...        return inv_freq, attention_factor   class Glm4vMoeTextAttention(Glm4Attention):     def __init__(self, config: Gl...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextConfig`

Occurrences: 9

Context: ...Glm4vMoeRMSNorm(Glm4MoeRMSNorm):     pass   class Glm4vMoeTextConfig(Glm4MoeConfig):     r"""     This is the configur...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextDecoderLayer`

Occurrences: 3

Context: ...ass Glm4vMoeTextMLP(Glm4MoeMLP):     pass   class Glm4vMoeTextDecoderLayer(Glm4MoeDecoderLayer):     def __init__(self, conf...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextMLP`

Occurrences: 2

Context: ...tTopkRouter(config)         self.shared_experts = Glm4vMoeTextMLP(             config=config, intermediate_size=con...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextMoE`

Occurrences: 1

Context: ...extNaiveMoe(DeepseekV3NaiveMoe):     pass   class Glm4vMoeTextMoE(Glm4MoeMoE):     def __init__(self, config: Glm4v...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextModel`

Occurrences: 4

Context: ...s.     ```python     >>> from transformers import Glm4vMoeTextModel, Glm4vMoeConfig      >>> # Initializing a GLM-4.5...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextNaiveMoe`

Occurrences: 2

Context: ...Config):         super().__init__(config)   class Glm4vMoeTextNaiveMoe(DeepseekV3NaiveMoe):     pass   class Glm4vMoeTex...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextRotaryEmbedding`

Occurrences: 1

Context: ...ss], dim=-1)      return q_embed, k_embed   class Glm4vMoeTextRotaryEmbedding(Glm4vTextRotaryEmbedding):     def __init__(self,...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeTextTopkRouter`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Glm4vMoeTextTopkRouter(Glm4MoeTopkRouter, nn.Module):     def __init__(s...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Glm4vMoeVisionConfig`

Occurrences: 2

Context: ...)   logger = logging.get_logger(__name__)   class Glm4vMoeVisionConfig(Glm4vVisionConfig):     pass   class Glm4vMoeRMSN...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Optional`

Occurrences: 54

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import OutputRecorder, check_model_inputs from ..deepseek_v3.modeling_d...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask f...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `apply_multimodal_rotary_pos_emb`

Occurrences: 2

Context: ...st(Qwen3VLMoeModelOutputWithPast):     pass   def apply_multimodal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1): ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `True`, *optional*, defaults...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...size=self.config.text_config.vocab_size)          aux_loss = None         if kwargs.get("output_router_logit...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...     ```"""      model_type = "Glm4vMoe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference =...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ePreTrainedModel):     config: Glm4vMoeConfig     base_model_prefix = ""     input_modalities = ["text", "image", "vi...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...ensor parallel plan for base model `Glm4vMoe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...ition_ids needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `cache_position`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...nion  import torch import torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ids,         }         # Create the masks         causal_mask = create_causal_mask(**mask_kwargs)          hidd...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ..deepseek_v3.modeling_deepseek_v3 import De...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...layer_type=layer_type)      @staticmethod     def compute_default_rope_parameters(         config: Optional[Glm4vMoeTextConfig] = N...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils imp...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ort PreTrainedConfig from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ..._emb(hidden_states, position_ids)          for i, decoder_layer in enumerate(self.layers[: self.config.num_hidden...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...l,     Glm4MoeRMSNorm,     Glm4MoeTopkRouter,     eager_attention_forward, ) from ..glm4v.configuration_glm4v import Glm4vC...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `first_k_dense_replace`

Occurrences: 4

Context: ...erts is only within `topk_group` groups).         first_k_dense_replace (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `forward`

Occurrences: 4

Context: ...rope_parameters = config.rope_parameters      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...   load_balancing_loss_func, )   logger = logging.get_logger(__name__)   class Glm4vMoeVisionConfig(Glm4vVisio...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `get_rope_index`

Occurrences: 1

Context: ...tion ids         #    are prepared by the model (`get_rope_index`) as `[4, bs, seq-len]` tensor. Text-only positio...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...t is not specified, will default to `32`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ds` passed when calling [`Glm4vMoeModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `hidden_states`

Occurrences: 21

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section"})          # MoE arguments      ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `image_end_token_id`

Occurrences: 2

Context: ...token index to encode the start of image.         image_end_token_id (`int`, *optional*, defaults to 151340):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 3

Context: ...deos: Optional[torch.FloatTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `image_start_token_id`

Occurrences: 2

Context: ...o token index to encode the image prompt.         image_start_token_id (`int`, *optional*, defaults to 151339):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151363):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...{             "config": self.config,             "input_embeds": inputs_embeds,             "attention_mask": at...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: Glm4vMoeConfig     base_model_prefix = ""     input_modalities = ["text", "image", "video"]     _no_split_module...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Glm4vMoeModel`]         hi...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 10944):          ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...        # Compute the inverse frequencies         inv_freq = 1.0 / (             base ** (torch.arange(0, di...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...che and past_key_values is None and not torch.jit.is_tracing():             past_key_values = DynamicCache(con...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... = (q_rot * cos) + (rotate_half(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half(k_rot) * sin)     ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `key_states`

Occurrences: 8

Context: ....q_proj(hidden_states).view(hidden_shape)         key_states = self.k_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...Moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...   def __init__(self, config: Glm4vMoeTextConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...       "router_logits": OutputRecorder(nn.Linear, layer_name="mlp.gate", index=0),     }   class Glm4vMoeCausa...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...rs[: self.config.num_hidden_layers]):             layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...__(self, config: Glm4vMoeTextConfig, device=None, layer_type=None):         super().__init__(config, device=de...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...ers(embed->dense->dense->...->dense->moe->moe...->lm_head).                                                ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...tWithPast,     Qwen3VLMoeModelOutputWithPast,     load_balancing_loss_func, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `mask_kwargs`

Occurrences: 2

Context: ...ids             text_position_ids = None          mask_kwargs = {             "config": self.config,           ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 65536):          ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "Glm4vMoe_text"     base_config_key = "text_con...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_ro...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `mrope_section`

Occurrences: 8

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})          # MoE arguments         self.moe_inte...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `n_group`

Occurrences: 4

Context: ...        Scaling factor or routed experts.         n_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `n_routed_experts`

Occurrences: 4

Context: ...1):             Number of shared experts.         n_routed_experts (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `n_shared_experts`

Occurrences: 5

Context: ...             number of experts per token.         n_shared_experts (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...                     \--k dense layers--/         norm_topk_prob (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 96):             ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...      outputs.router_logits,                 self.num_experts,                 self.num_experts_per_tok,       ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...  Intermediate size of the routed expert.         num_experts_per_tok (`int`, *optional*, defaults to 8):             n...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 46):             ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...he factor of the partial rotary position.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...)          aux_loss = None         if kwargs.get("output_router_logits", False):             aux_loss = load_balancing_l...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `partial_rotary_factor`

Occurrences: 7

Context: ...tention layer in the Transformer encoder.         partial_rotary_factor (`float`, *optional*, defaults to 0.5): The facto...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `past_key_values`

Occurrences: 21

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Tensor] = None,         pixel_val...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `pixel_values_videos`

Occurrences: 3

Context: ...el_values: Optional[torch.Tensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         imag...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `position_ids`

Occurrences: 28

Context: ...cifies the dimension along which to unsqueeze cos[position_ids] and             sin[position_ids] so that they c...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `prepare_input_for_generation`

Occurrences: 1

Context: ...cause incorrect mask construction, do not change `prepare_input_for_generation`         if position_ids.ndim == 3 and position_i...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half(q_rot) * sin)     ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rope_deltas`

Occurrences: 2

Context: ...       attentions=outputs.attentions,             rope_deltas=outputs.rope_deltas,         )   __all__ = [     ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rope_parameters`

Occurrences: 9

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rope_theta`

Occurrences: 6

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...decoder layers         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for i, deco...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...Glm4vTextModel,     Glm4vTextRotaryEmbedding,     rotate_half, ) from ..qwen3_vl_moe.modeling_qwen3_vl_moe impo...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...8):             Number of routed experts.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 5

Context: ...ther to normalize the topk probabilities.         router_aux_loss_coef (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `router_logits`

Occurrences: 2

Context: ...    "attentions": Glm4vMoeTextAttention,         "router_logits": OutputRecorder(nn.Linear, layer_name="mlp.gate"...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `shared_experts`

Occurrences: 1

Context: ...ate = Glm4vMoeTextTopkRouter(config)         self.shared_experts = Glm4vMoeTextMLP(             config=config, int...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...del_type = "Glm4vMoe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `text_position_ids`

Occurrences: 3

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `topk_group`

Occurrences: 5

Context: ...     Number of groups for routed experts.         topk_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `torch`

Occurrences: 45

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ...cache_utils import...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ...cache_utils import Cache, DynamicC...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...s factor for the loss.     ```python     >>> from transformers import Glm4vMoeTextModel, Glm4vMoeConfig      >>>...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...dal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1):     """Applies Rotary Position Embedding with...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `value_states`

Occurrences: 6

Context: ....k_proj(hidden_states).view(hidden_shape)         value_states = self.v_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `video_end_token_id`

Occurrences: 2

Context: ...token index to encode the start of video.         video_end_token_id (`int`, *optional*, defaults to 151342):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 3

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `video_start_token_id`

Occurrences: 2

Context: ...d token index to encode the end of image.         video_start_token_id (`int`, *optional*, defaults to 151341):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151364):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...bject or dictionary of the text backbone.         vision_config (`Union[PreTrainedConfig, dict]`,  *optional*, de...

[View in documentation](modular_glm4v_moe.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151424):         ...

[View in documentation](modular_glm4v_moe.py_docs.md)

