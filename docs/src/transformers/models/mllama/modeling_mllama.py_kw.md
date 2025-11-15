# Keywords: modeling_mllama.py

**File**: `src/transformers/models/mllama/modeling_mllama.py`
**Keywords extracted**: 345

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_mllama.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 4

Context: ...amic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_mllama.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_mllama.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, MllamaVisionModel          >>> checkpoint = "met...

[View in documentation](modeling_mllama.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, MllamaForCausalLM          >>> model = MllamaFor...

[View in documentation](modeling_mllama.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast ...

[View in documentation](modeling_mllama.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 5

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_mllama.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_mllama.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_mllama.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_mllama.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_mllama.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 5

Context: ...ter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mllama.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ..."         Args:             inputs_embeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_mllama.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_mllama.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_mllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mllama.py_docs.md)

### `Image`

Occurrences: 4

Context: ...e:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_mllama.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...ionMLP(config)          self.input_layernorm = nn.LayerNorm(self.hidden_size, eps=config.norm_eps)         se...

[View in documentation](modeling_mllama.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...ls.llama.modeling_llama.LlamaRotaryEmbedding with LlamaConfig->MllamaTextConfig,Llama->Mllama class MllamaRotar...

[View in documentation](modeling_mllama.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaDecoderLayer class MllamaSelfAttentionDecoderLayer(GradientChe...

[View in documentation](modeling_mllama.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with LlamaConfig->MllamaTextConfig,Llama->Mllama ...

[View in documentation](modeling_mllama.py_docs.md)

### `LongTensor`

Occurrences: 24

Context: ...l] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs,     ) -> tuple[torch.T...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaConfig`

Occurrences: 5

Context: ...ck_model_inputs from .configuration_mllama import MllamaConfig, MllamaTextConfig, MllamaVisionConfig   if is_tor...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaCrossAttentionDecoderLayer`

Occurrences: 5

Context: ...dden_states          return hidden_states   class MllamaCrossAttentionDecoderLayer(GradientCheckpointingLayer):     """Cross-attenti...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaEncoderLayer`

Occurrences: 1

Context: ...ers` self attention layers. Each layer is a     [`MllamaEncoderLayer`].      Args:         config: MllamaConfig     ""...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaForCausalLM`

Occurrences: 4

Context: ... a language modeling head on top.     """ ) class MllamaForCausalLM(MllamaPreTrainedModel, GenerationMixin):     conf...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaForConditionalGeneration`

Occurrences: 4

Context: ...on encoder and a language model.     """, ) class MllamaForConditionalGeneration(MllamaPreTrainedModel, GenerationMixin):     _che...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaModel`

Occurrences: 3

Context: ...l without language modeling head.     """ ) class MllamaModel(MllamaPreTrainedModel):     base_model_prefix = "...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaPreTrainedModel`

Occurrences: 7

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class MllamaPreTrainedModel(PreTrainedModel):     config: MllamaConfig     in...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaPrecomputedAspectRatioEmbedding`

Occurrences: 4

Context: ...k.unsqueeze(1)      return attention_mask   class MllamaPrecomputedAspectRatioEmbedding(nn.Module):     def __init__(self, config: Mllama...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaPrecomputedPositionEmbedding`

Occurrences: 3

Context: ... + embeddings         return hidden_state   class MllamaPrecomputedPositionEmbedding(nn.Module):     def __init__(self, config: Mllama...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaRotaryEmbedding`

Occurrences: 2

Context: ...LlamaConfig->MllamaTextConfig,Llama->Mllama class MllamaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaSelfAttentionDecoderLayer`

Occurrences: 4

Context: ...dels.llama.modeling_llama.LlamaDecoderLayer class MllamaSelfAttentionDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaText`

Occurrences: 2

Context: ...els.llama.modeling_llama.LlamaRMSNorm with Llama->MllamaText class MllamaTextRMSNorm(nn.Module):     def __ini...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaTextConfig`

Occurrences: 11

Context: ...s from .configuration_mllama import MllamaConfig, MllamaTextConfig, MllamaVisionConfig   if is_torch_flex_attn_avail...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaTextCrossAttention`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class MllamaTextCrossAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaTextMLP`

Occurrences: 3

Context: ...ng_gemma2.Gemma2MLP with Gemma2->MllamaText class MllamaTextMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaTextModel`

Occurrences: 6

Context: ... self and cross attention layers.     """ ) class MllamaTextModel(MllamaPreTrainedModel):     config: MllamaTextCon...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaTextRMSNorm`

Occurrences: 10

Context: ...g_llama.LlamaRMSNorm with Llama->MllamaText class MllamaTextRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaTextSelfAttention`

Occurrences: 4

Context: ...alf(k) * sin)     return q_embed, k_embed   class MllamaTextSelfAttention(nn.Module):     def __init__(self, config: Mllama...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVision`

Occurrences: 1

Context: ...mers.models.clip.modeling_clip.CLIPMLP with CLIP->MllamaVision class MllamaVisionMLP(nn.Module):     def __init_...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class MllamaVisionAttention(nn.Module):     def __init__(self, config: Mllama...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVisionConfig`

Occurrences: 8

Context: ...ion_mllama import MllamaConfig, MllamaTextConfig, MllamaVisionConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVisionEncoder`

Occurrences: 3

Context: ...hidden_state          return hidden_state   class MllamaVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVisionEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class MllamaVisionEncoderLayer(nn.Module):     def __init__(self, config: Mllama...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVisionMLP`

Occurrences: 2

Context: ...deling_clip.CLIPMLP with CLIP->MllamaVision class MllamaVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mllama.py_docs.md)

### `MllamaVisionModel`

Occurrences: 6

Context: ...s_(module.weight)         elif isinstance(module, MllamaVisionModel):             init.normal_(module.class_embedding...

[View in documentation](modeling_mllama.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    self.config = config         self.layers = nn.ModuleList([MllamaVisionEncoderLayer(config, is_gated) for _...

[View in documentation](modeling_mllama.py_docs.md)

### `Optional`

Occurrences: 79

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_mllama.py_docs.md)

### `OutputRecorder`

Occurrences: 4

Context: ...n_available, logging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_mllama im...

[View in documentation](modeling_mllama.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_mllama.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_mllama.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Mllama model."""  import math from collections.ab...

[View in documentation](modeling_mllama.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_...

[View in documentation](modeling_mllama.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_mllama.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...es,             )         else:             raise ValueError(                 "Cross attention layer can't fin...

[View in documentation](modeling_mllama.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...ecomputedAspectRatioEmbedding(nn.Module):     def __init__(self, config: MllamaVisionConfig, is_gated: bool ...

[View in documentation](modeling_mllama.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...),         ],     }      @torch.no_grad()     def _init_weights(self, module):         std = getattr(self.config,...

[View in documentation](modeling_mllama.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_mllama.py_docs.md)

### `_prepare_aspect_ratio_attention_mask`

Occurrences: 2

Context: ...tention_mask, full_text_row_masked_out_mask   def _prepare_aspect_ratio_attention_mask(     aspect_ratio_mask: torch.Tensor,     num_pat...

[View in documentation](modeling_mllama.py_docs.md)

### `_prepare_cross_attention_mask`

Occurrences: 2

Context: ...mask  logger = logging.get_logger(__name__)   def _prepare_cross_attention_mask(     cross_attention_mask: torch.Tensor,     num_...

[View in documentation](modeling_mllama.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ... transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_mllama.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 2

Context: ...sk"] = None          return model_inputs      def _update_model_kwargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder, ...

[View in documentation](modeling_mllama.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...e, bias=False)         # Ignore copy         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_mllama.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_mllama.py_docs.md)

### `all_intermediate_hidden_states`

Occurrences: 2

Context: ...mediate layer outputs from encoder output         all_intermediate_hidden_states = [output.hidden_states[i] for i in self.intermed...

[View in documentation](modeling_mllama.py_docs.md)

### `apply_class_embedding`

Occurrences: 2

Context: ... """         return self.patch_embedding      def apply_class_embedding(self, hidden_state: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_mllama.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_mllama.py_docs.md)

### `aspect_ratio_id`

Occurrences: 3

Context: ... it was split into 2 tiles horizontally, and its `aspect_ratio_id` would be 2.         aspect_ratio_mask (`torch.Te...

[View in documentation](modeling_mllama.py_docs.md)

### `aspect_ratio_ids`

Occurrences: 25

Context: ...    def forward(self, hidden_state: torch.Tensor, aspect_ratio_ids: torch.Tensor) -> torch.Tensor:         embedding...

[View in documentation](modeling_mllama.py_docs.md)

### `aspect_ratio_mask`

Occurrences: 19

Context: ...k   def _prepare_aspect_ratio_attention_mask(     aspect_ratio_mask: torch.Tensor,     num_patches: int,     target_l...

[View in documentation](modeling_mllama.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_mllama.py_docs.md)

### `attention_heads`

Occurrences: 3

Context: ...onfig.hidden_size         self.num_heads = config.attention_heads         self.head_dim = config.hidden_size // con...

[View in documentation](modeling_mllama.py_docs.md)

### `attention_interface`

Occurrences: 9

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward          if s...

[View in documentation](modeling_mllama.py_docs.md)

### `attention_mask`

Occurrences: 81

Context: ...size, max_num_tiles = aspect_ratio_mask.shape     attention_mask = aspect_ratio_mask.view(batch_size, max_num_tile...

[View in documentation](modeling_mllama.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_mllama.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_mllama.py_docs.md)

### `attn_output`

Occurrences: 22

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_mllama.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_mllama.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, ...

[View in documentation](modeling_mllama.py_docs.md)

### `base_model_prefix`

Occurrences: 4

Context: ...TrainedModel):     config: MllamaVisionConfig     base_model_prefix = "vision_model"     input_modalities = "image"  ...

[View in documentation](modeling_mllama.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..., temperature=0.6)         >>> result = tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_mllama.py_docs.md)

### `batch_size`

Occurrences: 59

Context: ...   # reshape so it can be used by attn module     batch_size, text_total_length, *_ = cross_attention_mask.sha...

[View in documentation](modeling_mllama.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_mllama.py_docs.md)

### `cache_position`

Occurrences: 46

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_mllama.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_mllama.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from ...ut...

[View in documentation](modeling_mllama.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_mllama.py_docs.md)

### `check_model_inputs`

Occurrences: 4

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_mllama import MllamaConfig, M...

[View in documentation](modeling_mllama.py_docs.md)

### `class_embedding`

Occurrences: 5

Context: ...lamaVisionModel):             init.normal_(module.class_embedding, std=std)         elif isinstance(module, MllamaP...

[View in documentation](modeling_mllama.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         >>> print(result)         If I ...

[View in documentation](modeling_mllama.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch Mllama model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_mllama.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_mllama.py_docs.md)

### `configuration_mllama`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_mllama import MllamaConfig, MllamaTextConfig, MllamaVisi...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attention_layers`

Occurrences: 4

Context: ...onfig.hidden_size, self.padding_idx)         self.cross_attention_layers = config.cross_attention_layers          layers =...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attention_mask`

Occurrences: 46

Context: ..._name__)   def _prepare_cross_attention_mask(     cross_attention_mask: torch.Tensor,     num_vision_tokens: int,     dt...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attention_mask_prev`

Occurrences: 4

Context: ...el_kwargs, is_encoder_decoder, **kwargs):         cross_attention_mask_prev = model_kwargs.get("cross_attention_mask", None) ...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attention_states`

Occurrences: 31

Context: ...elf,         hidden_states: torch.Tensor,         cross_attention_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...)         self.layer_idx = layer_idx         self.cross_attn = MllamaTextCrossAttention(config, layer_idx=laye...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attn_attn_gate`

Occurrences: 3

Context: ...idden_size, eps=config.rms_norm_eps)         self.cross_attn_attn_gate = torch.nn.Parameter(torch.zeros(1))          sel...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attn_mlp_gate`

Occurrences: 3

Context: ...idden_size, eps=config.rms_norm_eps)         self.cross_attn_mlp_gate = torch.nn.Parameter(torch.zeros(1))      def for...

[View in documentation](modeling_mllama.py_docs.md)

### `cross_attn_states`

Occurrences: 1

Context: ...       "Cross attention layer can't find neither `cross_attn_states` nor cached values for key/values!"             )...

[View in documentation](modeling_mllama.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     The Mllama Vision Model which consists of...

[View in documentation](modeling_mllama.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_mllama.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...       """         # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_mllama.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_mllama.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_ids)          # decoder layers         for idx, decoder_layer in enumerate(self.layers):             # For text...

[View in documentation](modeling_mllama.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_mllama.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...= model.generate(inputs.input_ids, max_length=40, do_sample=True, temperature=0.6)         >>> result = token...

[View in documentation](modeling_mllama.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_mllama.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_mllama.py_docs.md)

### `eager_attention_forward`

Occurrences: 5

Context: ...ied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_mllama.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...it__()          self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_mllama.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ... self.vocab_size = config.vocab_size         self.embed_tokens = nn.Embedding(config.vocab_size + 8, config.hidd...

[View in documentation](modeling_mllama.py_docs.md)

### `encoder`

Occurrences: 6

Context: ...VisionEncoder(nn.Module):     """     Transformer encoder consisting of `config.num_hidden_layers` self att...

[View in documentation](modeling_mllama.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...      """         encoder_states = ()         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_mllama.py_docs.md)

### `encoder_states`

Occurrences: 4

Context: ...(../glossary#attention-mask)          """         encoder_states = ()         for encoder_layer in self.layers:   ...

[View in documentation](modeling_mllama.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_mllama.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_mllama.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_mllama.py_docs.md)

### `forward`

Occurrences: 24

Context: ...self.gate = nn.Parameter(torch.zeros(1))      def forward(self, hidden_state: torch.Tensor, aspect_ratio_id...

[View in documentation](modeling_mllama.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...11B-Vision"         >>> model = MllamaVisionModel.from_pretrained(checkpoint)         >>> processor = AutoProcessor...

[View in documentation](modeling_mllama.py_docs.md)

### `full_text_row_masked_out_mask`

Occurrences: 21

Context: ...  negative_inf_value = torch.finfo(dtype).min     full_text_row_masked_out_mask = (         (cross_attention_mask != negative_inf...

[View in documentation](modeling_mllama.py_docs.md)

### `gate_attn`

Occurrences: 3

Context: ....norm_eps)          if is_gated:             self.gate_attn = nn.Parameter(torch.ones(1) * math.pi / 4)      ...

[View in documentation](modeling_mllama.py_docs.md)

### `gate_ffn`

Occurrences: 3

Context: ...ter(torch.ones(1) * math.pi / 4)             self.gate_ffn = nn.Parameter(torch.ones(1) * math.pi / 4)      ...

[View in documentation](modeling_mllama.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_mllama.py_docs.md)

### `gated_position_embedding`

Occurrences: 2

Context: ...rch.Tensor:         # position embeddings         gated_position_embedding = (1 - self.gate.tanh()) * self.embedding        ...

[View in documentation](modeling_mllama.py_docs.md)

### `gated_positional_embedding`

Occurrences: 2

Context: ...ale * torch.randn(self.hidden_size))         self.gated_positional_embedding = MllamaPrecomputedPositionEmbedding(config)     ...

[View in documentation](modeling_mllama.py_docs.md)

### `gated_tile_position_embedding`

Occurrences: 2

Context: ...f.num_patches, self.hidden_size         )         gated_tile_position_embedding = self.gate.tanh() * tile_position_embedding     ...

[View in documentation](modeling_mllama.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=40,...

[View in documentation](modeling_mllama.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ompt_len = inputs.input_ids.shape[-1]         >>> generated_ids = output[:, prompt_len:]         >>> generated_te...

[View in documentation](modeling_mllama.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...enerated_ids = output[:, prompt_len:]         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_mllama.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      @c...

[View in documentation](modeling_mllama.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...is_gated=True)          self.post_init()      def get_input_embeddings(self):         """         This function is used ...

[View in documentation](modeling_mllama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort make_flex_block_causal_mask  logger = logging.get_logger(__name__)   def _prepare_cross_attention_mask(   ...

[View in documentation](modeling_mllama.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_mllama.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ... mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0         u...

[View in documentation](modeling_mllama.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...ttr(self.config, "initializer_range", self.config.get_text_config().initializer_range)          if isinstance(modul...

[View in documentation](modeling_mllama.py_docs.md)

### `global_output`

Occurrences: 2

Context: ...hes + num_padding_patches), dim         )         global_output = self.global_transformer(             hidden_sta...

[View in documentation](modeling_mllama.py_docs.md)

### `global_transformer`

Occurrences: 2

Context: ...g.num_hidden_layers, is_gated=False)         self.global_transformer = MllamaVisionEncoder(config, config.num_global_l...

[View in documentation](modeling_mllama.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._gated) for _ in range(num_layers)])         self.gradient_checkpointing = False         self.config = config      def for...

[View in documentation](modeling_mllama.py_docs.md)

### `head_dim`

Occurrences: 40

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_mllama.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_mllama.py_docs.md)

### `hidden_size`

Occurrences: 65

Context: ...max_num_tiles = config.max_num_tiles         self.hidden_size = config.hidden_size         self.max_aspect_rati...

[View in documentation](modeling_mllama.py_docs.md)

### `hidden_state`

Occurrences: 84

Context: ....Parameter(torch.zeros(1))      def forward(self, hidden_state: torch.Tensor, aspect_ratio_ids: torch.Tensor) ->...

[View in documentation](modeling_mllama.py_docs.md)

### `hidden_states`

Occurrences: 92

Context: ..._size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_mllama.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...spect_ratio_id         self.num_patches = (config.image_size // config.patch_size) ** 2 + 1         self.hidde...

[View in documentation](modeling_mllama.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_mllama.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mllama.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...elf, module):         std = getattr(self.config, "initializer_range", self.config.get_text_config().initializer_range...

[View in documentation](modeling_mllama.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_mllama.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modeling_mllama.py_docs.md)

### `input_layernorm`

Occurrences: 6

Context: ... self.mlp = MllamaVisionMLP(config)          self.input_layernorm = nn.LayerNorm(self.hidden_size, eps=config.norm_...

[View in documentation](modeling_mllama.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...el(PreTrainedModel):     config: MllamaConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_mllama.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_mllama.py_docs.md)

### `inputs_embeds`

Occurrences: 25

Context: ...delOutput:         r"""         Args:             inputs_embeds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_mllama.py_docs.md)

### `intermediate`

Occurrences: 3

Context: ..., num_tiles, num_patches, dim)          # Collect intermediate layer outputs from encoder output         all_int...

[View in documentation](modeling_mllama.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 8

Context: ...or i in self.intermediate_layers_indices]         intermediate_hidden_states = torch.stack(all_intermediate_hidden_states, dim...

[View in documentation](modeling_mllama.py_docs.md)

### `intermediate_layers_indices`

Occurrences: 3

Context: ...f.num_channels = config.num_channels         self.intermediate_layers_indices = config.intermediate_layers_indices          sel...

[View in documentation](modeling_mllama.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_mllama.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...llama class MllamaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_mllama.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_mllama.py_docs.md)

### `inverted_cross_attn_mask`

Occurrences: 3

Context: ...tion_mask.unsqueeze(1)      # invert the mask     inverted_cross_attn_mask = (1.0 - cross_attention_mask).to(dtype)     cros...

[View in documentation](modeling_mllama.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...          self.layer_idx = layer_idx         self.is_causal = True          self.q_proj = nn.Linear(self.hidd...

[View in documentation](modeling_mllama.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_mllama.py_docs.md)

### `is_cross_attention_cache_empty`

Occurrences: 2

Context: ... = idx in self.cross_attention_layers             is_cross_attention_cache_empty = past_key_values is None or (                 pa...

[View in documentation](modeling_mllama.py_docs.md)

### `is_cross_attention_layer`

Occurrences: 2

Context: ...  # or cached cross attention states.             is_cross_attention_layer = idx in self.cross_attention_layers             ...

[View in documentation](modeling_mllama.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...wargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder, **kwargs):         cross_attention_mask_prev = m...

[View in documentation](modeling_mllama.py_docs.md)

### `is_gated`

Occurrences: 19

Context: ...   def __init__(self, config: MllamaVisionConfig, is_gated: bool = True):         super().__init__()        ...

[View in documentation](modeling_mllama.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from ...utils.generic import OutputRecor...

[View in documentation](modeling_mllama.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_mllama.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_mllama.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.k_norm = MllamaTextRMSNorm(self.head_dim, eps=config.rms...

[View in documentation](modeling_mllama.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...m_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_mllama.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...       out_channels=self.hidden_size,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_mllama.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.              use_...

[View in documentation](modeling_mllama.py_docs.md)

### `key_states`

Occurrences: 21

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_mllama.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_mllama.py_docs.md)

### `kv_seq_len`

Occurrences: 3

Context: ...batch_size, q_seq_len, _ = query.shape         _, kv_seq_len, _ = key.shape          query = query.view(batch_...

[View in documentation](modeling_mllama.py_docs.md)

### `language_moddel`

Occurrences: 1

Context: ... # _tied_weights_keys = {"lm_head.weight": "model.language_moddel.embed_tokens.weight"}      def __init__(self, con...

[View in documentation](modeling_mllama.py_docs.md)

### `language_model`

Occurrences: 15

Context: ...config: MllamaTextConfig     base_model_prefix = "language_model.model"     input_modalities = "text"      def __i...

[View in documentation](modeling_mllama.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ... (hidden_states,)          return BaseModelOutput(last_hidden_state=hidden_states, hidden_states=encoder_states)   # ...

[View in documentation](modeling_mllama.py_docs.md)

### `layer_idx`

Occurrences: 24

Context: ...onfig: Optional[MllamaTextConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_mllama.py_docs.md)

### `layer_name`

Occurrences: 3

Context: ... OutputRecorder(MllamaTextSelfAttention, index=1, layer_name="self_attn"),             OutputRecorder(MllamaTe...

[View in documentation](modeling_mllama.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_mllama.py_docs.md)

### `layernorm_post`

Occurrences: 2

Context: ...pre = nn.LayerNorm(self.hidden_size)         self.layernorm_post = nn.LayerNorm(self.hidden_size)          # encod...

[View in documentation](modeling_mllama.py_docs.md)

### `layernorm_pre`

Occurrences: 2

Context: ...s_gated=True)          # layer norms         self.layernorm_pre = nn.LayerNorm(self.hidden_size)         self.lay...

[View in documentation](modeling_mllama.py_docs.md)

### `lm_head`

Occurrences: 7

Context: ...Model._from_config(self.text_config)         self.lm_head = nn.Linear(self.text_config.hidden_size, self.vo...

[View in documentation](modeling_mllama.py_docs.md)

### `logits_to_keep`

Occurrences: 11

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_mllama.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_mllama.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask  logger = logging.get_logger(__name__)   def _pre...

[View in documentation](modeling_mllama.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_mllama.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...  cross_attention_mask = inverted_cross_attn_mask.masked_fill(         inverted_cross_attn_mask.to(torch.bool),...

[View in documentation](modeling_mllama.py_docs.md)

### `math`

Occurrences: 3

Context: ... the License. """PyTorch Mllama model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_mllama.py_docs.md)

### `max_aspect_ratio_id`

Occurrences: 6

Context: ...elf.hidden_size = config.hidden_size         self.max_aspect_ratio_id = config.max_aspect_ratio_id         self.is_gate...

[View in documentation](modeling_mllama.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=40, do_sample=True, temperature=0.6)         >>> ...

[View in documentation](modeling_mllama.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...ate         >>> output = model.generate(**inputs, max_new_tokens=15)          >>> prompt_len = inputs.input_ids.sh...

[View in documentation](modeling_mllama.py_docs.md)

### `max_num_images`

Occurrences: 10

Context: ..._ratio_ids (`torch.Tensor` of shape `(batch_size, max_num_images)`, *optional*):             Aspect ratio ids used...

[View in documentation](modeling_mllama.py_docs.md)

### `max_num_tiles`

Occurrences: 24

Context: ...spect ratio mask to target_length     batch_size, max_num_tiles = aspect_ratio_mask.shape     attention_mask = as...

[View in documentation](modeling_mllama.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_mllama.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_mllama.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_mllama.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_mllama.py_docs.md)

### `model_kwargs`

Occurrences: 7

Context: ...update_model_kwargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder, **kwargs):         cross_att...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...en_state   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->MllamaVision class MllamaVisio...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...gate)      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_llama`

Occurrences: 7

Context: ..._states   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tens...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, ...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rop...

[View in documentation](modeling_mllama.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...NIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_mllama.py_docs.md)

### `multi_modal_projector`

Occurrences: 4

Context: ...del._from_config(config.text_config)         self.multi_modal_projector = nn.Linear(             config.vision_config.vis...

[View in documentation](modeling_mllama.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_mllama.py_docs.md)

### `negative_inf_value`

Occurrences: 2

Context: ...ns negative infinity values, otherwise it's 1     negative_inf_value = torch.finfo(dtype).min     full_text_row_masked...

[View in documentation](modeling_mllama.py_docs.md)

### `new_image`

Occurrences: 1

Context: ...we still update the cross key states, past_image, new_image. And use it!                 key_states, value_st...

[View in documentation](modeling_mllama.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...q, attention_factor      # Ignore copy     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_mllama.py_docs.md)

### `norm_eps`

Occurrences: 2

Context: ...rnorm = nn.LayerNorm(self.hidden_size, eps=config.norm_eps)         self.post_attention_layernorm = nn.Layer...

[View in documentation](modeling_mllama.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_mllama.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.num_channels = config.num_channels         self.intermediate_l...

[View in documentation](modeling_mllama.py_docs.md)

### `num_concurrent_media`

Occurrences: 14

Context: ...680])         ```         """         batch_size, num_concurrent_media, num_tiles, num_channels, height, width = pixel_v...

[View in documentation](modeling_mllama.py_docs.md)

### `num_global_layers`

Occurrences: 1

Context: ..._transformer = MllamaVisionEncoder(config, config.num_global_layers, is_gated=True)          self.post_init()      de...

[View in documentation](modeling_mllama.py_docs.md)

### `num_heads`

Occurrences: 20

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.attention_heads         self.head_dim = ...

[View in documentation](modeling_mllama.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Mll...

[View in documentation](modeling_mllama.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_mllama.py_docs.md)

### `num_key_value_heads`

Occurrences: 18

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_mllama.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...   def __init__(self, config: MllamaVisionConfig, num_layers=32, is_gated=False):         super().__init__()  ...

[View in documentation](modeling_mllama.py_docs.md)

### `num_padding_patches`

Occurrences: 8

Context: ...    # Compute the number of tokens to pad         num_padding_patches = (8 - (hidden_state.shape[-2] % 8)) % 8         ...

[View in documentation](modeling_mllama.py_docs.md)

### `num_patches`

Occurrences: 21

Context: ...on_mask(     aspect_ratio_mask: torch.Tensor,     num_patches: int,     target_length: int,     dtype: torch.dt...

[View in documentation](modeling_mllama.py_docs.md)

### `num_tiles`

Occurrences: 11

Context: ...    """         batch_size, num_concurrent_media, num_tiles, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_mllama.py_docs.md)

### `num_vision_tokens`

Occurrences: 3

Context: ...mask(     cross_attention_mask: torch.Tensor,     num_vision_tokens: int,     dtype: str, ) -> tuple[torch.Tensor, to...

[View in documentation](modeling_mllama.py_docs.md)

### `o_proj`

Occurrences: 6

Context: ...m_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_mllama.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_mllama.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_mllama.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.hidden_size,             kernel_size=self.pa...

[View in documentation](modeling_mllama.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...h.Tensor,         past_key_values: Cache,         output_attentions: bool = False,     ):         if self.config._att...

[View in documentation](modeling_mllama.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...     padding = (0, 0, 0, num_padding_patches)  # (pad_left, pad_right, pad_left for dim -2, pad_right for di...

[View in documentation](modeling_mllama.py_docs.md)

### `pad_patches`

Occurrences: 2

Context: ...target_length, 1)      # Mask padding patches     pad_patches = target_length - num_patches     attention_mask[...

[View in documentation](modeling_mllama.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...ng = (0, 0, 0, num_padding_patches)  # (pad_left, pad_right, pad_left for dim -2, pad_right for dim -2)      ...

[View in documentation](modeling_mllama.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_mllama.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_mllama.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_mllama.py_docs.md)

### `past_image`

Occurrences: 1

Context: ...          # we still update the cross key states, past_image, new_image. And use it!                 key_state...

[View in documentation](modeling_mllama.py_docs.md)

### `past_key_values`

Occurrences: 54

Context: ...on_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_mllama.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_mllama.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_mllama.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...lf.scale = config.hidden_size**-0.5          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_mllama.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...vice = self.patch_embedding.weight.device         patch_embeds = self.patch_embedding(pixel_values.to(target_dev...

[View in documentation](modeling_mllama.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...  self.num_patches = (config.image_size // config.patch_size) ** 2 + 1         self.hidden_size = config.hidde...

[View in documentation](modeling_mllama.py_docs.md)

### `pixel_values`

Occurrences: 20

Context: ...   @auto_docstring     def forward(         self, pixel_values: torch.Tensor, aspect_ratio_ids: torch.Tensor, as...

[View in documentation](modeling_mllama.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...h.zeros(1))          # position embedding         position_embedding = torch.randn(self.num_patches, self.hidden_size)...

[View in documentation](modeling_mllama.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...or,         attention_mask: torch.Tensor,         position_embeddings: torch.Tensor,         past_key_values=None,     ...

[View in documentation](modeling_mllama.py_docs.md)

### `position_ids`

Occurrences: 34

Context: ..._pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_mllama.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_mllama.py_docs.md)

### `post_attention_layernorm`

Occurrences: 6

Context: ...lf.hidden_size, eps=config.norm_eps)         self.post_attention_layernorm = nn.LayerNorm(self.hidden_size, eps=config.norm_...

[View in documentation](modeling_mllama.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...g.num_global_layers, is_gated=True)          self.post_init()      def get_input_embeddings(self):         ""...

[View in documentation](modeling_mllama.py_docs.md)

### `post_tile_positional_embedding`

Occurrences: 2

Context: ...atioEmbedding(config, is_gated=True)         self.post_tile_positional_embedding = MllamaPrecomputedAspectRatioEmbedding(config, i...

[View in documentation](modeling_mllama.py_docs.md)

### `pre_tile_positional_embedding`

Occurrences: 2

Context: ...recomputedPositionEmbedding(config)          self.pre_tile_positional_embedding = MllamaPrecomputedAspectRatioEmbedding(config, i...

[View in documentation](modeling_mllama.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids=None,         in...

[View in documentation](modeling_mllama.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_mllama.py_docs.md)

### `prompt_len`

Occurrences: 2

Context: ...enerate(**inputs, max_new_tokens=15)          >>> prompt_len = inputs.input_ids.shape[-1]         >>> generate...

[View in documentation](modeling_mllama.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_mllama.py_docs.md)

### `q_len`

Occurrences: 8

Context: ...put shape: Batch x Time x Channel"""         bsz, q_len, _ = hidden_states.size()         query_states = ...

[View in documentation](modeling_mllama.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ..._dim, self.hidden_size, bias=False)          self.q_norm = MllamaTextRMSNorm(self.head_dim, eps=config.rms...

[View in documentation](modeling_mllama.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...      self.num_key_value_groups = 1          self.q_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_mllama.py_docs.md)

### `q_seq_len`

Occurrences: 3

Context: ... = self.v_proj(hidden_state)          batch_size, q_seq_len, _ = query.shape         _, kv_seq_len, _ = key.s...

[View in documentation](modeling_mllama.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_mllama.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_mllama.py_docs.md)

### `query_states`

Occurrences: 12

Context: ...     bsz, q_len, _ = hidden_states.size()         query_states = self.q_proj(hidden_states)         query_states...

[View in documentation](modeling_mllama.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: MllamaTextConfig...

[View in documentation](modeling_mllama.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...e     cross_attention_mask = cross_attention_mask.repeat_interleave(num_vision_tokens, dim=3)     cross_attention_mas...

[View in documentation](modeling_mllama.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_mllama.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_mllama.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...raw)         >>> inputs = processor(images=image, return_tensors="pt")          >>> output = model(**inputs)      ...

[View in documentation](modeling_mllama.py_docs.md)

### `rms_norm_eps`

Occurrences: 7

Context: ...orm = MllamaTextRMSNorm(self.head_dim, eps=config.rms_norm_eps)         self.k_norm = MllamaTextRMSNorm(self.hea...

[View in documentation](modeling_mllama.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_mllama.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_mllama.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_mllama.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_mllama.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = MllamaRotaryEmbedding(config=config)          s...

[View in documentation](modeling_mllama.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_mllama.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_mllama.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...ate_size = config.intermediate_size          self.self_attn = MllamaVisionAttention(config)         self.mlp ...

[View in documentation](modeling_mllama.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_mllama.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_mllama.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, seq_length, max_num_images, max_num_tiles)`, *optional*):   ...

[View in documentation](modeling_mllama.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_mllama.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_mllama.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_mllama.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...>>> result = tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_mllama.py_docs.md)

### `slice_index`

Occurrences: 3

Context: ...state, padding, mode="constant", value=0)         slice_index = -num_padding_patches if num_padding_patches > 0...

[View in documentation](modeling_mllama.py_docs.md)

### `slice_indices`

Occurrences: 4

Context: ...hidden_states = outputs.last_hidden_state         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_mllama.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = [         "MllamaV...

[View in documentation](modeling_mllama.py_docs.md)

### `target_device`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         target_device = self.patch_embedding.weight.device         patc...

[View in documentation](modeling_mllama.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...ent_media, -1)          # Patch embedding         target_dtype = self.patch_embedding.weight.dtype         targe...

[View in documentation](modeling_mllama.py_docs.md)

### `target_length`

Occurrences: 16

Context: ...tio_mask: torch.Tensor,     num_patches: int,     target_length: int,     dtype: torch.dtype, ) -> torch.Tensor: ...

[View in documentation](modeling_mllama.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...).__init__(config.get_text_config())         self.text_config = config.get_text_config()         self.vocab_siz...

[View in documentation](modeling_mllama.py_docs.md)

### `text_total_length`

Occurrences: 2

Context: ... so it can be used by attn module     batch_size, text_total_length, *_ = cross_attention_mask.shape     cross_attent...

[View in documentation](modeling_mllama.py_docs.md)

### `tile_embedding`

Occurrences: 2

Context: ...)          # tile position embedding         self.tile_embedding = nn.Embedding(             self.max_aspect_ratio...

[View in documentation](modeling_mllama.py_docs.md)

### `tile_position_embedding`

Occurrences: 4

Context: ...   # precomputed tile position embeddings         tile_position_embedding = self.tile_embedding(aspect_ratio_ids)         b...

[View in documentation](modeling_mllama.py_docs.md)

### `torch`

Occurrences: 203

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_mllama.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_mllama.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...ding          return hidden_state   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->Mlla...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ...ding          return hidden_state   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->MllamaVision class MllamaVisionMLP(nn....

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.gemma2.modeling_gemma2.Gemma2MLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.gemma2.modeling_gemma2.Gemma2MLP with Gemma2->MllamaText class MllamaTextMLP(nn.Mo...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...      init.zeros_(module.gate)      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaDecoderLayer`

Occurrences: 1

Context: ...oj(x))         return down_proj   # Modified from transformers.models.llama.modeling_llama.LlamaDecoderLayer class MllamaSelfAttentionDecoderLayer(GradientChe...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRMSNorm`

Occurrences: 1

Context: ...es, hidden_states=encoder_states)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->MllamaText class MllamaTextRMSNorm(nn...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...tes          return hidden_states   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with LlamaConfig->MllamaTextConfig,Llama->Mllama ...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.eager_attention_forward`

Occurrences: 1

Context: ...ue_heads * n_rep, slen, head_dim)   # Copied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_mllama.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_mllama.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...attention_mask != negative_inf_value).any(dim=-1).type_as(cross_attention_mask)[..., None]     )     cross_...

[View in documentation](modeling_mllama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_mllama.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_mllama.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_mllama.py_docs.md)

### `use_cache`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_mllama.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_mllama.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...m_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_mllama.py_docs.md)

### `value_states`

Occurrences: 15

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_mllama.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_mllama.py_docs.md)

### `vision`

Occurrences: 9

Context: ...    The Mllama Vision Model which consists of two vision encoders.     """ ) class MllamaVisionModel(Mllam...

[View in documentation](modeling_mllama.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...g.hidden_size         self.max_num_tiles = config.vision_config.max_num_tiles         self.vision_output_dim = co...

[View in documentation](modeling_mllama.py_docs.md)

### `vision_model`

Occurrences: 10

Context: ...nfig: MllamaVisionConfig     base_model_prefix = "vision_model"     input_modalities = "image"      def __init__...

[View in documentation](modeling_mllama.py_docs.md)

### `vision_output_dim`

Occurrences: 3

Context: ...= config.vision_config.max_num_tiles         self.vision_output_dim = config.vision_config.vision_output_dim         ...

[View in documentation](modeling_mllama.py_docs.md)

### `vision_outputs`

Occurrences: 2

Context: ...# get vision tokens from vision model             vision_outputs = self.vision_model(                 pixel_values...

[View in documentation](modeling_mllama.py_docs.md)

### `vocab_size`

Occurrences: 15

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size         self.embed_tokens = n...

[View in documentation](modeling_mllama.py_docs.md)

