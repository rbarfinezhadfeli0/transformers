# Keywords: modular_minimax.py

**File**: `src/transformers/models/minimax/modular_minimax.py`
**Keywords extracted**: 212

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_minimax.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, MiniMaxForCausalLM          >>> model = MiniMaxF...

[View in documentation](modular_minimax.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_minimax.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_minimax.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_minimax.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_minimax.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...model_inputs from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..mixtral.modeling_mixtral import (     Mixt...

[View in documentation](modular_minimax.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import MoeModelOutputWit...

[View in documentation](modular_minimax.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 MiniMaxAI and HuggingFace Inc. teams. All rights reserved. # # # Licensed u...

[View in documentation](modular_minimax.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMax`

Occurrences: 12

Context: ...s and # limitations under the License. """PyTorch MiniMax model."""  from typing import Optional  import to...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxAttention`

Occurrences: 3

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class MiniMaxAttention(MixtralAttention):     pass   class MiniMaxTopKRo...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxCache`

Occurrences: 5

Context: ... MiniMaxRMSNorm(MixtralRMSNorm):     pass   class MiniMaxCache(DynamicCache):     def __init__(self):         su...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxConfig`

Occurrences: 6

Context: ...)   logger = logging.get_logger(__name__)   class MiniMaxConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxDecoderLayer`

Occurrences: 2

Context: ...MoeBlock(MixtralSparseMoeBlock):     pass   class MiniMaxDecoderLayer(MixtralDecoderLayer, GradientCheckpointingLayer):...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxForCausalLM`

Occurrences: 4

Context: ...ast_key_values=past_key_values,         )   class MiniMaxForCausalLM(MixtralForCausalLM):     def forward(self, **supe...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxForQuestionAnswering`

Occurrences: 2

Context: ...(MixtralForTokenClassification):     pass   class MiniMaxForQuestionAnswering(MixtralForQuestionAnswering):     pass   __all__ ...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxForSequenceClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class MiniMaxForSequenceClassification(MixtralForSequenceClassification):     pass   cla...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxForTokenClassification`

Occurrences: 2

Context: ...xtralForSequenceClassification):     pass   class MiniMaxForTokenClassification(MixtralForTokenClassification):     pass   class ...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxLightningAttention`

Occurrences: 3

Context: ...iMaxCache doesnot support `crop` method")   class MiniMaxLightningAttention(nn.Module):     def __init__(self, config: MiniMa...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`MiniMaxModel`]. It is used to instantiate an     MiniMax model...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxPreTrainedModel`

Occurrences: 2

Context: ...beta_factor          return hidden_states   class MiniMaxPreTrainedModel(MixtralPreTrainedModel):     _can_compile_fullgra...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxRMSNorm`

Occurrences: 2

Context: ...beddings,             **kwargs,         )   class MiniMaxRMSNorm(MixtralRMSNorm):     pass   class MiniMaxCache(Dy...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxRotaryEmbedding`

Occurrences: 1

Context: ...   return attn_output, attn_weights_inter   class MiniMaxRotaryEmbedding(Gemma2RotaryEmbedding):     pass   class MiniMaxA...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxSparseMoeBlock`

Occurrences: 2

Context: ...axTopKRouter(MixtralTopKRouter):     pass   class MiniMaxSparseMoeBlock(MixtralSparseMoeBlock):     pass   class MiniMaxD...

[View in documentation](modular_minimax.py_docs.md)

### `MiniMaxTopKRouter`

Occurrences: 2

Context: ...iMaxAttention(MixtralAttention):     pass   class MiniMaxTopKRouter(MixtralTopKRouter):     pass   class MiniMaxSpars...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralAttention`

Occurrences: 2

Context: ...ding from ..mixtral.modeling_mixtral import (     MixtralAttention,     MixtralDecoderLayer,     MixtralForCausalLM,...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralDecoderLayer`

Occurrences: 2

Context: ...deling_mixtral import (     MixtralAttention,     MixtralDecoderLayer,     MixtralForCausalLM,     MixtralForQuestionAn...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralForQuestionAnswering`

Occurrences: 2

Context: ... MixtralDecoderLayer,     MixtralForCausalLM,     MixtralForQuestionAnswering,     MixtralForSequenceClassification,     Mixtra...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralForSequenceClassification`

Occurrences: 2

Context: ...ForCausalLM,     MixtralForQuestionAnswering,     MixtralForSequenceClassification,     MixtralForTokenClassification,     MixtralMo...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralForTokenClassification`

Occurrences: 2

Context: ...wering,     MixtralForSequenceClassification,     MixtralForTokenClassification,     MixtralModel,     MixtralPreTrainedModel,   ...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...ification,     MixtralForTokenClassification,     MixtralModel,     MixtralPreTrainedModel,     MixtralRMSNorm, ...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...tralForTokenClassification,     MixtralModel,     MixtralPreTrainedModel,     MixtralRMSNorm,     MixtralSparseMoeBlock,  ...

[View in documentation](modular_minimax.py_docs.md)

### `MixtralSparseMoeBlock`

Occurrences: 2

Context: ...  MixtralPreTrainedModel,     MixtralRMSNorm,     MixtralSparseMoeBlock,     MixtralTopKRouter, )   logger = logging.get_...

[View in documentation](modular_minimax.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_minimax.py_docs.md)

### `Optional`

Occurrences: 52

Context: ... """PyTorch MiniMax model."""  from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_minimax.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...rmersKwargs, logging from ...utils.generic import OutputRecorder, check_model_inputs from ..gemma2.modeling_gemma2...

[View in documentation](modular_minimax.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_minimax.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MiniMax model."""  from typing import Optional  i...

[View in documentation](modular_minimax.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_minimax.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...   def crop(self, max_length: int):         raise RuntimeError("MiniMaxCache doesnot support `crop` method")   c...

[View in documentation](modular_minimax.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_minimax.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...rdize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_minimax.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_minimax.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...num_experts": "num_local_experts",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_minimax.py_docs.md)

### `__len__`

Occurrences: 2

Context: ...ear_cache[layer_idx]         return None      def __len__(self):         return max(super().__len__(), len(...

[View in documentation](modular_minimax.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...self.block_size = config.block_size          self.act_fn = ACT2FN[config.hidden_act]         self.norm = M...

[View in documentation](modular_minimax.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...If not specified, will default to `4096`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_minimax.py_docs.md)

### `attention_mask`

Occurrences: 16

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_minimax.py_docs.md)

### `attn_alpha_factor`

Occurrences: 3

Context: ...ningAttention(config, layer_idx)             self.attn_alpha_factor = config.linear_attn_alpha_factor             sel...

[View in documentation](modular_minimax.py_docs.md)

### `attn_beta_factor`

Occurrences: 3

Context: ... config.linear_attn_alpha_factor             self.attn_beta_factor = config.linear_attn_beta_factor         else:   ...

[View in documentation](modular_minimax.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ..._mask.unsqueeze(1).unsqueeze(-1), 0)              attn_output = []             for i in range(num_blocks):     ...

[View in documentation](modular_minimax.py_docs.md)

### `attn_output_inter`

Occurrences: 2

Context: ... inter: Q @ ( K.T @ V ) -> Q * KV                 attn_output_inter = torch.matmul(current_query_states * current_que...

[View in documentation](modular_minimax.py_docs.md)

### `attn_output_intra`

Occurrences: 2

Context: ...ent_key_states.transpose(-1, -2))                 attn_output_intra = torch.matmul(attn_weights_intra * current_diago...

[View in documentation](modular_minimax.py_docs.md)

### `attn_weights_inter`

Occurrences: 13

Context: ...# calculated (K.T @ V) and saved as cache         attn_weights_inter = None         if past_key_values is not None:   ...

[View in documentation](modular_minimax.py_docs.md)

### `attn_weights_intra`

Occurrences: 2

Context: ... intra: ( Q @ K.T ) @ V -> QK * V                 attn_weights_intra = torch.matmul(current_query_states, current_key_...

[View in documentation](modular_minimax.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     attribute_map = {         "num_experts": "num_local_experts",  ...

[View in documentation](modular_minimax.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ..."layers.*.mlp.experts.*.w3": "colwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_minimax.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_minimax.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_minimax.py_docs.md)

### `batch_repeat_interleave`

Occurrences: 2

Context: ...per().__len__(), len(self.linear_cache))      def batch_repeat_interleave(self, repeats: int):         for layer_idx in ran...

[View in documentation](modular_minimax.py_docs.md)

### `batch_select_indices`

Occurrences: 2

Context: ...er_idx].batch_repeat_interleave(repeats)      def batch_select_indices(self, indices: torch.Tensor):         for layer_i...

[View in documentation](modular_minimax.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         batch_size, seq_len, hidden_size = hidden_states.shape      ...

[View in documentation](modular_minimax.py_docs.md)

### `block_decay`

Occurrences: 2

Context: ..._block_size, :current_block_size]                 block_decay = torch.exp(-self.slope_rate * current_block_size...

[View in documentation](modular_minimax.py_docs.md)

### `block_size`

Occurrences: 12

Context: ...        Attention pattern for each layer.         block_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_minimax.py_docs.md)

### `block_size_range`

Occurrences: 5

Context: ...     def decay_factors(self, slope_rate):         block_size_range = torch.arange(self.block_size) + 1          quer...

[View in documentation](modular_minimax.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_minimax.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_minimax.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_minimax.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ne else create_sliding_window_causal_mask         causal_mask = mask_function(             config=self.config, ...

[View in documentation](modular_minimax.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_minimax.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_minimax.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...o_proj": "rowwise",         "layers.*.mlp.gate": "colwise_rep",  # we need to replicate here to correctly route...

[View in documentation](modular_minimax.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_minimax.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_minimax.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_minimax.py_docs.md)

### `crop`

Occurrences: 2

Context: ...layer_idx].batch_select_indices(indices)      def crop(self, max_length: int):         raise RuntimeErro...

[View in documentation](modular_minimax.py_docs.md)

### `current_attn_output`

Occurrences: 4

Context: ...         # final attention output                 current_attn_output = attn_output_inter + attn_output_intra          ...

[View in documentation](modular_minimax.py_docs.md)

### `current_attn_weights_inter`

Occurrences: 2

Context: ... = value_states[:, :, i : i + 1]                  current_attn_weights_inter = torch.matmul(current_key_states.transpose(-1, -...

[View in documentation](modular_minimax.py_docs.md)

### `current_block_size`

Occurrences: 6

Context: ...t_idx + self.block_size, seq_len)                 current_block_size = end_idx - start_idx                  current_qu...

[View in documentation](modular_minimax.py_docs.md)

### `current_diagonal_decay`

Occurrences: 2

Context: ...ey_decay[:, -current_block_size:]                 current_diagonal_decay = self.diagonal_decay[:, :, :current_block_size, ...

[View in documentation](modular_minimax.py_docs.md)

### `current_key_decay`

Occurrences: 2

Context: ...ery_decay[:, :current_block_size]                 current_key_decay = self.key_decay[:, -current_block_size:]        ...

[View in documentation](modular_minimax.py_docs.md)

### `current_key_states`

Occurrences: 5

Context: ...y_states[:, :, start_idx:end_idx]                 current_key_states = key_states[:, :, start_idx:end_idx]            ...

[View in documentation](modular_minimax.py_docs.md)

### `current_query_decay`

Occurrences: 2

Context: ..._states[:, :, start_idx:end_idx]                  current_query_decay = self.query_decay[:, :current_block_size]       ...

[View in documentation](modular_minimax.py_docs.md)

### `current_query_states`

Occurrences: 5

Context: ...block_size = end_idx - start_idx                  current_query_states = query_states[:, :, start_idx:end_idx]          ...

[View in documentation](modular_minimax.py_docs.md)

### `current_value_states`

Occurrences: 5

Context: ...y_states[:, :, start_idx:end_idx]                 current_value_states = value_states[:, :, start_idx:end_idx]          ...

[View in documentation](modular_minimax.py_docs.md)

### `decay_factors`

Occurrences: 2

Context: ...    query_decay, key_decay, diagonal_decay = self.decay_factors(slope_rate)          self.register_buffer("slope_...

[View in documentation](modular_minimax.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             if decoder_layer.laye...

[View in documentation](modular_minimax.py_docs.md)

### `diagonal_decay`

Occurrences: 15

Context: ....get_slope_rate()         query_decay, key_decay, diagonal_decay = self.decay_factors(slope_rate)          self.re...

[View in documentation](modular_minimax.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...lwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_minimax.py_docs.md)

### `end_idx`

Occurrences: 5

Context: ...  start_idx = i * self.block_size                 end_idx = min(start_idx + self.block_size, seq_len)      ...

[View in documentation](modular_minimax.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_minimax.py_docs.md)

### `forward`

Occurrences: 5

Context: ...n query_decay, key_decay, diagonal_decay      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_minimax.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = MiniMaxForCausalLM.from_pretrained("MiniMaxAI/MiniMax-Text-01-hf")         >>> token...

[View in documentation](modular_minimax.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...            self.layer_types = [                 "full_attention" if bool((i + 1) % 2) else "linear_attention" for...

[View in documentation](modular_minimax.py_docs.md)

### `full_attn_alpha_factor`

Occurrences: 5

Context: ...sed for intra- and inter-block attention.         full_attn_alpha_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](modular_minimax.py_docs.md)

### `full_attn_beta_factor`

Occurrences: 5

Context: ...sidual connection after normal attention.         full_attn_beta_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](modular_minimax.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_minimax.py_docs.md)

### `get_linear_cache`

Occurrences: 2

Context: ...f.linear_cache[layer_idx] = linear_cache      def get_linear_cache(self, layer_idx: int):         if layer_idx < len...

[View in documentation](modular_minimax.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...lock,     MixtralTopKRouter, )   logger = logging.get_logger(__name__)   class MiniMaxConfig(PreTrainedConfig)...

[View in documentation](modular_minimax.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_minimax.py_docs.md)

### `get_slope_rate`

Occurrences: 2

Context: ....head_dim, bias=False)          slope_rate = self.get_slope_rate()         query_decay, key_decay, diagonal_decay ...

[View in documentation](modular_minimax.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ...it is not specified, will default to `8`.         head_dim (`int`, *optional*, defaults to `hidden_size // n...

[View in documentation](modular_minimax.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_minimax.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ids` passed when calling [`MiniMaxModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_minimax.py_docs.md)

### `hidden_states`

Occurrences: 33

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_minimax.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... allows sequence of up to 4096*32 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_minimax.py_docs.md)

### `input_attention_mask`

Occurrences: 3

Context: ...r.layer_type == "full_attention":                 input_attention_mask = causal_mask             else:                 #...

[View in documentation](modular_minimax.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_minimax.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_minimax.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...orch.FloatTensor]]]:         hidden_states = self.input_layernorm(hidden_states)         residual = hidden_states  ...

[View in documentation](modular_minimax.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_minimax.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MiniMaxModel`]         hid...

[View in documentation](modular_minimax.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](modular_minimax.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](modular_minimax.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_minimax.py_docs.md)

### `key_decay`

Occurrences: 6

Context: ...rate = self.get_slope_rate()         query_decay, key_decay, diagonal_decay = self.decay_factors(slope_rate) ...

[View in documentation](modular_minimax.py_docs.md)

### `key_states`

Occurrences: 5

Context: ..._heads, 3 * self.head_dim)          query_states, key_states, value_states = torch.split(qkv_states, self.head...

[View in documentation](modular_minimax.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_minimax.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "minimax"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](modular_minimax.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_minimax.py_docs.md)

### `layer_idx`

Occurrences: 29

Context: ...orch.Tensor] = []      def set_linear_cache(self, layer_idx, linear_cache):         # There may be skipped la...

[View in documentation](modular_minimax.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...router_logits": OutputRecorder(MiniMaxTopKRouter, layer_name="mlp.gate", index=0),         "hidden_states": Mi...

[View in documentation](modular_minimax.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...          self.layer_idx = layer_idx         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_minimax.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_minimax.py_docs.md)

### `layer_types`

Occurrences: 9

Context: ...   with longer `max_position_embeddings`.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_minimax.py_docs.md)

### `linear_attention`

Occurrences: 2

Context: ...      "full_attention" if bool((i + 1) % 2) else "linear_attention" for i in range(self.num_hidden_layers)          ...

[View in documentation](modular_minimax.py_docs.md)

### `linear_attn_alpha_factor`

Occurrences: 5

Context: ...sidual connection after normal attention.         linear_attn_alpha_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](modular_minimax.py_docs.md)

### `linear_attn_beta_factor`

Occurrences: 5

Context: ...ual connection after lightning attention.         linear_attn_beta_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](modular_minimax.py_docs.md)

### `linear_cache`

Occurrences: 14

Context: ...__(self):         super().__init__()         self.linear_cache: list[torch.Tensor] = []      def set_linear_cach...

[View in documentation](modular_minimax.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modular_minimax.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ensor                 value_states = value_states.masked_fill(~attention_mask.unsqueeze(1).unsqueeze(-1), 0)   ...

[View in documentation](modular_minimax.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_minimax.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...batch_select_indices(indices)      def crop(self, max_length: int):         raise RuntimeError("MiniMaxCache d...

[View in documentation](modular_minimax.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to `4096*32`):      ...

[View in documentation](modular_minimax.py_docs.md)

### `mlp_alpha_factor`

Occurrences: 7

Context: ...ual connection after lightning attention.         mlp_alpha_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](modular_minimax.py_docs.md)

### `mlp_beta_factor`

Occurrences: 7

Context: ...l value in residual connection after MLP.         mlp_beta_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](modular_minimax.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "minimax"     keys_to_ignore_at_inference = ["p...

[View in documentation](modular_minimax.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_minimax.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_minimax.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...emma2 import Gemma2RotaryEmbedding from ..mixtral.modeling_mixtral import (     MixtralAttention,     MixtralDecoder...

[View in documentation](modular_minimax.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_ro...

[View in documentation](modular_minimax.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_minimax.py_docs.md)

### `next_attn_weights_inter`

Occurrences: 2

Context: ...hts_inter for next block or cache                 next_attn_weights_inter = torch.matmul(                     (current_key_...

[View in documentation](modular_minimax.py_docs.md)

### `num_attention_heads`

Occurrences: 19

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_minimax.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...eq_len, hidden_size = hidden_states.shape         num_blocks = (seq_len + self.block_size - 1) // self.block_s...

[View in documentation](modular_minimax.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...n_states"]),     }     attribute_map = {         "num_experts": "num_local_experts",     }      def __init__(  ...

[View in documentation](modular_minimax.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_experts_per_tok (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_minimax.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_minimax.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_minimax.py_docs.md)

### `num_local_experts`

Occurrences: 5

Context: ...the `top-k` routing             parameter         num_local_experts (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_minimax.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate": "colwis...

[View in documentation](modular_minimax.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ads * self.head_dim * 3, bias=False)         self.out_proj = nn.Linear(self.num_attention_heads * self.head_...

[View in documentation](modular_minimax.py_docs.md)

### `output_gate`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.output_gate = nn.Linear(config.hidden_size, self.num_attentio...

[View in documentation](modular_minimax.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...  Number of experts per Sparse MLP layer.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_minimax.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             The id of the pa...

[View in documentation](modular_minimax.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...e = "minimax"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](modular_minimax.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_minimax.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_minimax.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_minimax.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...elf.attn_beta_factor         hidden_states = self.post_attention_layernorm(hidden_states)         residual = hidden_states  ...

[View in documentation](modular_minimax.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_minimax.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_minimax.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...head_dim * self.num_attention_heads)         self.qkv_proj = nn.Linear(config.hidden_size, self.num_attentio...

[View in documentation](modular_minimax.py_docs.md)

### `qkv_states`

Occurrences: 4

Context: ... self.block_size - 1) // self.block_size          qkv_states = self.act_fn(self.qkv_proj(hidden_states))      ...

[View in documentation](modular_minimax.py_docs.md)

### `query_decay`

Occurrences: 6

Context: ...       slope_rate = self.get_slope_rate()         query_decay, key_decay, diagonal_decay = self.decay_factors(s...

[View in documentation](modular_minimax.py_docs.md)

### `query_states`

Occurrences: 5

Context: ....num_attention_heads, 3 * self.head_dim)          query_states, key_states, value_states = torch.split(qkv_state...

[View in documentation](modular_minimax.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...ay = self.decay_factors(slope_rate)          self.register_buffer("slope_rate", slope_rate)         self.register_b...

[View in documentation](modular_minimax.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...r_cache[layer_idx] = self.linear_cache[layer_idx].repeat_interleave(repeats, dim=0)             else:                ...

[View in documentation](modular_minimax.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_minimax.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_minimax.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...processing_utils...

[View in documentation](modular_minimax.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...    Amount of noise to add to the router.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_minimax.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ta_factor = mlp_beta_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_minimax.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_minimax.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_minimax.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...liary loss. See [here]() for more details         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](modular_minimax.py_docs.md)

### `router_jitter_noise`

Occurrences: 4

Context: ...  The aux loss factor for the total loss.         router_jitter_noise (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_minimax.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...raph = False     _can_record_outputs = {         "router_logits": OutputRecorder(MiniMaxTopKRouter, layer_name="m...

[View in documentation](modular_minimax.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_minimax.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...tional[tuple[torch.Tensor]]]:         batch_size, seq_len, hidden_size = hidden_states.shape         num_bl...

[View in documentation](modular_minimax.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_minimax.py_docs.md)

### `set_linear_cache`

Occurrences: 2

Context: ...lf.linear_cache: list[torch.Tensor] = []      def set_linear_cache(self, layer_idx, linear_cache):         # There m...

[View in documentation](modular_minimax.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_minimax.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](modular_minimax.py_docs.md)

### `slope_rate`

Occurrences: 10

Context: ...ntion_heads * self.head_dim, bias=False)          slope_rate = self.get_slope_rate()         query_decay, key_...

[View in documentation](modular_minimax.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_minimax.py_docs.md)

### `start_idx`

Occurrences: 6

Context: ...      for i in range(num_blocks):                 start_idx = i * self.block_size                 end_idx = m...

[View in documentation](modular_minimax.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...alLM(MixtralForCausalLM):     def forward(self, **super_kwargs):         r"""         labels (`torch.LongTensor`...

[View in documentation](modular_minimax.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_minimax.py_docs.md)

### `torch`

Occurrences: 47

Context: ...ax model."""  from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_minimax.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ...activations im...

[View in documentation](modular_minimax.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...connection after MLP.      ```python     >>> from transformers import MiniMaxModel, MiniMaxConfig      >>> # Ini...

[View in documentation](modular_minimax.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_minimax.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch MiniMax model."""  from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_minimax.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_minimax.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_minimax.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...self.head_dim)          query_states, key_states, value_states = torch.split(qkv_states, self.head_dim, dim=3)  ...

[View in documentation](modular_minimax.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_minimax.py_docs.md)

