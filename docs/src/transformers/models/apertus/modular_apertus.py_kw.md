# Keywords: modular_apertus.py

**File**: `src/transformers/models/apertus/modular_apertus.py`
**Keywords extracted**: 129

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusAttention`

Occurrences: 1

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class ApertusAttention(LlamaAttention):     def __init__(self, config: A...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusConfig`

Occurrences: 6

Context: ...P   logger = logging.get_logger(__name__)   class ApertusConfig(LlamaConfig):     r"""     This is the configurat...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusDecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class ApertusDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusForCausalLM`

Occurrences: 4

Context: ... class ApertusModel(LlamaModel):     pass   class ApertusForCausalLM(LlamaForCausalLM):     def forward(self, **super_...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusForTokenClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class ApertusForTokenClassification(LlamaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusMLP`

Occurrences: 1

Context: ...eta)         rope_config_validation(self)   class ApertusMLP(NemotronMLP):     def __init__(self, config):    ...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`ApertusModel`]. It is used to instantiate a Apertus     model ...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusPreTrainedModel`

Occurrences: 2

Context: ...idden_states         return hidden_states   class ApertusPreTrainedModel(LlamaPreTrainedModel):     pass   class ApertusMo...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusRMSNorm`

Occurrences: 5

Context: ...diate_size, self.hidden_size, bias=False)   class ApertusRMSNorm(LlamaRMSNorm):     pass   class ApertusRotaryEmbe...

[View in documentation](modular_apertus.py_docs.md)

### `ApertusRotaryEmbedding`

Occurrences: 1

Context: ...ss ApertusRMSNorm(LlamaRMSNorm):     pass   class ApertusRotaryEmbedding(LlamaRotaryEmbedding):     pass   class ApertusAt...

[View in documentation](modular_apertus.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, ApertusForCausalLM          >>> model = ApertusF...

[View in documentation](modular_apertus.py_docs.md)

### `Cache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_apertus.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_apertus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team and the Swiss AI Initiative. All rights...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...maConfig from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ..., logging from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForTokenClassific...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     Ll...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...ForCausalLM,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ... LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_apertus.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_apertus.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_apertus.py_docs.md)

### `NemotronMLP`

Occurrences: 2

Context: ...rward, ) from ..nemotron.modeling_nemotron import NemotronMLP   logger = logging.get_logger(__name__)   class A...

[View in documentation](modular_apertus.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from ...cache...

[View in documentation](modular_apertus.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...tus-8B)      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_apertus.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...s import Cache from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_apertus.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..llama.configuration_llama import ...

[View in documentation](modular_apertus.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_apertus.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...ayers.*.mlp.down_proj": "rowwise",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_apertus.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..nemotron.m...

[View in documentation](modular_apertus.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_apertus.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_apertus.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_apertus.py_docs.md)

### `attention_layernorm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.attention_layernorm = ApertusRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_apertus.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_apertus.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_apertus.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_apertus.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...config     ```"""      model_type = "apertus"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_apertus.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_apertus.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_apertus.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 3):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](modular_apertus.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_apertus.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_apertus.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ional  import torch from torch import nn  from ...cache_utils import Cache from ...modeling_rope_utils import R...

[View in documentation](modular_apertus.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_apertus.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_apertus.py_docs.md)

### `colwise_rep`

Occurrences: 3

Context: ...tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_apertus.py_docs.md)

### `configuration_llama`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama im...

