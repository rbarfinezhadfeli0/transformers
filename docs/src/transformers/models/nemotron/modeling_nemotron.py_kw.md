# Keywords: modeling_nemotron.py

**File**: `src/transformers/models/nemotron/modeling_nemotron.py`
**Keywords extracted**: 246

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, S...

[View in documentation](modeling_nemotron.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import _fl...

[View in documentation](modeling_nemotron.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, NemotronForCausalLM          >>> model = Nemotro...

[View in documentation](modeling_nemotron.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...ingLayer, ) from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast, ) from ...modeling_r...

[View in documentation](modeling_nemotron.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_nemotron.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation imp...

[View in documentation](modeling_nemotron.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_nemotron.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import Generation...

[View in documentation](modeling_nemotron.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...]] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_nemotron.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...namicCache, StaticCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_nemotron.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 2

Context: ...op_left_mask from ...modeling_layers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     Generi...

[View in documentation](modeling_nemotron.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_nemotron.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...wering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_nemotron.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import (     BaseMode...

[View in documentation](modeling_nemotron.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # Copyright (c) 2...

[View in documentation](modeling_nemotron.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ype, target_dtype)   class NemotronLayerNorm1P(nn.LayerNorm):     def __init__(         self,         normali...

[View in documentation](modeling_nemotron.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (NemotronRMSNorm handles it co...

[View in documentation](modeling_nemotron.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaDecoderLayer with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `LlamaSdpaAttention`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaSdpaAttention with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `LongTensor`

Occurrences: 18

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_nemotron.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [NemotronDecoderLayer(config, layer_...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronAttention`

Occurrences: 6

Context: ..._key_value_heads * n_rep, slen, head_dim)   class NemotronAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronConfig`

Occurrences: 8

Context: ...able, logging from .configuration_nemotron import NemotronConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronDecoderLayer`

Occurrences: 4

Context: ... no longer copied after attention refactors class NemotronDecoderLayer(GradientCheckpointingLayer):     # Ignore copy   ...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronFlashAttention2`

Occurrences: 2

Context: ...otron,llama->nemotron # TODO cyril: modular class NemotronFlashAttention2(NemotronAttention):     """     Nemotron flash at...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronForCausalLM`

Occurrences: 4

Context: ...A->NEMOTRON,Llama->Nemotron,llama->nemotron class NemotronForCausalLM(NemotronPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronForQuestionAnswering`

Occurrences: 2

Context: ...sification, NemotronPreTrainedModel): ...   class NemotronForQuestionAnswering(GenericForQuestionAnswering, NemotronPreTrainedMo...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class NemotronForSequenceClassification(GenericForSequenceClassification, NemotronPreTrai...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronForTokenClassification`

Occurrences: 2

Context: ...l):     base_model_prefix = "transformer"   class NemotronForTokenClassification(GenericForTokenClassification, NemotronPreTrained...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronLayerNorm1P`

Occurrences: 5

Context: ...de._cast(args, device_type, target_dtype)   class NemotronLayerNorm1P(nn.LayerNorm):     def __init__(         self,   ...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronMLP`

Occurrences: 2

Context: ...-1), torch.cat((k_embed, k_pass), dim=-1)   class NemotronMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronModel`

Occurrences: 3

Context: ... init.zeros_(module.bias)   @auto_docstring class NemotronModel(NemotronPreTrainedModel):     """     Transformer...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronPreTrainedModel`

Occurrences: 7

Context: ...)          return outputs   @auto_docstring class NemotronPreTrainedModel(PreTrainedModel):     config: NemotronConfig     ...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronRotaryEmbedding`

Occurrences: 3

Context: ...A->NEMOTRON,Llama->Nemotron,llama->nemotron class NemotronRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_nemotron.py_docs.md)

### `NemotronSdpaAttention`

Occurrences: 2

Context: ...otron,llama->nemotron # TODO cyril: modular class NemotronSdpaAttention(NemotronAttention):     """     Nemotron attentio...

[View in documentation](modeling_nemotron.py_docs.md)

### `Optional`

Occurrences: 50

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_nemotron.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_nemotron.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...amic_rope_update, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_nemotron.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """PyTorch Nemotron model."""  import math from collections....

[View in documentation](modeling_nemotron.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_nemotron.py_docs.md)

### `Size`

Occurrences: 2

Context: ...import torch.nn.functional as F from torch import Size, Tensor, nn  from ... import initialization as in...

[View in documentation](modeling_nemotron.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...N from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_nemotron.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...(past_key_values, StaticCache):             raise ValueError(                 "`static` cache implementation i...

[View in documentation](modeling_nemotron.py_docs.md)

### `__init__`

Occurrences: 16

Context: ... class NemotronLayerNorm1P(nn.LayerNorm):     def __init__(         self,         normalized_shape: Union[in...

[View in documentation](modeling_nemotron.py_docs.md)

### `_cast_if_autocast_enabled`

Occurrences: 2

Context: ...ask   logger = logging.get_logger(__name__)   def _cast_if_autocast_enabled(device_type, *args):     if not torch.is_autocast...

[View in documentation](modeling_nemotron.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...ter from ...modeling_flash_attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ...modeli...

[View in documentation](modeling_nemotron.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...le_fullgraph = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_nemotron.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_nemotron.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_nemotron.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_nemotron.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_nemotron.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_nemotron.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 4

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_nemotron.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...size, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modeling_nemotron.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_nemotron.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_nemotron.py_docs.md)

### `attention_mask`

Occurrences: 41

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_nemotron.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_nemotron.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...tic` cache implementation is not compatible with `attn_implementation==flash_attention_2` "                 "make sure ...

[View in documentation](modeling_nemotron.py_docs.md)

### `attn_mask`

Occurrences: 3

Context: ....2) bugged with non-contiguous inputs with custom attn_mask,         # Reference: https://github.com/pytorch/...

[View in documentation](modeling_nemotron.py_docs.md)

### `attn_output`

Occurrences: 22

Context: ...ttention_dropout, training=self.training)         attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_nemotron.py_docs.md)

### `attn_weights`

Occurrences: 12

Context: ...value_states, self.num_key_value_groups)          attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_nemotron.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, can_return_tuple, is_torch_flex_attn_available, ...

[View in documentation](modeling_nemotron.py_docs.md)

### `autocast_mode`

Occurrences: 1

Context: ...st_gpu_dtype()         )         return torch.amp.autocast_mode._cast(args, device_type, target_dtype)   class Ne...

[View in documentation](modeling_nemotron.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...(PreTrainedModel):     config: NemotronConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_nemotron.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_nemotron.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_nemotron.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_nemotron.py_docs.md)

### `cache_position`

Occurrences: 34

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,     ) -> tupl...

[View in documentation](modeling_nemotron.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...g...

[View in documentation](modeling_nemotron.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...TrainedModel from ...utils import auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_nemotron.py_docs.md)

### `causal_mask`

Occurrences: 29

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_nemotron.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_nemotron.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: .... """PyTorch Nemotron model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_nemotron.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_nemotron.py_docs.md)

### `configuration_nemotron`

Occurrences: 1

Context: ...uple, is_torch_flex_attn_available, logging from .configuration_nemotron import NemotronConfig   if is_torch_flex_attn_ava...

[View in documentation](modeling_nemotron.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_nemotron.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_nemotron.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_nemotron.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_nemotron.py_docs.md)

### `device_type`

Occurrences: 11

Context: ..._logger(__name__)   def _cast_if_autocast_enabled(device_type, *args):     if not torch.is_autocast_enabled(): ...

[View in documentation](modeling_nemotron.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_nemotron.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...s,             attn_mask=causal_mask,             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modeling_nemotron.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...ue_states = value_states.transpose(1, 2)          dropout_rate = self.attention_dropout if self.training else 0....

[View in documentation](modeling_nemotron.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_nemotron.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...t[int], Size],         eps: float = 1e-5,         elementwise_affine: bool = True,         bias: bool = True,         ...

[View in documentation](modeling_nemotron.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_nemotron.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_nemotron.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_nemotron.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_nemotron.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ..._attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ...modeling_layers import (     GenericForQu...

[View in documentation](modeling_nemotron.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_nemotron.py_docs.md)

### `forward`

Occurrences: 14

Context: ...elementwise_affine, bias, device, dtype)      def forward(self, input: Tensor) -> Tensor:         device_ty...

[View in documentation](modeling_nemotron.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CausalLM          >>> model = NemotronForCausalLM.from_pretrained("nvidia/nemotron-3-8b-base-4k-hf")         >>> to...

[View in documentation](modeling_nemotron.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_nemotron.py_docs.md)

### `get_autocast_dtype`

Occurrences: 6

Context: ...     return args     else:         # NOTE: `torch.get_autocast_dtype` is there starting from PyTorch 2.4         targe...

[View in documentation](modeling_nemotron.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 2

Context: ...rch, "get_autocast_dtype")             else torch.get_autocast_gpu_dtype()         )         return torch.amp.autocast_mod...

[View in documentation](modeling_nemotron.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   def _cast_if_autocast_enabled(device_...

[View in documentation](modeling_nemotron.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_nemotron.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_nemotron.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...motronRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_nemotron.py_docs.md)

### `head_dim`

Occurrences: 31

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_nemotron.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         return self.d...

[View in documentation](modeling_nemotron.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we just need to keep the orig...

[View in documentation](modeling_nemotron.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modeling_nemotron.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...dels.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_nemotron.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...om torch import Size, Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_nemotron.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: .... (NemotronRMSNorm handles it correctly)          input_dtype = query_states.dtype         device_type = query_...

[View in documentation](modeling_nemotron.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_nemotron.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...      self.mlp = NemotronMLP(config)         self.input_layernorm = NemotronLayerNorm1P(config.hidden_size, eps=con...

[View in documentation](modeling_nemotron.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_nemotron.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_nemotron.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.up_proj =...

[View in documentation](modeling_nemotron.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ron class NemotronRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_nemotron.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_nemotron.py_docs.md)

### `is_autocast_enabled`

Occurrences: 2

Context: ...ast_enabled(device_type, *args):     if not torch.is_autocast_enabled():         return args     else:         # NOTE: ...

[View in documentation](modeling_nemotron.py_docs.md)

### `is_causal`

Occurrences: 8

Context: ...actor = config.partial_rotary_factor         self.is_causal = True         self.rotary_emb = NemotronRotaryEm...

[View in documentation](modeling_nemotron.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_nemotron.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ......utils import auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .configuration_nemotron import Nemo...

[View in documentation](modeling_nemotron.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_nemotron.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return t...

[View in documentation](modeling_nemotron.py_docs.md)

### `k_pass`

Occurrences: 3

Context: ...dim)      rot_dim = cos.shape[-1]     # If q_pass/k_pass is empty, rotary pos embedding is applied to all ...

[View in documentation](modeling_nemotron.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_nemotron.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_nemotron.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_nemotron.py_docs.md)

### `key_states`

Occurrences: 36

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_nemotron.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_nemotron.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_nemotron.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ..."      def __init__(self, config: NemotronConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_nemotron.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...device.type, enabled=False):             return F.layer_norm(*args)   # Copied from transformers.models.llama....

[View in documentation](modeling_nemotron.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_nemotron.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_nemotron.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_nemotron.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_nemotron.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_nemotron.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   def _ca...

[View in documentation](modeling_nemotron.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_nemotron.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_nemotron.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License. """PyTorch Nemotron model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_nemotron.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_nemotron.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_nemotron.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_nemotron.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_nemotron.py_docs.md)

### `mlp_bias`

Occurrences: 2

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermed...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import _flash_attention_forward, flash_attn_suppo...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...orward, flash_attn_supports_top_left_mask from ...modeling_layers import (     GenericForQuestionAnswering,     Gen...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_llama`

Occurrences: 7

Context: ...(*args)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with LLAMA->NEMOTRON,Llama->...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...utWithPast,     CausalLMOutputWithPast, ) from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rop...

[View in documentation](modeling_nemotron.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...NIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_nemotron.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_nemotron.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_nemotron.py_docs.md)

### `norm_eps`

Occurrences: 3

Context: ...emotronLayerNorm1P(config.hidden_size, eps=config.norm_eps)         self.post_attention_layernorm = Nemotron...

[View in documentation](modeling_nemotron.py_docs.md)

### `normalized_shape`

Occurrences: 3

Context: ...yerNorm):     def __init__(         self,         normalized_shape: Union[int, list[int], Size],         eps: float ...

[View in documentation](modeling_nemotron.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_nemotron.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_nemotron.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`NemotronDecoderLayer`]...

[View in documentation](modeling_nemotron.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modeling_nemotron.py_docs.md)

### `num_key_value_heads`

Occurrences: 15

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_nemotron.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.o_proj = nn.Linear(self.head_dim * self.num_heads, self....

[View in documentation](modeling_nemotron.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     # Ignore copy  ...

[View in documentation](modeling_nemotron.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_nemotron.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_nemotron.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_nemotron.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_nemotron.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_nemotron.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_nemotron.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_nemotron.py_docs.md)

### `past_key_values`

Occurrences: 40

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_nemotron.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_nemotron.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_nemotron.py_docs.md)

### `position_embeddings`

Occurrences: 13

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_nemotron.py_docs.md)

### `position_ids`

Occurrences: 29

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_nemotron.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_nemotron.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.post_attention_layernorm = NemotronLayerNorm1P(config.hidden_size, eps=con...

[View in documentation](modeling_nemotron.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_nemotron.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ... k_pass = k[..., :rot_dim], k[..., rot_dim:]      q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_nemotron.py_docs.md)

### `q_len`

Occurrences: 17

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_nemotron.py_docs.md)

### `q_pass`

Occurrences: 3

Context: ...queeze_dim)      rot_dim = cos.shape[-1]     # If q_pass/k_pass is empty, rotary pos embedding is applied ...

[View in documentation](modeling_nemotron.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...otronRotaryEmbedding(config=config)          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_nemotron.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_nemotron.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_nemotron.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_nemotron.py_docs.md)

### `query_states`

Occurrences: 29

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_nemotron.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: NemotronConfig, ...

[View in documentation](modeling_nemotron.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_nemotron.py_docs.md)

### `repeat_kv`

Occurrences: 6

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_nemotron.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_nemotron.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_nemotron.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_nemotron.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_nemotron.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_nemotron.py_docs.md)

### `rot_dim`

Occurrences: 5

Context: ..._dim)     sin = sin.unsqueeze(unsqueeze_dim)      rot_dim = cos.shape[-1]     # If q_pass/k_pass is empty, ...

[View in documentation](modeling_nemotron.py_docs.md)

### `rotary_emb`

Occurrences: 3

Context: ...factor         self.is_causal = True         self.rotary_emb = NemotronRotaryEmbedding(config=config)         ...

[View in documentation](modeling_nemotron.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_nemotron.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 3

Context: ...motron attention module using torch.nn.functional.scaled_dot_product_attention. This module inherits from     `NemotronAttention...

[View in documentation](modeling_nemotron.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = NEMOTRON_ATTENTION_CLASSES[config._attn_impleme...

[View in documentation](modeling_nemotron.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_nemotron.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_nemotron.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...he input to have the shape         # batch_size x seq_length x head_dim x hidden_dim         # therefore we ju...

[View in documentation](modeling_nemotron.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ... Flash Attention requires the layout [batch_size, sequence_length, num_heads, head_dim]. We would need to refactor ...

[View in documentation](modeling_nemotron.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_nemotron.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_nemotron.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...ds,             dropout=dropout_rate,             sliding_window=getattr(self, "sliding_window", None),           ...

[View in documentation](modeling_nemotron.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...emotronConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["NemotronDecoderL...

[View in documentation](modeling_nemotron.py_docs.md)

### `target_dtype`

Occurrences: 9

Context: ...dtype` is there starting from PyTorch 2.4         target_dtype = (             torch.get_autocast_dtype(device_t...

[View in documentation](modeling_nemotron.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_nemotron.py_docs.md)

### `torch`

Occurrences: 120

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_nemotron.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_nemotron.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import Size, Tensor, nn  from ......

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...       return F.layer_norm(*args)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding ...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ions=all_self_attns,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaDecoderLayer`

Occurrences: 1

Context: ... "sdpa": NemotronSdpaAttention, }   # copied from transformers.models.llama.modeling_llama.LlamaDecoderLayer with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaFlashAttention2`

Occurrences: 1

Context: ...put, attn_weights   # NO LONGER EXIST Copied from transformers.models.llama.modeling_llama.LlamaFlashAttention2 with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaForCausalLM`

Occurrences: 1

Context: ...ausal_mask   # TODO: re-enable check: Copied from transformers.models.llama.modeling_llama.LlamaForCausalLM with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...       return F.layer_norm(*args)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaSdpaAttention`

Occurrences: 1

Context: ...put, attn_weights   # NO LONGER EXIST Copied from transformers.models.llama.modeling_llama.LlamaSdpaAttention with LLAMA->NEMOTRON,Llama->Nemotron,llama->nemot...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...roj(self.act_fn(self.up_proj(x)))   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_nemotron.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_nemotron.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_nemotron.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_nemotron.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_nemotron.py_docs.md)

### `use_cache`

Occurrences: 23

Context: ...         output_attentions: bool = False,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_nemotron.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...etattr(self, "sliding_window", None),             use_top_left_mask=self._flash_attn_uses_top_left_mask,             ...

[View in documentation](modeling_nemotron.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_nemotron.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_nemotron.py_docs.md)

### `value_states`

Occurrences: 28

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modeling_nemotron.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_nemotron.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_nemotron.py_docs.md)