[View in documentation](modular_apertus.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }      def __init__(         sel...

[View in documentation](modular_apertus.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..nemotron.modeling_nemotron import Nemot...

[View in documentation](modular_apertus.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](modular_apertus.py_docs.md)

### `feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.feedforward_layernorm = ApertusRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_apertus.py_docs.md)

### `forward`

Occurrences: 4

Context: ...Norm(self.head_dim, config.rms_norm_eps)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_apertus.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = ApertusForCausalLM.from_pretrained("swiss-ai/Apertus-8B")         >>> tokenizer = Au...

[View in documentation](modular_apertus.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_apertus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ng_nemotron import NemotronMLP   logger = logging.get_logger(__name__)   class ApertusConfig(LlamaConfig):    ...

[View in documentation](modular_apertus.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ing_tp         del self.mlp_bias         del self.head_dim          # Validate the correctness of rotary pos...

[View in documentation](modular_apertus.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"x...

[View in documentation](modular_apertus.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_apertus.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ids` passed when calling [`ApertusModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_apertus.py_docs.md)

### `hidden_states`

Occurrences: 22

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_apertus.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...             "low_freq_factor": 1.0,             "high_freq_factor": 4.0,         },         attention_bias: Optiona...

[View in documentation](modular_apertus.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ith. Apertus supports up to 65536 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_apertus.py_docs.md)

### `input_ids`

Occurrences: 2

Context: .....,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_apertus.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ..._size, eps=config.rms_norm_eps)          del self.input_layernorm         del self.post_attention_layernorm      de...

[View in documentation](modular_apertus.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_apertus.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ApertusModel`]         hid...

[View in documentation](modular_apertus.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](modular_apertus.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_apertus.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...(self.head_dim, config.rms_norm_eps)         self.k_norm = ApertusRMSNorm(self.head_dim, config.rms_norm_e...

[View in documentation](modular_apertus.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.k_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_apertus.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_apertus.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_apertus.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...n):     def __init__(self, config: ApertusConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_apertus.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ...inal_max_position_embeddings": 8192,             "low_freq_factor": 1.0,             "high_freq_factor": 4.0,      ...

[View in documentation](modular_apertus.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_apertus.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 65536):          ...

[View in documentation](modular_apertus.py_docs.md)

### `mlp_bias`

Occurrences: 1

Context: ...         del self.pretraining_tp         del self.mlp_bias         del self.head_dim          # Validate the...

[View in documentation](modular_apertus.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "apertus"     base_model_tp_plan = {         "l...

[View in documentation](modular_apertus.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...nfiguration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_apertus.py_docs.md)

### `modeling_nemotron`

Occurrences: 1

Context: ...b,     eager_attention_forward, ) from ..nemotron.modeling_nemotron import NemotronMLP   logger = logging.get_logger(...

[View in documentation](modular_apertus.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...port nn  from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_apertus.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_apertus.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_apertus.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_apertus.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_apertus.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](modular_apertus.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...000000.0,             "factor": 8.0,             "original_max_position_embeddings": 8192,             "low_freq_factor": 1.0,      ...

[View in documentation](modular_apertus.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 3):             P...

[View in documentation](modular_apertus.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_apertus.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_apertus.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_apertus.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...        del self.input_layernorm         del self.post_attention_layernorm      def forward(         self,         hidden_st...

[View in documentation](modular_apertus.py_docs.md)

### `pretraining_tp`

Occurrences: 1

Context: ...             **kwargs,         )         del self.pretraining_tp         del self.mlp_bias         del self.head_d...

[View in documentation](modular_apertus.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_apertus.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_norm = ApertusRMSNorm(self.head_dim, config.rms_norm_e...

[View in documentation](modular_apertus.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_apertus.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_apertus.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_apertus.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_apertus.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_apertus.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_apertus.py_docs.md)

### `rope_theta`

Occurrences: 6

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_apertus.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...meters: Optional[RopeParameters] = {             "rope_type": "llama3",             "rope_theta": 12000000.0,...

[View in documentation](modular_apertus.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ... on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_apertus.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...tus"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate h...

[View in documentation](modular_apertus.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_apertus.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_apertus.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_apertus.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...usalLM(LlamaForCausalLM):     def forward(self, **super_kwargs):         r"""         labels (`torch.LongTensor`...

[View in documentation](modular_apertus.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_apertus.py_docs.md)

### `torch`

Occurrences: 17

Context: ...port Callable from typing import Optional  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_apertus.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ention probabilities.      ```python     >>> from transformers import ApertusModel, ApertusConfig      >>> # Ini...

[View in documentation](modular_apertus.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_apertus.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_apertus.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...o the added norm on q and k         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_apertus.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_apertus.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.v_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_apertus.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_apertus.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 131072):         ...

[View in documentation](modular_apertus.py_docs.md)

