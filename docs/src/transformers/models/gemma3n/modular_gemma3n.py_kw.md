# Keywords: modular_gemma3n.py

**File**: `src/transformers/models/gemma3n/modular_gemma3n.py`
**Keywords extracted**: 623

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_gemma3n.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_gemma3n.py_docs.md)

### `AltUp`

Occurrences: 6

Context: ...           The index of the prediction from which AltUp will compute additional predictions or correct   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...   def multi_modal_projector(self):         raise AttributeError("Use embed_vision instead of multi_modal_projecto...

[View in documentation](modular_gemma3n.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):             Custom vision ...

[View in documentation](modular_gemma3n.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from ..gemma2.configuration_gemma2 import Gemma2C...

[View in documentation](modular_gemma3n.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, Gemma3nForConditionalGeneration          >>> mod...

[View in documentation](modular_gemma3n.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_gemma3n.py_docs.md)

### `BoolTensor`

Occurrences: 6

Context: ...rd(self, hidden_states: torch.Tensor, mask: torch.BoolTensor) -> torch.Tensor:         # sl.Dense uses jax.num...

[View in documentation](modular_gemma3n.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_gemma3n.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... License. import math from collections.abc import Callable, Sequence from typing import Any, Optional, Union...

[View in documentation](modular_gemma3n.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...   # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()              flat_logits = shift_logits.view(-1...

[View in documentation](modular_gemma3n.py_docs.md)

### `CumulativeGroupNorm`

Occurrences: 1

Context: ...s block consists of a 2D convolution, followed by CumulativeGroupNorm,     and a ReLU activation. It handles manual pad...

[View in documentation](modular_gemma3n.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_gemma3n.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_gemma3n.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma2Config`

Occurrences: 2

Context: ...toModel from ..gemma2.configuration_gemma2 import Gemma2Config from ..gemma2.modeling_gemma2 import (     Gemma2...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioAttention`

Occurrences: 3

Context: ...         return term_ac + term_bd_shifted   class Gemma3nAudioAttention(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioConfig`

Occurrences: 23

Context: ...ity_pattern = activation_sparsity_pattern   class Gemma3nAudioConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioConformerAttention`

Occurrences: 2

Context: ...r(output_flattened)         return output   class Gemma3nAudioConformerAttention(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioConformerBlock`

Occurrences: 2

Context: ..._encodings_residual         return output   class Gemma3nAudioConformerBlock(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioConformerFeedForward`

Occurrences: 3

Context: ...to_attn + self.post_norm(audio_encodings)   class Gemma3nAudioConformerFeedForward(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioConformerLightConv1d`

Occurrences: 2

Context: ...(audio_encodings * self.post_layer_scale)   class Gemma3nAudioConformerLightConv1d(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioCumulativeGroupNorm`

Occurrences: 3

Context: ... :q_time]          return context_vectors   class Gemma3nAudioCumulativeGroupNorm(nn.Module):     """Applies Group Normalization cu...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioEncoder`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`Gemma3nAudioEncoder`]. It is used to instantiate     an `Gemma3nAudio...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioRelativePositionEmbedding`

Occurrences: 2

Context: ...ut.type_as(x)   # ==== Audio Encoder ====   class Gemma3nAudioRelativePositionEmbedding(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioSSCPConvBlock`

Occurrences: 3

Context: ...      return final_output.to(input_dtype)   class Gemma3nAudioSSCPConvBlock(nn.Module):     """A single convolution block for...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nAudioSubSampleConvProjection`

Occurrences: 2

Context: ...n self.activation(audio_encodings_normed)   class Gemma3nAudioSubSampleConvProjection(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nCausalLMOutputWithPast`

Occurrences: 4

Context: ...tates: Optional[torch.FloatTensor] = None   class Gemma3nCausalLMOutputWithPast(PaliGemmaCausalLMOutputWithPast):     r"""     lo...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nConfig`

Occurrences: 7

Context: ...rm_eps         super().__init__(**kwargs)   class Gemma3nConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nForCausalLM`

Occurrences: 2

Context: ...uage model with a language modeling head.") class Gemma3nForCausalLM(Gemma3ForCausalLM):     _checkpoint_conversion_ma...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nForConditionalGeneration`

Occurrences: 8

Context: ...when converting `input_ids` to embeddings in the `Gemma3nForConditionalGeneration` model.         vocab_offset (`int`, *optional*, ...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nModel`

Occurrences: 2

Context: ...out a     language modeling head.     """ ) class Gemma3nModel(PaliGemmaModel):     _checkpoint_conversion_mappi...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nModelOutputWithPast`

Occurrences: 2

Context: ...elf.initializer_range = initializer_range   class Gemma3nModelOutputWithPast(PaligemmaModelOutputWithPast):     r"""     past_...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nMultimodalEmbedder`

Occurrences: 7

Context: ...enizer vocab index for the token ids embedded by `Gemma3nMultimodalEmbedder` and the             0-indexed `Gemma3nMultimodal...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nPreTrainedModel`

Occurrences: 2

Context: ...lf_attn_weights,)          return outputs   class Gemma3nPreTrainedModel(Gemma2PreTrainedModel):     config: Gemma3nConfig...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nRMSNorm`

Occurrences: 17

Context: ...tates: Optional[torch.FloatTensor] = None   class Gemma3nRMSNorm(Gemma3RMSNorm):     def __init__(self, dim: int, ...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextAltUp`

Occurrences: 3

Context: ...urn nn.functional.relu(inputs - cutoff_x)   class Gemma3nTextAltUp(nn.Module):     """Alternating Updates (AltUp)   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextAttention`

Occurrences: 2

Context: ...return (x * cos) + (rotate_half(x) * sin)   class Gemma3nTextAttention(Gemma3Attention):     def __init__(self, config: ...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextConfig`

Occurrences: 23

Context: ...g   logger = logging.get_logger(__name__)   class Gemma3nTextConfig(Gemma2Config, PreTrainedConfig):     r"""     Thi...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextDecoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Gemma3nTextDecoderLayer(Gemma3DecoderLayer):     def __init__(self, confi...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextLaurelBlock`

Occurrences: 2

Context: ...(Gemma3TextScaledWordEmbedding):     pass   class Gemma3nTextLaurelBlock(nn.Module):     """Learned Augmented Residual Lay...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextMLP`

Occurrences: 2

Context: ...dden_states + normed_laurel_hidden_states   class Gemma3nTextMLP(Gemma2MLP):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextModel`

Occurrences: 8

Context: ...iguration class to store the configuration of a [`Gemma3nTextModel`]. It is used to instantiate an     Gemma3nTextMo...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nTextScaledWordEmbedding`

Occurrences: 2

Context: ...current_mask   # ==== Language Model ====   class Gemma3nTextScaledWordEmbedding(Gemma3TextScaledWordEmbedding):     pass   class ...

[View in documentation](modular_gemma3n.py_docs.md)

### `Gemma3nVisionConfig`

Occurrences: 13

Context: ..._conv_stride_size = sscp_conv_stride_size   class Gemma3nVisionConfig(TimmWrapperConfig):     r"""     This is the conf...

[View in documentation](modular_gemma3n.py_docs.md)

### `GroupNormalization`

Occurrences: 1

Context: ...imension).     This behavior is similar to JAX's `GroupNormalization` with `num_groups=1`     and `cumulative=True`.  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `HeadDim`

Occurrences: 4

Context: ...        # Output of self.attn is [B, T, NumHeads, HeadDim]         audio_encodings_attn_out = self.attn(aud...

[View in documentation](modular_gemma3n.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_gemma3n.py_docs.md)

### `Image`

Occurrences: 5

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modular_gemma3n.py_docs.md)

### `LongTensor`

Occurrences: 22

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_gemma3n.py_docs.md)

### `MatFormer`

Occurrences: 1

Context: ...            Dimension of the MLP representations. MatFormer configurations may wish to provide a sequence of ...

[View in documentation](modular_gemma3n.py_docs.md)

### `MobileNet`

Occurrences: 1

Context: ...nfig, Gemma3nTextConfig      >>> # Initializing a MobileNet vision config, which is loaded from TIMM     >>> ...

[View in documentation](modular_gemma3n.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...onvProjection(config)         self.conformer = nn.ModuleList(             [Gemma3nAudioConformerBlock(config) ...

[View in documentation](modular_gemma3n.py_docs.md)

### `NumHeads`

Occurrences: 4

Context: ...ncodings)         # Output of self.attn is [B, T, NumHeads, HeadDim]         audio_encodings_attn_out = self...

[View in documentation](modular_gemma3n.py_docs.md)

### `PaliGemma`

Occurrences: 1

Context: ...or("Do not inherit create_masks_for_generate from PaliGemma")   __all__ = [     "Gemma3nAudioConfig",     "Ge...

[View in documentation](modular_gemma3n.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 2

Context: ...import (     PaliGemmaCausalLMOutputWithPast,     PaliGemmaForConditionalGeneration,     PaliGemmaModel,     PaligemmaModelOutputWith...

[View in documentation](modular_gemma3n.py_docs.md)

### `PaliGemmaModel`

Occurrences: 2

Context: ...hPast,     PaliGemmaForConditionalGeneration,     PaliGemmaModel,     PaligemmaModelOutputWithPast, ) from ..timm_...

[View in documentation](modular_gemma3n.py_docs.md)

### `PaligemmaModelOutputWithPast`

Occurrences: 2

Context: ...ForConditionalGeneration,     PaliGemmaModel,     PaligemmaModelOutputWithPast, ) from ..timm_wrapper.configuration_timm_wrapper...

[View in documentation](modular_gemma3n.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_gemma3n.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_gemma3n.py_docs.md)

### `PrefixTuning`

Occurrences: 1

Context: ... attn mask in case it is longer, which happens in PrefixTuning with peft                 shift_attention_mask = ...

[View in documentation](modular_gemma3n.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ey_context_size + 1) - max_span_plus_1          # PyTorch F.pad expects (pad_left, pad_right, pad_top, pad_...

[View in documentation](modular_gemma3n.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_gemma3n.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modular_gemma3n.py_docs.md)

### `SubSampleConvProjection`

Occurrences: 1

Context: ...odule):     """A single convolution block for the SubSampleConvProjection.      This block consists of a 2D convolution, fo...

[View in documentation](modular_gemma3n.py_docs.md)

### `TIMM`

Occurrences: 1

Context: ...g a MobileNet vision config, which is loaded from TIMM     >>> vision_config = Gemma3nVisionConfig()    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `TimmWrapper`

Occurrences: 7

Context: ... to store the configuration for a timm backbone [`TimmWrapper`]. It is used to     instantiate an timm model mo...

[View in documentation](modular_gemma3n.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 2

Context: ... ..timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_gemma3n.py_docs.md)

### `TransformedDistribution`

Occurrences: 1

Context: ...html#torch.distributions.transformed_distribution.TransformedDistribution.icdf         normal_dist = torch.distributions.no...

[View in documentation](modular_gemma3n.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_gemma3n.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_gemma3n.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...te_size)) != num_hidden_layers:             raise ValueError(                 "intermediate_size must have an ...

[View in documentation](modular_gemma3n.py_docs.md)

### `__init__`

Occurrences: 46

Context: ...    """      model_type = "gemma3n_text"      def __init__(         self,         vocab_size: int = 262_400,...

[View in documentation](modular_gemma3n.py_docs.md)

### `_convert_to_block`

Occurrences: 2

Context: ...left, x, right], dim=1)         return x      def _convert_to_block(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modular_gemma3n.py_docs.md)

### `_extract_block_context`

Occurrences: 6

Context: ...ontiguous()         return hidden_states      def _extract_block_context(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modular_gemma3n.py_docs.md)

### `_gaussian_topk`

Occurrences: 2

Context: ...tion_sparsity > 0.0:             gate_proj = self._gaussian_topk(gate_proj)         activations = self.act_fn(gate...

[View in documentation](modular_gemma3n.py_docs.md)

### `_get_timing_signal_1d_pos`

Occurrences: 2

Context: ...             persistent=False,         )      def _get_timing_signal_1d_pos(self, position: torch.Tensor, dtype: torch.dtype)...

[View in documentation](modular_gemma3n.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...nTextDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_gemma3n.py_docs.md)

### `_norm`

Occurrences: 2

Context: ...t", torch.tensor(1.0), persistent=False)      def _norm(self, x):         return x / torch.sqrt(x.pow(2)....

[View in documentation](modular_gemma3n.py_docs.md)

### `_pad_dim1`

Occurrences: 5

Context: ...             persistent=False,         )      def _pad_dim1(self, x: torch.Tensor, pad_left: int, pad_right: ...

[View in documentation](modular_gemma3n.py_docs.md)

### `_relative_shift`

Occurrences: 2

Context: ...        return timing_signal.type(dtype)      def _relative_shift(         self,         term_bd_before_shift: torc...

[View in documentation](modular_gemma3n.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ...ussian_topk(gate_proj)         activations = self.act_fn(gate_proj)         up_proj = self.up_proj(hidden_...

[View in documentation](modular_gemma3n.py_docs.md)

### `activation_sparsity`

Occurrences: 3

Context: ... config.intermediate_size[layer_idx]         self.activation_sparsity = config.activation_sparsity_pattern[layer_idx]  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `activation_sparsity_pattern`

Occurrences: 9

Context: ... in the Learned Augmented Residual Layer.         activation_sparsity_pattern (Sequence[float], *optional*):             The sp...

[View in documentation](modular_gemma3n.py_docs.md)

### `active_prediction`

Occurrences: 3

Context: ...tions = self.altup.predict(hidden_states)         active_prediction = predictions[self.config.altup_active_idx]      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `active_prediction_normed`

Occurrences: 3

Context: ...redictions[self.config.altup_active_idx]          active_prediction_normed = self.input_layernorm(active_prediction)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...     ...     return_tensors="pt",         ...     add_generation_prompt=True         ... )         >>> # Generate        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `all_coefs`

Occurrences: 7

Context: ...d so that mulmat gives the correct result         all_coefs: torch.Tensor = (             self.prediction_coe...

[View in documentation](modular_gemma3n.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...ds, layer_type)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_gemma3n.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_active_idx`

Occurrences: 9

Context: ... applying tanh softcapping on the logits.         altup_active_idx (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_coef_clip`

Occurrences: 10

Context: ...compute additional predictions or correct         altup_coef_clip (`float`, *optional*, defaults to 120.0):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_correct_scale`

Occurrences: 5

Context: ...diction or correction coefficient weight.         altup_correct_scale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_num_inputs`

Occurrences: 18

Context: ...rrected prediction at `altup_active_idx`.         altup_num_inputs (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_proj`

Occurrences: 3

Context: ...e(1, self.config.altup_num_inputs):             # altup_proj adapted from jax.numpy.einsum("btp,pd->btd", ...)...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_projections`

Occurrences: 2

Context: ...dden_size, eps=config.rms_norm_eps)          self.altup_projections = nn.ModuleList(             [nn.Linear(self.hidd...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_unemb_proj`

Occurrences: 2

Context: ... jax.numpy.einsum("btp,pd->btd", ...)             altup_unemb_proj: torch.Tensor = self.altup_unembed_projections[i ...

[View in documentation](modular_gemma3n.py_docs.md)

### `altup_unembed_projections`

Occurrences: 3

Context: ...config.altup_num_inputs)]         )          self.altup_unembed_projections = nn.ModuleList(             [nn.Linear(self.hidd...

[View in documentation](modular_gemma3n.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages,         ...     tokeni...

[View in documentation](modular_gemma3n.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...."""         return self.forward(corrected)   def apply_rotary_pos_emb(     x: torch.Tensor,     cos: torch.Tensor,     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_gemma3n.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...lf.layer_idx] = key_states, value_states          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_gemma3n.py_docs.md)

### `attention_logits_soft_cap`

Occurrences: 2

Context: ...fig.conf_attention_context_left - 1)         self.attention_logits_soft_cap = self.config.conf_attention_logit_cap         se...

[View in documentation](modular_gemma3n.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...position_embeddings: torch.Tensor = None,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_gemma3n.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...  causal_mask = causal_mask_mapping[decoder_layer.attention_type]             per_layer_input = per_layer_inputs[:...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_ffw`

Occurrences: 2

Context: ...lf.pre_feedforward_layernorm(attn_laurel)         attn_ffw = self.mlp(attn_norm)         attn_ffw_norm = sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_ffw_laurel_gated`

Occurrences: 2

Context: ...self.post_feedforward_layernorm(attn_ffw)         attn_ffw_laurel_gated = attn_laurel + attn_ffw_norm         corrected_p...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_ffw_norm`

Occurrences: 2

Context: ...l)         attn_ffw = self.mlp(attn_norm)         attn_ffw_norm = self.post_feedforward_layernorm(attn_ffw)      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_gated`

Occurrences: 2

Context: ...tn = self.post_attention_layernorm(attn)          attn_gated = active_prediction + attn         attn_laurel = ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_laurel`

Occurrences: 3

Context: ...    attn_gated = active_prediction + attn         attn_laurel = (attn_gated + laurel_output) / math.sqrt(2)    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 1

Context: ...x)         self.is_causal = True         del self.attn_logit_softcapping         self.scaling = 1.0         self.v_norm = ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_norm`

Occurrences: 2

Context: ...tn_gated + laurel_output) / math.sqrt(2)          attn_norm = self.pre_feedforward_layernorm(attn_laurel)    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_gemma3n.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_batch_size`

Occurrences: 2

Context: ... audio_padding_embs, audio_features)              audio_batch_size, audio_seq_len, audio_embed_dim = audio_features....

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_config`

Occurrences: 16

Context: ...            Custom vision config or dict.         audio_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_embed_dim`

Occurrences: 2

Context: ...es)              audio_batch_size, audio_seq_len, audio_embed_dim = audio_features.shape             extra_padding_...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_embeds`

Occurrences: 2

Context: ...io_token_id).to(inputs_embeds.device)             audio_embeds = self.embed_audio(input_ids=audio_input_ids)    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings`

Occurrences: 78

Context: ...elf.activation = nn.ReLU()      def forward(self, audio_encodings: torch.Tensor) -> torch.Tensor:         # Input a...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_attn_out`

Occurrences: 3

Context: ...of self.attn is [B, T, NumHeads, HeadDim]         audio_encodings_attn_out = self.attn(audio_encodings_norm, audio_mel_mask)...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_conv`

Occurrences: 2

Context: ..., k_h=3, pad_T=(0,2) -> T_padded = T_in+2         audio_encodings_conv = self.conv(audio_encodings_padded)         # Exp...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_for_lconv_input`

Occurrences: 2

Context: ...lconv = ~audio_mel_mask  # True for valid         audio_encodings_for_lconv_input = audio_encodings * validity_mask_for_lconv.unsqu...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_input_to_attn`

Occurrences: 2

Context: ..._mask: torch.BoolTensor) -> torch.Tensor:         audio_encodings_input_to_attn = audio_encodings         audio_encodings = torch...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_norm`

Occurrences: 2

Context: ...radient_clipping, self.gradient_clipping)         audio_encodings_norm = self.pre_attn_norm(audio_encodings)         # O...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_normed`

Occurrences: 2

Context: ... permute back to [B, C_out, T_out, F_out]         audio_encodings_normed = x_normed.permute(0, 3, 1, 2).contiguous()      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_padded`

Occurrences: 2

Context: ... applies to last two dims: F_in then T_in         audio_encodings_padded = F.pad(audio_encodings, self.manual_padding, mod...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_permuted`

Occurrences: 2

Context: ...ermute for Conv1d: [B, T, D] -> [B, D, T]         audio_encodings_permuted = audio_encodings.permute(0, 2, 1)         # Appl...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_permuted_padded`

Occurrences: 2

Context: ... 1)         # Apply manual causal padding         audio_encodings_permuted_padded = F.pad(audio_encodings_permuted, (self.causal_pa...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_reshaped`

Occurrences: 4

Context: ...tch, Channels=1, Height=Time, Width=F_in)         audio_encodings_reshaped = audio_encodings.unsqueeze(1)         x = self.c...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_encodings_residual`

Occurrences: 2

Context: ...encodings: torch.Tensor) -> torch.Tensor:         audio_encodings_residual = audio_encodings  # Save for residual connection...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_features`

Occurrences: 19

Context: ...ures: Optional[torch.FloatTensor] = None,         audio_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_hidden_states`

Occurrences: 9

Context: ...r and after projecting the last hidden state.     audio_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_input_ids`

Occurrences: 2

Context: ...set + self.embed_audio.vocab_size - 1             audio_input_ids = torch.where(audio_mask, input_ids, dummy_audio_...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_length`

Occurrences: 1

Context: ...or`): Audio feature tensor of shape `(num_images, audio_length, embed_dim)`).         """         audio_outputs,...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_mask`

Occurrences: 7

Context: ... tokens (>= embed_audio.vocab_offset)             audio_mask = input_ids >= self.embed_audio.vocab_offset     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_mel`

Occurrences: 4

Context: ...onfig: Gemma3nAudioConfig      main_input_name = "audio_mel"     input_modalities = "audio"      def __init__...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_mel_mask`

Occurrences: 15

Context: ... def forward(self, audio_encodings: torch.Tensor, audio_mel_mask: torch.BoolTensor) -> torch.Tensor:         audio...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ..., audio_length, embed_dim)`).         """         audio_outputs, audio_mask = self.audio_tower(input_features, in...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_padding_embs`

Occurrences: 3

Context: ...h.long, device=audio_features.device)             audio_padding_embs = self.embed_audio(input_ids=audio_padding_toks) ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_padding_toks`

Occurrences: 2

Context: ... last token in the embed_audio vocab.             audio_padding_toks = torch.tensor([[self.vocab_size - 1]], dtype=tor...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_seq_len`

Occurrences: 2

Context: ...s, audio_features)              audio_batch_size, audio_seq_len, audio_embed_dim = audio_features.shape          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_soft_tokens_per_image`

Occurrences: 6

Context: ...             Custom audio config or dict.         audio_soft_tokens_per_image (`int`, *optional*, defaults to 188):            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_token_id`

Occurrences: 6

Context: ...dio token index to wrap the audio prompt.         audio_token_id (`int`, *optional*, defaults to 262273):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `audio_tower`

Occurrences: 4

Context: ...xt_config.vocab_size_per_layer_input         self.audio_tower = AutoModel.from_config(config.audio_config)     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modular_gemma3n.py_docs.md)

### `b_dim`

Occurrences: 2

Context: ...x.numpy.einsum("BNuwc,BucNH->BuwNH", ...)         b_dim, n_dim, u_dim, w_dim, c_dim = probabilities.shape...

[View in documentation](modular_gemma3n.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...n_mapping = {"model.language_model": "model"}     base_model_prefix = "model"   class Gemma3nMultimodalEmbedder(nn.Mo...

[View in documentation](modular_gemma3n.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...= model.generate(**inputs,)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_gemma3n.py_docs.md)

### `batch_size`

Occurrences: 35

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `block_size`

Occurrences: 7

Context: ...urns:             A tensor of [batch, num_blocks, block_size, ...], with necessary             paddings,      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `boa_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         boa_token_id (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `boi_token_id`

Occurrences: 4

Context: ...     The number of soft tokens per image.         boi_token_id (`int`, *optional*, defaults to 255999):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](modular_gemma3n.py_docs.md)

### `broadcast_shape`

Occurrences: 2

Context: ....functional.softplus(self.per_dim_scale)          broadcast_shape = (1, 1, 1, self.head_dim)         per_dim_scale_...

[View in documentation](modular_gemma3n.py_docs.md)

### `c_dim`

Occurrences: 3

Context: ...>BuwNH", ...)         b_dim, n_dim, u_dim, w_dim, c_dim = probabilities.shape         h_dim = value_block...

[View in documentation](modular_gemma3n.py_docs.md)

### `c_out`

Occurrences: 2

Context: ...nv_1 is [B, C_out_1, T_out_1, F_out_1]         b, c_out, t_out, f_out = x.shape         # Permute to [B, ...

[View in documentation](modular_gemma3n.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modular_gemma3n.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_gemma3n.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_gemma3n.py_docs.md)

### `calc_dtype`

Occurrences: 4

Context: ...ormed in float32 for numerical stability.         calc_dtype = torch.float32         x_calc = hidden_states.to...

[View in documentation](modular_gemma3n.py_docs.md)

### `calculated_block_padding`

Occurrences: 4

Context: ...t_size  # Start with original feature dim         calculated_block_padding = []         calculated_f_out_dims = []  # Tracki...

[View in documentation](modular_gemma3n.py_docs.md)

### `calculated_f_out_dims`

Occurrences: 4

Context: ...dim         calculated_block_padding = []         calculated_f_out_dims = []  # Tracking frequency dimension output sizes...

[View in documentation](modular_gemma3n.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from ..gemm...

[View in documentation](modular_gemma3n.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ll_hidden_states += (hidden_states,)              causal_mask = causal_mask_mapping[decoder_layer.attention_typ...

[View in documentation](modular_gemma3n.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_gemma3n.py_docs.md)

### `causal_padding`

Occurrences: 2

Context: ...elf.config.hidden_size, bias=False)          self.causal_padding = self.config.conf_conv_kernel_size - 1      def ...

[View in documentation](modular_gemma3n.py_docs.md)

### `chunk_size`

Occurrences: 13

Context: ... self.hidden_size // self.num_heads          self.chunk_size = self.config.conf_attention_chunk_size         s...

[View in documentation](modular_gemma3n.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Where is the cat standing?\nsn...

[View in documentation](modular_gemma3n.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable, Sequence from typing import Any,...

[View in documentation](modular_gemma3n.py_docs.md)

### `compute_router_modalities`

Occurrences: 3

Context: ...ig.hidden_size**-1.0), persistent=False)      def compute_router_modalities(self, x: torch.Tensor) -> torch.Tensor:         r...

[View in documentation](modular_gemma3n.py_docs.md)

### `condition_from_causality`

Occurrences: 2

Context: ...ndow.         # Expand to [1, 1, 1, W, C]         condition_from_causality = self.local_causal_valid_mask.unsqueeze(0).unsqu...

[View in documentation](modular_gemma3n.py_docs.md)

### `condition_from_input_validity`

Occurrences: 3

Context: ...cted_valid_mask_blocks to [B, 1, U, 1, C]         condition_from_input_validity = extracted_valid_mask_blocks.unsqueeze(1).unsque...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_attention_chunk_size`

Occurrences: 5

Context: ...tabilize extremely large gradient values.         conf_attention_chunk_size (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_attention_context_left`

Occurrences: 6

Context: ...f the             Universal Speech Model.         conf_attention_context_left (`int`, *optional*, defaults to 13):             ...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_attention_context_right`

Occurrences: 6

Context: ...f the             Universal Speech Model.         conf_attention_context_right (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_attention_logit_cap`

Occurrences: 5

Context: ...f the             Universal Speech Model.         conf_attention_logit_cap (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_conv_kernel_size`

Occurrences: 6

Context: ...f the             Universal Speech Model.         conf_conv_kernel_size (`int`, *optional*, defaults to 5):             C...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_num_attention_heads`

Occurrences: 6

Context: ...f the             Universal Speech Model.         conf_num_attention_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_num_hidden_layers`

Occurrences: 5

Context: ...f the             Universal Speech Model.         conf_num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_reduction_factor`

Occurrences: 7

Context: ...f the             Universal Speech Model.         conf_reduction_factor (`int`, *optional*, defaults to 4):             R...

[View in documentation](modular_gemma3n.py_docs.md)

### `conf_residual_weight`

Occurrences: 5

Context: ...f the             Universal Speech Model.         conf_residual_weight (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `configuration_timm_wrapper`

Occurrences: 1

Context: ...ligemmaModelOutputWithPast, ) from ..timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   logger = logging.get_l...

[View in documentation](modular_gemma3n.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_gemma3n.py_docs.md)

### `context_size`

Occurrences: 13

Context: ...self.config.conf_attention_logit_cap         self.context_size = self.chunk_size + self.max_past_horizon + self....

[View in documentation](modular_gemma3n.py_docs.md)

### `context_vectors`

Occurrences: 7

Context: ....float32).to(dtype=value_blocks.dtype)          # context_vectors is adapted from jax.numpy.einsum("BNuwc,BucNH->Bu...

[View in documentation](modular_gemma3n.py_docs.md)

### `conv_0`

Occurrences: 3

Context: ..._for_block_input = f_out_after_conv          self.conv_0 = Gemma3nAudioSSCPConvBlock(             idx=0,  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `conv_1`

Occurrences: 3

Context: ...lculated_block_padding[0],         )         self.conv_1 = Gemma3nAudioSSCPConvBlock(             idx=1,  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `conv_norm`

Occurrences: 2

Context: ...radient_clipping), persistent=False)         self.conv_norm = Gemma3nRMSNorm(self.config.hidden_size, eps=sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `correct`

Occurrences: 5

Context: ...hich AltUp will compute additional predictions or correct         altup_coef_clip (`float`, *optional*, def...

[View in documentation](modular_gemma3n.py_docs.md)

### `correct_output_scale`

Occurrences: 6

Context: ...to `True`):             If True, apply the `AltUp.correct_output_scale` to the corrected prediction at `altup_active_idx...

[View in documentation](modular_gemma3n.py_docs.md)

### `corrected_predictions`

Occurrences: 4

Context: ...aurel_gated = attn_laurel + attn_ffw_norm         corrected_predictions = self.altup.correct(predictions, attn_ffw_laurel...

[View in documentation](modular_gemma3n.py_docs.md)

### `correction_coefs`

Occurrences: 3

Context: ...orch.zeros(self.config.hidden_size))         self.correction_coefs = nn.Linear(self.config.altup_num_inputs, self.co...

[View in documentation](modular_gemma3n.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_gemma3n.py_docs.md)

### `create_masks_for_generate`

Occurrences: 2

Context: ...atures_mask          return model_inputs      def create_masks_for_generate(self, **super_kwargs):         raise AttributeErr...

[View in documentation](modular_gemma3n.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_gemma3n.py_docs.md)

### `cum_count_elements`

Occurrences: 2

Context: ...lative count of valid elements over time.         cum_count_elements = torch.cumsum(elements_in_group_at_t, dim=1)    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `cum_mean`

Occurrences: 5

Context: ..., min=1.0)          # 5. Cumulative mean.         cum_mean = cum_sum_values / safe_cum_count_elements       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `cum_sum_sq_diff`

Occurrences: 2

Context: ...ive sum of squared differences over time.         cum_sum_sq_diff = torch.cumsum(sum_sq_diff_at_t, dim=1)          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `cum_sum_values`

Occurrences: 2

Context: ... # 2. Cumulative sum of values over time.         cum_sum_values = torch.cumsum(sum_values_at_t, dim=1)          #...

[View in documentation](modular_gemma3n.py_docs.md)

### `cum_variance`

Occurrences: 2

Context: ...dim=1)          # 8. Cumulative variance.         cum_variance = cum_sum_sq_diff / safe_cum_count_elements      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `current`

Occurrences: 2

Context: ...       # or dim 1 (time for [B,T]).         # The current pad_right calculation matches the JAX effective p...

[View in documentation](modular_gemma3n.py_docs.md)

### `current_f_for_block_input`

Occurrences: 3

Context: ....__init__()         self.config = config          current_f_for_block_input = config.input_feat_size  # Start with original f...

[View in documentation](modular_gemma3n.py_docs.md)

### `current_hidden_state`

Occurrences: 10

Context: ...p_projections[i - 1](hidden_states_0)             current_hidden_state = altup_proj.to(dtype=hidden_states_0.dtype, devi...

[View in documentation](modular_gemma3n.py_docs.md)

### `current_mask`

Occurrences: 6

Context: ...          indices = indices.unsqueeze(0)          current_mask = torch.gather(audio_mel_mask, 1, indices)  # [B,...

[View in documentation](modular_gemma3n.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...s_(module.correct_output_scale)   @auto_docstring(custom_intro="The base Gemma 3n language model without a langu...

[View in documentation](modular_gemma3n.py_docs.md)

### `cutoff_x`

Occurrences: 2

Context: ...ts, dim=-1, keepdim=True, unbiased=False)         cutoff_x = inputs_mean + inputs_std * std_multiplier      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `decoder_layer`

Occurrences: 5

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_gemma3n.py_docs.md)

### `dilation_w`

Occurrences: 1

Context: ...in_padded - kernel_w) // stride_w + 1  # Assuming dilation_w = 1             calculated_f_out_dims.append(f_ou...

[View in documentation](modular_gemma3n.py_docs.md)

### `do_pooling`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         do_pooling (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...    up_proj = self.up_proj(hidden_states)         down_proj = self.down_proj(activations * up_proj)         r...

[View in documentation](modular_gemma3n.py_docs.md)

### `dummy_audio_token_id`

Occurrences: 2

Context: ..._ids >= self.embed_audio.vocab_offset             dummy_audio_token_id = self.embed_audio.vocab_offset + self.embed_audi...

[View in documentation](modular_gemma3n.py_docs.md)

### `dummy_vision_token_id`

Occurrences: 2

Context: ...mbed_audio.vocab_offset             )             dummy_vision_token_id = self.embed_vision.vocab_offset + self.embed_vis...

[View in documentation](modular_gemma3n.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...t (     Gemma2MLP,     Gemma2PreTrainedModel,     eager_attention_forward,     rotate_half, ) from ..gemma3.modeling_gemma3...

[View in documentation](modular_gemma3n.py_docs.md)

### `elements_in_group_at_t`

Occurrences: 2

Context: ... of all features at a given Batch, Time).         elements_in_group_at_t = torch.sum(mask_calc, dim=self.reduction_axes, k...

[View in documentation](modular_gemma3n.py_docs.md)

### `emb_norm`

Occurrences: 3

Context: ...        if inputs_embeds is not None:             emb_norm = self.soft_embedding_norm(inputs_embeds)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `emb_norm_proj`

Occurrences: 2

Context: ...orm = self.hard_embedding_norm(hard_emb)          emb_norm_proj = self.embedding_projection(emb_norm)         ret...

[View in documentation](modular_gemma3n.py_docs.md)

### `embed_audio`

Occurrences: 11

Context: ...g.vision_config, config.text_config)         self.embed_audio = Gemma3nMultimodalEmbedder(config.audio_config, ...

[View in documentation](modular_gemma3n.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_outputs = self.vis...

[View in documentation](modular_gemma3n.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ..._input,             self.padding_idx,             embed_scale=config.hidden_size_per_layer_input**0.5,         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ids is not None:             inputs_embeds = self.embed_tokens(input_ids)             per_layer_inputs = self.ge...

[View in documentation](modular_gemma3n.py_docs.md)

### `embed_tokens_per_layer`

Occurrences: 2

Context: ... config.hidden_size_per_layer_input          self.embed_tokens_per_layer = Gemma3nTextScaledWordEmbedding(             con...

[View in documentation](modular_gemma3n.py_docs.md)

### `embed_vision`

Occurrences: 8

Context: ...del.from_config(config.audio_config)         self.embed_vision = Gemma3nMultimodalEmbedder(config.vision_config,...

[View in documentation](modular_gemma3n.py_docs.md)

### `embedding_post_projection_norm`

Occurrences: 2

Context: ..., self.text_hidden_size, bias=False)         self.embedding_post_projection_norm = Gemma3nRMSNorm(self.text_hidden_size, eps=self....

[View in documentation](modular_gemma3n.py_docs.md)

### `embedding_projection`

Occurrences: 2

Context: ...ultimodal_hidden_size, eps=self.eps)         self.embedding_projection = nn.Linear(self.multimodal_hidden_size, self.tex...

[View in documentation](modular_gemma3n.py_docs.md)

### `eoa_token_id`

Occurrences: 4

Context: ...dio token index to wrap the audio prompt.         eoa_token_id (`int`, *optional*, defaults to 262272):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `eoi_token_id`

Occurrences: 4

Context: ...age token index to wrap the image prompt.         eoi_token_id (`int`, *optional*, defaults to 262144):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_gemma3n.py_docs.md)

### `epsilon_tensor`

Occurrences: 3

Context: ...states_0**2, dim=-1, keepdim=True) ** 0.5         epsilon_tensor = torch.tensor(1e-5)          temp_hidden_states ...

[View in documentation](modular_gemma3n.py_docs.md)

### `expand_as`

Occurrences: 4

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modular_gemma3n.py_docs.md)

### `expanded_audio_mask`

Occurrences: 2

Context: ...mbed_audio(input_ids=audio_input_ids)             expanded_audio_mask = audio_mask.unsqueeze(-1).expand_as(inputs_embed...

[View in documentation](modular_gemma3n.py_docs.md)

### `expanded_vision_mask`

Occurrences: 2

Context: ...ed_vision(input_ids=vision_input_ids)             expanded_vision_mask = vision_mask.unsqueeze(-1).expand_as(inputs_embe...

[View in documentation](modular_gemma3n.py_docs.md)

### `expected_input_suffix`

Occurrences: 3

Context: ...sor with the same shape as x.         """         expected_input_suffix = self.feature_dims + (self.num_channels,)       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `extra_padding_features`

Occurrences: 2

Context: ...soft_tokens_per_image - audio_seq_len             extra_padding_features = audio_padding_embs.expand(audio_batch_size, ext...

[View in documentation](modular_gemma3n.py_docs.md)

### `extra_padding_tokens`

Occurrences: 2

Context: ...udio_embed_dim = audio_features.shape             extra_padding_tokens = self.config.audio_soft_tokens_per_image - audio...

[View in documentation](modular_gemma3n.py_docs.md)

### `extracted_valid_mask_blocks`

Occurrences: 11

Context: .... Extract blocks from this validity mask.         extracted_valid_mask_blocks = self._extract_block_context(original_valid_mask...

[View in documentation](modular_gemma3n.py_docs.md)

### `f_in_padded`

Occurrences: 4

Context: ...ft, pad_F_right, pad_T_top, pad_T_bottom)         f_in_padded = input_freq_dim + self.manual_padding[0] + self....

[View in documentation](modular_gemma3n.py_docs.md)

### `f_out`

Occurrences: 2

Context: ...out_1, T_out_1, F_out_1]         b, c_out, t_out, f_out = x.shape         # Permute to [B, T_out_1, F_out...

[View in documentation](modular_gemma3n.py_docs.md)

### `f_out_after_conv`

Occurrences: 3

Context: ...lock_input + pad_f_left + pad_f_right             f_out_after_conv = (f_in_padded - kernel_w) // stride_w + 1  # Ass...

[View in documentation](modular_gemma3n.py_docs.md)

### `f_out_conv`

Occurrences: 3

Context: ...          # Calculate output frequency dimension (f_out_conv) after this convolution.         # input_freq_dim...

[View in documentation](modular_gemma3n.py_docs.md)

### `feature_dims`

Occurrences: 10

Context: ...ed     over all feature dimensions (specified by `feature_dims` and `num_channels`)     for elements marked as v...

[View in documentation](modular_gemma3n.py_docs.md)

### `ffw_layer_end`

Occurrences: 2

Context: ...dioConformerLightConv1d(self.config)         self.ffw_layer_end = Gemma3nAudioConformerFeedForward(self.config)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `ffw_layer_start`

Occurrences: 2

Context: ...it__()         self.config = config          self.ffw_layer_start = Gemma3nAudioConformerFeedForward(self.config)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `final_c_out`

Occurrences: 2

Context: ...ng=calculated_block_padding[1],         )         final_c_out = config.sscp_conv_channel_size[-1]         final...

[View in documentation](modular_gemma3n.py_docs.md)

### `final_condition`

Occurrences: 1

Context: ...       # 4. Combine the two conditions.         # final_condition will be True where a key is *both* originally val...

[View in documentation](modular_gemma3n.py_docs.md)

### `final_condition_for_where`

Occurrences: 3

Context: ....         # Broadcasts to [B, 1, U, W, C]         final_condition_for_where = torch.logical_and(             condition_from_i...

[View in documentation](modular_gemma3n.py_docs.md)

### `final_f_out`

Occurrences: 2

Context: ...c_out = config.sscp_conv_channel_size[-1]         final_f_out = calculated_f_out_dims[-1]  # Final frequency di...

[View in documentation](modular_gemma3n.py_docs.md)

### `final_logit_softcapping`

Occurrences: 8

Context: ...             be a "full_attention" layer.         final_logit_softcapping (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `final_output`

Occurrences: 2

Context: ...tions in the input result in zero output.         final_output = normalized_x * mask_calc          return final_...

[View in documentation](modular_gemma3n.py_docs.md)

### `first_kv_shared_layer_idx`

Occurrences: 3

Context: ...s=config.rms_norm_eps, with_scale=False)          first_kv_shared_layer_idx = self.config.num_hidden_layers - self.config.num...

[View in documentation](modular_gemma3n.py_docs.md)

### `first_prediction`

Occurrences: 14

Context: ...rect(predictions, attn_ffw_laurel_gated)          first_prediction = corrected_predictions[self.config.altup_active_...

[View in documentation](modular_gemma3n.py_docs.md)

### `flat_labels`

Occurrences: 2

Context: ..., self.config.text_config.vocab_size)             flat_labels = shift_labels.view(-1).to(shift_logits.device)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `flat_logits`

Occurrences: 2

Context: ...    loss_fct = nn.CrossEntropyLoss()              flat_logits = shift_logits.view(-1, self.config.text_config.v...

[View in documentation](modular_gemma3n.py_docs.md)

### `forward`

Occurrences: 23

Context: ...r of layer that share KV cache values. During the forward pass, the last `num_kv_shared_layers`            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `frame_len`

Occurrences: 7

Context: ...dim1(hidden_states, pad_left, pad_right)          frame_len = self.context_size         frame_step = self.chu...

[View in documentation](modular_gemma3n.py_docs.md)

### `frame_step`

Occurrences: 3

Context: ...t)          frame_len = self.context_size         frame_step = self.chunk_size          # Directly use unfold ...

[View in documentation](modular_gemma3n.py_docs.md)

### `from_config`

Occurrences: 1

Context: ..._layer_input         self.audio_tower = AutoModel.from_config(config.audio_config)         self.embed_vision = ...

[View in documentation](modular_gemma3n.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...      >>> model = Gemma3nForConditionalGeneration.from_pretrained("google/gemma3n2-3b-mix-224")         >>> process...

[View in documentation](modular_gemma3n.py_docs.md)

### `full_attention`

Occurrences: 6

Context: ...yer as either "sliding_attention" or             "full_attention". If not provided, `layer_types` will de inferred...

[View in documentation](modular_gemma3n.py_docs.md)

### `gate_proj`

Occurrences: 5

Context: ...en_states: torch.Tensor) -> torch.Tensor:         gate_proj = self.gate_proj(hidden_states)         if self.a...

[View in documentation](modular_gemma3n.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_gemma3n.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs,)         >>> processor...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...ne:             audio_features, audio_mask = self.get_audio_features(input_features, ~input_features_mask)            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...config.audio_config, config.text_config)      def get_image_features(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...       special_image_mask = inputs_embeds == self.get_input_embeddings()(                 torch.tensor(self.config.image...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...apper import TimmWrapperConfig   logger = logging.get_logger(__name__)   class Gemma3nTextConfig(Gemma2Config,...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_per_layer_inputs`

Occurrences: 3

Context: ...rt(torch.tensor(2.0)), persistent=False)      def get_per_layer_inputs(self, input_ids: torch.LongTensor) -> torch.Tenso...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...bed_vision(inputs_embeds=vision_outputs)      def get_placeholder_mask(         self,         input_ids: Optional[torch....

[View in documentation](modular_gemma3n.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...       if (final_logit_softcapping := self.config.get_text_config().final_logit_softcapping) is not None:          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... of input_ids or inputs_embeds")          if self.gradient_checkpointing and self.training and use_cache:             logg...

[View in documentation](modular_gemma3n.py_docs.md)

### `gradient_clipping`

Occurrences: 24

Context: ...lon used by the rms normalization layers.         gradient_clipping (`float`, *optional*, defaults to 10000000000.0):...

[View in documentation](modular_gemma3n.py_docs.md)

### `h_dim`

Occurrences: 3

Context: ...u_dim, w_dim, c_dim = probabilities.shape         h_dim = value_blocks.shape[-1]         prob_bun = proba...

[View in documentation](modular_gemma3n.py_docs.md)

### `hard_emb`

Occurrences: 2

Context: ...ing_norm(inputs_embeds)         else:             hard_emb = self.embedding(input_ids - self.vocab_offset)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `hard_embedding_norm`

Occurrences: 2

Context: ...b_size, self.multimodal_hidden_size)         self.hard_embedding_norm = Gemma3nRMSNorm(self.multimodal_hidden_size, eps...

[View in documentation](modular_gemma3n.py_docs.md)

### `head_dim`

Occurrences: 27

Context: ...d, will default to `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `hidden_activation`

Occurrences: 5

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_gemma3n.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.config.head_dim)       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `hidden_size`

Occurrences: 79

Context: ...ngs that augment the standard embeddings.         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_gemma3n.py_docs.md)

### `hidden_size_per_layer_input`

Occurrences: 16

Context: ... Dimension of the hidden representations.         hidden_size_per_layer_input (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `hidden_states`

Occurrences: 70

Context: ...        return x      def _convert_to_block(self, hidden_states: torch.Tensor) -> torch.Tensor:         """Turns ...

[View in documentation](modular_gemma3n.py_docs.md)

### `image_features`

Occurrences: 13

Context: ...o the input images.          Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modular_gemma3n.py_docs.md)

### `image_hidden_states`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_gemma3n.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_outputs...

[View in documentation](modular_gemma3n.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...age token index to wrap the image prompt.         image_token_id (`int`, *optional*, defaults to 262145):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...  self.manual_padding = manual_padding          # in_channels is 1 for the first block, or C_out from previous ...

[View in documentation](modular_gemma3n.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_gemma3n.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...) {expected_input_suffix}"             )          input_dtype = hidden_states.dtype         # Calculations are ...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_feat_size`

Occurrences: 6

Context: ...mma3nMultimodalEmbedder.embedding` table.         input_feat_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_features`

Occurrences: 14

Context: ...rch.FloatTensor] = None,  # vision inputs         input_features: Optional[torch.FloatTensor] = None,  # audio inp...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_features_mask`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         input_features_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_freq`

Occurrences: 1

Context: ...est configuration.             # If kernel/stride/input_freq for frequency changes, this might need re-evaluat...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_freq_dim`

Occurrences: 5

Context: ...ig: Gemma3nAudioConfig,         idx: int,         input_freq_dim: int,  # Changed from input_spatial_dim         m...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ...n placeholder             tokens when converting `input_ids` to embeddings in the `Gemma3nForConditionalGener...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...ive_idx]          active_prediction_normed = self.input_layernorm(active_prediction)         laurel_output = self.l...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...udioConfig      main_input_name = "audio_mel"     input_modalities = "audio"      def __init__(self, config: Gemma3n...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_proj_in_features`

Occurrences: 2

Context: ...ims[-1]  # Final frequency dimension         self.input_proj_in_features = final_c_out * final_f_out         self.input_pr...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_proj_linear`

Occurrences: 2

Context: ...features = final_c_out * final_f_out         self.input_proj_linear = nn.Linear(self.input_proj_in_features, self.con...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_gemma3n.py_docs.md)

### `input_spatial_dim`

Occurrences: 1

Context: ...int,         input_freq_dim: int,  # Changed from input_spatial_dim         manual_padding: tuple[int, int, int, int]...

[View in documentation](modular_gemma3n.py_docs.md)

### `inputs_embeds`

Occurrences: 66

Context: ...f project_per_layer_inputs(         self,         inputs_embeds: torch.Tensor,         per_layer_inputs: Optional...

[View in documentation](modular_gemma3n.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Gemma3nTextModel`]        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `inputs_mean`

Occurrences: 2

Context: ...plier = std_multiplier.type(inputs.dtype)         inputs_mean = torch.mean(inputs, dim=-1, keepdim=True)       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `inputs_std`

Occurrences: 2

Context: ... torch.mean(inputs, dim=-1, keepdim=True)         inputs_std = torch.std(inputs, dim=-1, keepdim=True, unbiase...

[View in documentation](modular_gemma3n.py_docs.md)

### `intermediate_size`

Occurrences: 14

Context: ...epresentations for per-layer emebeddings.         intermediate_size (`int` or `Sequence[int]`, *optional*, defaults t...

[View in documentation](modular_gemma3n.py_docs.md)

### `intsize_len`

Occurrences: 2

Context: ...  if isinstance(intermediate_size, Sequence) and (intsize_len := len(intermediate_size)) != num_hidden_layers: ...

[View in documentation](modular_gemma3n.py_docs.md)

### `inv_timescales`

Occurrences: 4

Context: ..._timescale)) / max(num_timescales - 1, 1)         inv_timescales = min_timescale * torch.exp(torch.arange(num_time...

[View in documentation](modular_gemma3n.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.is_causal = True         del self.attn_logit_softcapping   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_gemma3n.py_docs.md)

### `is_kv_shared_layer`

Occurrences: 4

Context: ...s - self.config.num_kv_shared_layers         self.is_kv_shared_layer = layer_idx >= first_kv_shared_layer_idx > 0     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `jax.numpy.einsum`

Occurrences: 7

Context: ...lTensor) -> torch.Tensor:         # sl.Dense uses jax.numpy.einsum("...a,abcd->...bcd") and jax.numpy.select()      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `jax.scipy.stats.norm.ppf`

Occurrences: 2

Context: ...# normal_dist and std_multiplier are adapted from jax.scipy.stats.norm.ppf().         #         # References:         #   * ...

[View in documentation](modular_gemma3n.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ....view(hidden_shape)             key_states = self.k_norm(key_states)             key_states = apply_rotary...

[View in documentation](modular_gemma3n.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...m_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modular_gemma3n.py_docs.md)

### `kernel_h`

Occurrences: 4

Context: ...= self.config.sscp_conv_channel_size[idx]         kernel_h, kernel_w = self.config.sscp_conv_kernel_size[idx...

[View in documentation](modular_gemma3n.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...           out_channels=out_channels,             kernel_size=(                 kernel_h,                 kerne...

[View in documentation](modular_gemma3n.py_docs.md)

### `kernel_w`

Occurrences: 5

Context: ...fig.sscp_conv_channel_size[idx]         kernel_h, kernel_w = self.config.sscp_conv_kernel_size[idx]         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `key_blocks`

Occurrences: 2

Context: ...ks = self._convert_to_block(query_states)         key_blocks = self._extract_block_context(key_states)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `key_context_size`

Occurrences: 11

Context: ...ocks: int,         query_block_size: int,         key_context_size: int,         max_span_plus_1: int,     ) -> torc...

[View in documentation](modular_gemma3n.py_docs.md)

### `key_states`

Occurrences: 16

Context: ...n_states).reshape(qkv_shape).contiguous()         key_states = self.k_proj(hidden_states).reshape(qkv_shape).c...

[View in documentation](modular_gemma3n.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_gemma3n.py_docs.md)

### `keys_p_t`

Occurrences: 2

Context: ...permute(0, 3, 1, 2, 4)  # [B, N, U, W, H]         keys_p_t = keys.permute(0, 3, 1, 4, 2)  # [B, N, U, H, C] ...

[View in documentation](modular_gemma3n.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modular_gemma3n.py_docs.md)

### `kv_shared_layer_index`

Occurrences: 3

Context: ... same type before sharing starts             self.kv_shared_layer_index = len(prev_layers) - 1 - prev_layers[::-1].index(...

[View in documentation](modular_gemma3n.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...LM):     _checkpoint_conversion_mapping = {"model.language_model": "model"}     base_model_prefix = "model"   clas...

[View in documentation](modular_gemma3n.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...alse`):             Whether to do pooling for the last_hidden_state in `TimmWrapper` or not.         architecture (`s...

[View in documentation](modular_gemma3n.py_docs.md)

### `laurel_hidden_states`

Occurrences: 4

Context: ...en_states: torch.Tensor) -> torch.Tensor:         laurel_hidden_states: torch.Tensor = self.linear_left(hidden_states)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `laurel_output`

Occurrences: 2

Context: ...= self.input_layernorm(active_prediction)         laurel_output = self.laurel(active_prediction_normed)          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `laurel_rank`

Occurrences: 6

Context: ...ttern size (see `layer_types` parameter).         laurel_rank (int, *optional*, defaults to 64):             Th...

[View in documentation](modular_gemma3n.py_docs.md)

### `layer_idx`

Occurrences: 19

Context: ...    def __init__(self, config: Gemma3nTextConfig, layer_idx: int = 0):         super().__init__(config)      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ts[:, :, decoder_layer.layer_idx, :]              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...ize]         position_embeddings = {}         for layer_type in self.config.layer_types:             position_...

[View in documentation](modular_gemma3n.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_gemma3n.py_docs.md)

### `layer_types`

Occurrences: 15

Context: ...ng window used by local attention layers.         layer_types (`Optional`, *optional*):             A sequence ...

[View in documentation](modular_gemma3n.py_docs.md)

### `left_context`

Occurrences: 3

Context: ...gs,             where context_size = block_size + left_context + right_context,             and output[:, i, ......

[View in documentation](modular_gemma3n.py_docs.md)

### `len_asp`

Occurrences: 2

Context: ...m_hidden_layers - num_sparse_layers)          if (len_asp := len(activation_sparsity_pattern)) != num_hidde...

[View in documentation](modular_gemma3n.py_docs.md)

### `linear_end`

Occurrences: 2

Context: ..._size, eps=self.config.rms_norm_eps)         self.linear_end = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modular_gemma3n.py_docs.md)

### `linear_left`

Occurrences: 2

Context: ...it__()         self.config = config          self.linear_left = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modular_gemma3n.py_docs.md)

### `linear_right`

Occurrences: 2

Context: ...self.config.laurel_rank, bias=False)         self.linear_right = nn.Linear(self.config.laurel_rank, self.config....

[View in documentation](modular_gemma3n.py_docs.md)

### `linear_start`

Occurrences: 2

Context: ..._size, eps=self.config.rms_norm_eps)         self.linear_start = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modular_gemma3n.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])         if (f...

[View in documentation](modular_gemma3n.py_docs.md)

### `lm_kwargs`

Occurrences: 4

Context: ...t_hidden_states: Optional[bool] = None,         **lm_kwargs,     ) -> Gemma3nCausalLMOutputWithPast:         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `local_causal_valid_mask`

Occurrences: 7

Context: ...izon + self.max_future_horizon,         )         local_causal_valid_mask = torch.ones((self.chunk_size, self.context_size)...

[View in documentation](modular_gemma3n.py_docs.md)

### `log_timescale_increment`

Occurrences: 2

Context: ...      num_timescales = self.channels // 2         log_timescale_increment = math.log(float(max_timescale) / float(min_times...

[View in documentation](modular_gemma3n.py_docs.md)

### `logical_and`

Occurrences: 3

Context: ..., W, C]         final_condition_for_where = torch.logical_and(             condition_from_input_validity,      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...put_hidden_states: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modular_gemma3n.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()              flat_logits ...

[View in documentation](modular_gemma3n.py_docs.md)

### `lower_causal_mask`

Occurrences: 2

Context: ...s_0).clone().detach(), persistent=False)          lower_causal_mask = torch.tril(             torch.ones((self.contex...

[View in documentation](modular_gemma3n.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ure.     """      config: Gemma3nAudioConfig      main_input_name = "audio_mel"     input_modalities = "audio"     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `manual_padding`

Occurrences: 10

Context: ...m: int,  # Changed from input_spatial_dim         manual_padding: tuple[int, int, int, int] = (0, 0, 0, 0),     ):...

[View in documentation](modular_gemma3n.py_docs.md)

### `manual_padding_tuple`

Occurrences: 2

Context: ...left = 1             pad_f_right = 1              manual_padding_tuple = (                 pad_f_left,                 p...

[View in documentation](modular_gemma3n.py_docs.md)

### `mask_calc`

Occurrences: 7

Context: ..._dtype)          # Prepare a broadcastable mask (`mask_calc`).         # If no mask is provided, treat all el...

[View in documentation](modular_gemma3n.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...actor]          audio_encodings = audio_encodings.masked_fill(current_mask.unsqueeze(-1), 0.0)         return a...

[View in documentation](modular_gemma3n.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          # Me...

[View in documentation](modular_gemma3n.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_gemma3n.py_docs.md)

### `math`

Occurrences: 3

Context: ...sions and # limitations under the License. import math from collections.abc import Callable, Sequence fr...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_backward`

Occurrences: 2

Context: ...im = self.channels // self.num_heads         self.max_backward = max(0, self.config.conf_attention_context_left ...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_forward`

Occurrences: 2

Context: ...fig.conf_attention_context_left - 1)         self.max_forward = self.config.conf_attention_context_right       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_future_horizon`

Occurrences: 4

Context: ...elf.config.conf_attention_chunk_size         self.max_future_horizon = self.config.conf_attention_context_right       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_past_horizon`

Occurrences: 4

Context: ....config.conf_attention_context_right         self.max_past_horizon = max(0, self.config.conf_attention_context_left ...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...`"gelu"`             activation function.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_span`

Occurrences: 2

Context: ... (key_context_size)         # F_span = L + R + 1 (max_span + 1)          batch_size, num_query_blocks, query...

[View in documentation](modular_gemma3n.py_docs.md)

### `max_timescale`

Occurrences: 2

Context: ... bias=False)          min_timescale = 1.0         max_timescale = 1.0e4         num_timescales = self.channels //...

[View in documentation](modular_gemma3n.py_docs.md)

### `mel_bins`

Occurrences: 1

Context: ...e [batch, num_frames, num_channels,               mel_bins].          Returns:             audio_encodings: ...

[View in documentation](modular_gemma3n.py_docs.md)

### `min_timescale`

Occurrences: 3

Context: ...f.num_heads * self.head_dim, bias=False)          min_timescale = 1.0         max_timescale = 1.0e4         num_t...

[View in documentation](modular_gemma3n.py_docs.md)

### `modality_router`

Occurrences: 2

Context: ...fig.altup_num_inputs**2, bias=False)         self.modality_router = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modular_gemma3n.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...144,         rms_norm_eps: float = 1e-06,         model_args: Optional[dict] = None,         **kwargs,     ): ...

[View in documentation](modular_gemma3n.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...position_ids` and `pixel_values` handling         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...configuration = model.config     ```     """      model_type = "gemma3n_text"      def __init__(         self,...

[View in documentation](modular_gemma3n.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_gemma3n.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_gemma3n.py_docs.md)

### `modeling_paligemma`

Occurrences: 1

Context: ...Gemma3TextScaledWordEmbedding, ) from ..paligemma.modeling_paligemma import (     PaliGemmaCausalLMOutputWithPast,    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_gemma3n.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_gemma3n.py_docs.md)

### `multi_modal_projector`

Occurrences: 3

Context: ...        super().__init__(config)         del self.multi_modal_projector  # Replaced by Gemma3nVisionEmbedder         del ...

[View in documentation](modular_gemma3n.py_docs.md)

### `multimodal_config`

Occurrences: 5

Context: ...pace."""      def __init__(         self,         multimodal_config: Union[Gemma3nAudioConfig, Gemma3nVisionConfig], ...

[View in documentation](modular_gemma3n.py_docs.md)

### `multimodal_hidden_size`

Occurrences: 5

Context: ...,     ):         super().__init__()          self.multimodal_hidden_size = multimodal_config.hidden_size         self.eps ...

[View in documentation](modular_gemma3n.py_docs.md)

### `n_audio_tokens`

Occurrences: 2

Context: ... image_features.shape[1]}"             )          n_audio_tokens = special_audio_mask.sum()         special_audio_...

[View in documentation](modular_gemma3n.py_docs.md)

### `n_dim`

Occurrences: 2

Context: ....einsum("BNuwc,BucNH->BuwNH", ...)         b_dim, n_dim, u_dim, w_dim, c_dim = probabilities.shape       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.audio_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_gemma3n.py_docs.md)

### `new_magnitude`

Occurrences: 8

Context: ...type, device=target_magnitude.device)             new_magnitude = torch.mean(current_hidden_state**2, dim=-1, kee...

[View in documentation](modular_gemma3n.py_docs.md)

### `new_zeros`

Occurrences: 2

Context: ... batch, _, *tail_shape = x.shape         left = x.new_zeros((batch, pad_left, *tail_shape))         right = x...

[View in documentation](modular_gemma3n.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...modules = ["Gemma3nTextDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_gemma3n.py_docs.md)

### `normal_dist`

Occurrences: 3

Context: ...pe=torch.float32, device=inputs.device)         # normal_dist and std_multiplier are adapted from jax.scipy.sta...

[View in documentation](modular_gemma3n.py_docs.md)

### `normalized_x`

Occurrences: 4

Context: ...        # (x - E[x]) / sqrt(Var[x] + eps)         normalized_x = (x_calc - cum_mean) * torch.rsqrt(cum_variance ...

[View in documentation](modular_gemma3n.py_docs.md)

### `normed_laurel_hidden_states`

Occurrences: 2

Context: ...= self.linear_right(laurel_hidden_states)         normed_laurel_hidden_states = self.post_laurel_norm(laurel_hidden_states)    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_altup_inputs`

Occurrences: 7

Context: ...            hidden_states: A 4D tensor of shape `[num_altup_inputs, batch_size, num_tokens, hidden_size]` derived by...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_blocks`

Occurrences: 8

Context: ...         Returns:             A tensor of [batch, num_blocks, block_size, ...], with necessary             pad...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...ture dimensions (specified by `feature_dims` and `num_channels`)     for elements marked as valid by the optiona...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_features`

Occurrences: 1

Context: ....FloatTensor]` of shape `(num_images, seq_length, num_features)`):                The tensors corresponding to t...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...       audio_mel: a torch.Tensor of shape [batch, num_frames, num_channels,               mel_bins].          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_groups`

Occurrences: 1

Context: ...or is similar to JAX's `GroupNormalization` with `num_groups=1`     and `cumulative=True`.     """      def __...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_heads`

Occurrences: 23

Context: ...it__()         self.config = config          self.num_heads = self.config.conf_num_attention_heads         se...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_hidden_layers`

Occurrences: 23

Context: ...uch cases,             `len(intermediate_size) == num_hidden_layers`.         num_hidden_layers (`int`, *optional*, d...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_images`

Occurrences: 8

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_kv_shared_layers`

Occurrences: 6

Context: ... should be make given the input sequence.         num_kv_shared_layers (`int`, *optional*, defaults to 15):             ...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_query_blocks`

Occurrences: 16

Context: ... batch_size: int,         num_heads: int,         num_query_blocks: int,         query_block_size: int,         key_...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_sparse_layers`

Occurrences: 3

Context: ... activation_sparsity_pattern is None:             num_sparse_layers = 10 if num_hidden_layers > 10 else 0            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_timescales`

Occurrences: 3

Context: ...scale = 1.0         max_timescale = 1.0e4         num_timescales = self.channels // 2         log_timescale_increm...

[View in documentation](modular_gemma3n.py_docs.md)

### `num_tokens`

Occurrences: 9

Context: ...D tensor of shape `[num_altup_inputs, batch_size, num_tokens, hidden_size]` derived by                 stackin...

[View in documentation](modular_gemma3n.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_gemma3n.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...., 1] for broadcasting.         mask_calc = torch.ones_like(x_calc, dtype=calc_dtype)          # Cumulative S...

[View in documentation](modular_gemma3n.py_docs.md)

### `original_valid_mask`

Occurrences: 2

Context: ...sk indicating originally valid positions.         original_valid_mask = ~mask  # True for valid, False for padded      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...lf.config.sscp_conv_channel_size[idx - 1]         out_channels = self.config.sscp_conv_channel_size[idx]        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_gemma3n.py_docs.md)

### `output_flattened`

Occurrences: 2

Context: ...uted = x.permute(0, 2, 3, 1).contiguous()         output_flattened = x_permuted.view(b, t_out, f_out * c_out)       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_amount_last_dim`

Occurrences: 2

Context: ...t_size         # F_span = max_span_plus_1         pad_amount_last_dim = (key_context_size + 1) - max_span_plus_1       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_bottom`

Occurrences: 1

Context: ...orch F.pad expects (pad_left, pad_right, pad_top, pad_bottom ...)         # We only pad the last dimension on ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_dim_end`

Occurrences: 1

Context: ... one value is given,         # or (pad_dim_start, pad_dim_end) if two are given.         # Our _pad_dim1(x, pad...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_dim_start`

Occurrences: 1

Context: ...rically if only one value is given,         # or (pad_dim_start, pad_dim_end) if two are given.         # Our _pa...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_f_left`

Occurrences: 3

Context: ...ic JAX 'SAME' behavior if it differs.             pad_f_left = 1             pad_f_right = 1              manu...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_f_right`

Occurrences: 3

Context: ...t differs.             pad_f_left = 1             pad_f_right = 1              manual_padding_tuple = (        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_left`

Occurrences: 6

Context: ...max_span_plus_1          # PyTorch F.pad expects (pad_left, pad_right, pad_top, pad_bottom ...)         # We...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_mode`

Occurrences: 1

Context: ... The JAX equivalent padding for signal.frame with pad_mode='valid' is         # (left_context, right_context...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_right`

Occurrences: 7

Context: ...lus_1          # PyTorch F.pad expects (pad_left, pad_right, pad_top, pad_bottom ...)         # We only pad t...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_t_bottom`

Occurrences: 2

Context: ...l_size - 1)             pad_t_top = 0             pad_t_bottom = kernel_h - 1              # Frequency Padding (...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_t_top`

Occurrences: 2

Context: ...usal' padding is (0, kernel_size - 1)             pad_t_top = 0             pad_t_bottom = kernel_h - 1      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_gemma3n.py_docs.md)

### `pad_top`

Occurrences: 1

Context: ...    # PyTorch F.pad expects (pad_left, pad_right, pad_top, pad_bottom ...)         # We only pad the last d...

[View in documentation](modular_gemma3n.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...fig.hidden_size_per_layer_input,             self.padding_idx,             embed_scale=config.hidden_size_per_l...

[View in documentation](modular_gemma3n.py_docs.md)

### `padding_len`

Occurrences: 2

Context: ...f.chunk_size - 1) // self.chunk_size          if (padding_len := num_blocks * self.chunk_size - t) > 0:        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `padding_tuple`

Occurrences: 2

Context: ...only pad the last dimension on the right.         padding_tuple = (0, pad_amount_last_dim)          term_bd_padde...

[View in documentation](modular_gemma3n.py_docs.md)

### `paper_files`

Occurrences: 1

Context: ...search paper:      https://proceedings.neurips.cc/paper_files/paper/2023/file/f2059277ac6ce66e7e5543001afa8bb5-...

[View in documentation](modular_gemma3n.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...hPast(PaligemmaModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modular_gemma3n.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_dim_scale`

Occurrences: 3

Context: ...dioRelativePositionEmbedding(config)         self.per_dim_scale = nn.Parameter(torch.zeros((self.head_dim,)))    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_dim_scale_sp`

Occurrences: 2

Context: ..._states).reshape(qkv_shape).contiguous()          per_dim_scale_sp = torch.nn.functional.softplus(self.per_dim_scale...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_dim_scale_sp_broadcast`

Occurrences: 2

Context: ...roadcast_shape = (1, 1, 1, self.head_dim)         per_dim_scale_sp_broadcast = per_dim_scale_sp.view(broadcast_shape)         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_input`

Occurrences: 4

Context: ...position_embeddings: torch.Tensor = None,         per_layer_input: torch.Tensor = None,         attention_mask: Opt...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_input_gate`

Occurrences: 3

Context: ...ma3nTextAttention(config, layer_idx)         self.per_layer_input_gate = nn.Linear(self.hidden_size, self.hidden_size_pe...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_input_scale`

Occurrences: 2

Context: ..., persistent=False)         self.register_buffer("per_layer_input_scale", torch.rsqrt(torch.tensor(2.0)), persistent=Fals...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_inputs`

Occurrences: 16

Context: ...elf,         inputs_embeds: torch.Tensor,         per_layer_inputs: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_inputs_mask`

Occurrences: 2

Context: ...pare per-layer inputs from inputs_ids             per_layer_inputs_mask = torch.logical_and(input_ids >= 0, input_ids < s...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_inputs_tokens`

Occurrences: 2

Context: ...ds < self.vocab_size_per_layer_input)             per_layer_inputs_tokens = torch.where(per_layer_inputs_mask, input_ids, t...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_model_projection`

Occurrences: 2

Context: ...ize_per_layer_input**0.5,         )          self.per_layer_model_projection = nn.Linear(             self.hidden_size,       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_projection`

Occurrences: 14

Context: ...en_size_per_layer_input, bias=False)         self.per_layer_projection = nn.Linear(self.hidden_size_per_layer_input, sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_projection_norm`

Occurrences: 2

Context: ...,             bias=False,         )          self.per_layer_projection_norm = Gemma3nRMSNorm(config.hidden_size_per_layer_inp...

[View in documentation](modular_gemma3n.py_docs.md)

### `per_layer_projection_scale`

Occurrences: 2

Context: ...inputs)]         )          self.register_buffer("per_layer_projection_scale", torch.tensor(self.hidden_size**-0.5), persisten...

[View in documentation](modular_gemma3n.py_docs.md)

### `permute_dims`

Occurrences: 2

Context: ..._pad_dim1(hidden_states, 0, padding_len)          permute_dims = (b, num_blocks, self.chunk_size) + shape[2:]   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...ig.text_config)      def get_image_features(self, pixel_values: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pos_indices`

Occurrences: 3

Context: ...    # Length is L+R+1 = self.max_span + 1         pos_indices = torch.arange(self.max_backward, -self.max_forwa...

[View in documentation](modular_gemma3n.py_docs.md)

### `pos_proj`

Occurrences: 2

Context: ...config.conf_attention_context_right          self.pos_proj = nn.Linear(self.channels, self.num_heads * self....

[View in documentation](modular_gemma3n.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: torch.Tensor = None,         attention_mask: Opt...

[View in documentation](modular_gemma3n.py_docs.md)

### `position_ids`

Occurrences: 29

Context: ...    cos: torch.Tensor,     sin: torch.Tensor,     position_ids: Optional[torch.Tensor] = None,     unsqueeze_dim...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...          **kwargs,         )         attn = self.post_attention_layernorm(attn)          attn_gated = active_prediction + a...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ... self.mlp(attn_norm)         attn_ffw_norm = self.post_feedforward_layernorm(attn_ffw)         attn_ffw_laurel_gated = attn_la...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_in_features`

Occurrences: 2

Context: ...nit__()         self.config = config         self.post_in_features = self.config.hidden_size         self.register_b...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_laurel_norm`

Occurrences: 2

Context: ...self.config.hidden_size, bias=False)         self.post_laurel_norm = Gemma3nRMSNorm(self.config.hidden_size, eps=sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_layer_norm`

Occurrences: 2

Context: ...self.config.hidden_size, bias=False)         self.post_layer_norm = Gemma3nRMSNorm(self.config.hidden_size)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_layer_scale`

Occurrences: 2

Context: ...ma3nRMSNorm(self.config.hidden_size)         self.post_layer_scale = torch.tensor(self.config.conf_residual_weight) ...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_norm`

Occurrences: 2

Context: ...self.config.hidden_size, bias=False)         self.post_norm = Gemma3nRMSNorm(self.config.hidden_size)      de...

[View in documentation](modular_gemma3n.py_docs.md)

### `post_per_layer_input_norm`

Occurrences: 2

Context: ...input, self.hidden_size, bias=False)         self.post_per_layer_input_norm = Gemma3nRMSNorm(self.hidden_size, eps=config.rms...

[View in documentation](modular_gemma3n.py_docs.md)

### `pre_attn_norm`

Occurrences: 2

Context: ...radient_clipping), persistent=False)         self.pre_attn_norm = Gemma3nRMSNorm(self.config.hidden_size)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 1

Context: ..._output) / math.sqrt(2)          attn_norm = self.pre_feedforward_layernorm(attn_laurel)         attn_ffw = self.mlp(attn_nor...

[View in documentation](modular_gemma3n.py_docs.md)

### `pre_layer_norm`

Occurrences: 4

Context: ...adient_clipping), persistent=False)          self.pre_layer_norm = Gemma3nRMSNorm(self.config.hidden_size)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `predict`

Occurrences: 3

Context: ...  The AltUp module wraps transformer layers. The `predict` step modifies the     input to the transformer l...

[View in documentation](modular_gemma3n.py_docs.md)

### `prediction_coefs`

Occurrences: 3

Context: ...config.altup_num_inputs, bias=False)         self.prediction_coefs = nn.Linear(self.config.altup_num_inputs, self.co...

[View in documentation](modular_gemma3n.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.audio_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_gemma3n.py_docs.md)

### `prev_layers`

Occurrences: 5

Context: ...ayer_idx >= first_kv_shared_layer_idx > 0         prev_layers = config.layer_types[:first_kv_shared_layer_idx] ...

[View in documentation](modular_gemma3n.py_docs.md)

### `previous`

Occurrences: 1

Context: ..._channels is 1 for the first block, or C_out from previous block's conv         in_channels = 1 if idx == 0 ...

[View in documentation](modular_gemma3n.py_docs.md)

### `prob_bun`

Occurrences: 2

Context: ...pe         h_dim = value_blocks.shape[-1]         prob_bun = probabilities.permute(0, 2, 1, 3, 4).reshape(-1...

[View in documentation](modular_gemma3n.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_gemma3n.py_docs.md)

### `project_per_layer_inputs`

Occurrences: 2

Context: ...f.hidden_size_per_layer_input,         )      def project_per_layer_inputs(         self,         inputs_embeds: torch.Tenso...

[View in documentation](modular_gemma3n.py_docs.md)

### `projected_sin_emb`

Occurrences: 2

Context: ..._span, self.channels] -> [1, F_span, N*H]         projected_sin_emb = self.pos_proj(sin_emb_timing_signal)         # ...

[View in documentation](modular_gemma3n.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ...s).view(hidden_shape)         query_states = self.q_norm(query_states)         query_states = apply_rotary...

[View in documentation](modular_gemma3n.py_docs.md)

### `q_permuted`

Occurrences: 2

Context: ..., H] for easier broadcasting with sin_emb         q_permuted = queries.permute(0, 3, 1, 2, 4)          # Permu...

[View in documentation](modular_gemma3n.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...eter(torch.zeros((self.head_dim,)))          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modular_gemma3n.py_docs.md)

### `q_reshaped`

Occurrences: 2

Context: ...eshape queries for matmul: [B, N, U*W, H]         q_reshaped = q_permuted.reshape(batch_size, num_heads, num_q...

[View in documentation](modular_gemma3n.py_docs.md)

### `q_scale`

Occurrences: 4

Context: ...f.num_heads * self.head_dim, bias=False)          q_scale = self.head_dim**-0.5         r_softplus_0 = 1.0 ...

[View in documentation](modular_gemma3n.py_docs.md)

### `q_time`

Occurrences: 2

Context: ...* per_dim_scale_sp_broadcast          batch_size, q_time = query_states.shape[:2]          query_blocks = ...

[View in documentation](modular_gemma3n.py_docs.md)

### `qkv_shape`

Occurrences: 4

Context: .....a,abcd->...bcd") and jax.numpy.select()         qkv_shape = (*hidden_states.shape[:-1], self.num_heads, sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `queries_p`

Occurrences: 2

Context: ... -> permute to [B, N, U, H, C] for matmul         queries_p = queries.permute(0, 3, 1, 2, 4)  # [B, N, U, W, ...

[View in documentation](modular_gemma3n.py_docs.md)

### `query_block_size`

Occurrences: 10

Context: ...eads: int,         num_query_blocks: int,         query_block_size: int,         key_context_size: int,         max_...

[View in documentation](modular_gemma3n.py_docs.md)

### `query_blocks`

Occurrences: 4

Context: ...ch_size, q_time = query_states.shape[:2]          query_blocks = self._convert_to_block(query_states)         ke...

[View in documentation](modular_gemma3n.py_docs.md)

### `query_blocks.`

Occurrences: 1

Context: ..._context(value_states)         num_query_blocks = query_blocks.shape[1]          # 1. Create a mask indicating or...

[View in documentation](modular_gemma3n.py_docs.md)

### `query_states`

Occurrences: 15

Context: ...hape[:-1], self.num_heads, self.head_dim)         query_states = self.q_proj(hidden_states).reshape(qkv_shape).c...

[View in documentation](modular_gemma3n.py_docs.md)

### `reduction_axes`

Occurrences: 4

Context: ..., C], these are dims from 2 onwards.         self.reduction_axes = tuple(range(2, 2 + len(self.feature_dims) + 1))...

[View in documentation](modular_gemma3n.py_docs.md)

### `register_buffer`

Occurrences: 12

Context: ...r(torch.ones(dim))         else:             self.register_buffer("weight", torch.tensor(1.0), persistent=False)   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `relative_position_embedding`

Occurrences: 3

Context: ...t_horizon + self.max_future_horizon          self.relative_position_embedding = Gemma3nAudioRelativePositionEmbedding(config)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `requests`

Occurrences: 3

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_gemma3n.py_docs.md)

### `result_bmm`

Occurrences: 2

Context: ...(0, 1, 3, 2, 4).reshape(-1, c_dim, h_dim)         result_bmm = torch.bmm(prob_bun, v_bun)         context_vect...

[View in documentation](modular_gemma3n.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...     pixel_values=pixel_values, do_pooling=False, return_dict=True         ).last_hidden_state         # Conver...

[View in documentation](modular_gemma3n.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...>> inputs = processor(images=image, text=prompt,  return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_gemma3n.py_docs.md)

### `reverse_causal`

Occurrences: 1

Context: ... Conv2d) - REVERSE_CAUSAL like             # JAX 'reverse_causal' padding is (0, kernel_size - 1)             pad_...

[View in documentation](modular_gemma3n.py_docs.md)

### `right_context`

Occurrences: 3

Context: ... where context_size = block_size + left_context + right_context,             and output[:, i, ...] are x[:, start...

[View in documentation](modular_gemma3n.py_docs.md)

### `rms_norm_eps`

Occurrences: 21

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_gemma3n.py_docs.md)

### `rope_local_base_freq`

Occurrences: 3

Context: ...eta = kwargs.get("rope_theta", 1000000.0)         rope_local_base_freq = kwargs.get("rope_local_base_freq", 100000.0)   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...            Beginning of stream token id.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_gemma3n.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...f.layer_types = layer_types         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_gemma3n.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...           position_embeddings[layer_type] = self.rotary_emb(hidden_states, position_ids, layer_type)         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `rotate_half`

Occurrences: 2

Context: ...PreTrainedModel,     eager_attention_forward,     rotate_half, ) from ..gemma3.modeling_gemma3 import (     Gem...

[View in documentation](modular_gemma3n.py_docs.md)

### `router_input_scale`

Occurrences: 2

Context: ...onfig.rms_norm_eps)         self.register_buffer("router_input_scale", torch.tensor(self.config.hidden_size**-1.0), pe...

[View in documentation](modular_gemma3n.py_docs.md)

### `router_inputs`

Occurrences: 2

Context: ...s(self, x: torch.Tensor) -> torch.Tensor:         router_inputs = self.router_norm(x) * self.router_input_scale  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `router_norm`

Occurrences: 2

Context: ...config.altup_num_inputs, bias=False)         self.router_norm = Gemma3nRMSNorm(self.config.hidden_size, eps=sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `s_permuted`

Occurrences: 3

Context: ...l         # sin_emb original is [F, N, H]         s_permuted = sin_emb.permute(1, 2, 0)  # Shape: [N, H, F]   ...

[View in documentation](modular_gemma3n.py_docs.md)

### `safe_cum_count_elements`

Occurrences: 3

Context: ...ro if all preceding elements were masked.         safe_cum_count_elements = torch.clamp(cum_count_elements, min=1.0)       ...

[View in documentation](modular_gemma3n.py_docs.md)

### `scale_corrected_output`

Occurrences: 3

Context: ...offloading. It is otherwise only used in         `scale_corrected_output`         """         return (corrected.type_as(se...

[View in documentation](modular_gemma3n.py_docs.md)

### `scale_view_shape`

Occurrences: 2

Context: ...e for broadcasting: [C] -> [1, ..., 1, C]         scale_view_shape = [1] * (hidden_states.dim() - 1) + [self.num_cha...

[View in documentation](modular_gemma3n.py_docs.md)

### `scaled_time`

Occurrences: 3

Context: ...position = position.float().unsqueeze(-1)         scaled_time = position * self.inv_timescales.to(device=positi...

[View in documentation](modular_gemma3n.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...rel = Gemma3nTextLaurelBlock(config)         self.self_attn = Gemma3nTextAttention(config, layer_idx)        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...f.laurel(active_prediction_normed)          attn, self_attn_weights = self.self_attn(             hidden_states=activ...

[View in documentation](modular_gemma3n.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_gemma3n.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...ures (`torch.FloatTensor]` of shape `(num_images, seq_length, num_features)`):                The tensors corr...

[View in documentation](modular_gemma3n.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modular_gemma3n.py_docs.md)

### `shared_layers`

Occurrences: 4

Context: ...       key_states, value_states = past_key_values.shared_layers[self.kv_shared_layer_index]             # Device ...

[View in documentation](modular_gemma3n.py_docs.md)

### `shift_attention_mask`

Occurrences: 3

Context: ...happens in PrefixTuning with peft                 shift_attention_mask = attention_mask[:, -shift_logits.shape[1] :].to(...

[View in documentation](modular_gemma3n.py_docs.md)

### `shift_labels`

Occurrences: 7

Context: ...   shift_logits = logits[..., :-1, :]             shift_labels = labels[..., 1:]             if attention_mask i...

[View in documentation](modular_gemma3n.py_docs.md)

### `shift_logits`

Occurrences: 8

Context: ...s             logits = logits.float()             shift_logits = logits[..., :-1, :]             shift_labels = ...

[View in documentation](modular_gemma3n.py_docs.md)

### `sin_emb`

Occurrences: 7

Context: ...pan, N, H] then squeeze to [F_span, N, H]         sin_emb = projected_sin_emb.reshape(1, max_span_plus_1, s...

[View in documentation](modular_gemma3n.py_docs.md)

### `sin_emb_timing_signal`

Occurrences: 2

Context: ..._plus_1 = pos_indices.shape[1]  # F_span          sin_emb_timing_signal = self._get_timing_signal_1d_pos(             pos...

[View in documentation](modular_gemma3n.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_gemma3n.py_docs.md)

### `sliding_attention`

Occurrences: 5

Context: ...ning the attention type for that layer as either "sliding_attention" or             "full_attention". If not provided...

[View in documentation](modular_gemma3n.py_docs.md)

### `sliding_window`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         sliding_window (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `soft_embedding_norm`

Occurrences: 2

Context: ...ultimodal_hidden_size, eps=self.eps)         self.soft_embedding_norm = Gemma3nRMSNorm(self.multimodal_hidden_size, eps...

[View in documentation](modular_gemma3n.py_docs.md)

### `softcap_val`

Occurrences: 3

Context: ...e softcap is on the same device as logits         softcap_val = self.softcap.to(logits.device)         logits =...

[View in documentation](modular_gemma3n.py_docs.md)

### `special_audio_mask`

Occurrences: 9

Context: ...age_mask = special_image_mask.all(-1)             special_audio_mask = (                 inputs_embeds                ...

[View in documentation](modular_gemma3n.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `squared_diff_from_mean`

Occurrences: 2

Context: ...as cum_mean already accounts for masking.         squared_diff_from_mean = (x_calc - cum_mean).pow(2)         sum_sq_diff_...

[View in documentation](modular_gemma3n.py_docs.md)

### `sscp_conv_`

Occurrences: 1

Context: ...r i in range(2):  # Assuming 2 conv layers as per sscp_conv_... arrays             kernel_h, kernel_w = config...

[View in documentation](modular_gemma3n.py_docs.md)

### `sscp_conv_channel_size`

Occurrences: 7

Context: ...f the             Universal Speech Model.         sscp_conv_channel_size (`tuple(int, int)`, *optional*, defaults to `(128...

[View in documentation](modular_gemma3n.py_docs.md)

### `sscp_conv_group_norm_eps`

Occurrences: 5

Context: ...") section of the Universal Speech Model.         sscp_conv_group_norm_eps (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `sscp_conv_kernel_size`

Occurrences: 6

Context: ...") section of the Universal Speech Model.         sscp_conv_kernel_size (`tuple(tuple(int, int), tuple(int, int))`, *opti...

[View in documentation](modular_gemma3n.py_docs.md)

### `sscp_conv_stride_size`

Occurrences: 8

Context: ...  corresponds to the frequency dimension.         sscp_conv_stride_size (`tuple(tuple(int, int), tuple(int, int))`, *opti...

[View in documentation](modular_gemma3n.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_gemma3n.py_docs.md)

### `std_multiplier`

Occurrences: 5

Context: ..., device=inputs.device)         # normal_dist and std_multiplier are adapted from jax.scipy.stats.norm.ppf().     ...

[View in documentation](modular_gemma3n.py_docs.md)

### `store_full_length_kv`

Occurrences: 3

Context: ...x(config.layer_types[layer_idx])             self.store_full_length_kv = False         else:             self.kv_shared_...

[View in documentation](modular_gemma3n.py_docs.md)

### `stride_h`

Occurrences: 3

Context: ... = self.config.sscp_conv_kernel_size[idx]         stride_h, stride_w = self.config.sscp_conv_stride_size[idx...

[View in documentation](modular_gemma3n.py_docs.md)

### `stride_pair_idx`

Occurrences: 2

Context: ...e[1]          time_stride_product = 1         for stride_pair_idx in range(len(self.config.sscp_conv_stride_size)):...

[View in documentation](modular_gemma3n.py_docs.md)

### `stride_w`

Occurrences: 5

Context: ...nfig.sscp_conv_kernel_size[idx]         stride_h, stride_w = self.config.sscp_conv_stride_size[idx]         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "gemma3n"     sub_configs = {         "text_config": Gemma3nTextConfig,    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `subframe_factor`

Occurrences: 2

Context: ...k_size          # Directly use unfold without the subframe_factor logic         # x.unfold(dimension, size, step)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `subsample_conv_projection`

Occurrences: 2

Context: ...onfig)         self.config = config          self.subsample_conv_projection = Gemma3nAudioSubSampleConvProjection(config)    ...

[View in documentation](modular_gemma3n.py_docs.md)

### `sum_sq_diff_at_t`

Occurrences: 2

Context: ...ff_from_mean = (x_calc - cum_mean).pow(2)         sum_sq_diff_at_t = torch.sum(squared_diff_from_mean, dim=self.redu...

[View in documentation](modular_gemma3n.py_docs.md)

### `sum_values_at_t`

Occurrences: 2

Context: ...es over reduction axes at each time step.         sum_values_at_t = torch.sum(x_calc, dim=self.reduction_axes, keep...

[View in documentation](modular_gemma3n.py_docs.md)

### `super_kwargs`

Occurrences: 1

Context: ...inputs      def create_masks_for_generate(self, **super_kwargs):         raise AttributeError("Do not inherit cr...

[View in documentation](modular_gemma3n.py_docs.md)

### `t_out`

Occurrences: 2

Context: ... [B, C_out_1, T_out_1, F_out_1]         b, c_out, t_out, f_out = x.shape         # Permute to [B, T_out_1...

[View in documentation](modular_gemma3n.py_docs.md)

### `t_sub`

Occurrences: 3

Context: ...time dimension of audio_encodings (T_sub)         t_sub = audio_encodings.shape[1]          time_stride_p...

[View in documentation](modular_gemma3n.py_docs.md)

### `tail_shape`

Occurrences: 3

Context: ...d_right: int) -> torch.Tensor:         batch, _, *tail_shape = x.shape         left = x.new_zeros((batch, pad_...

[View in documentation](modular_gemma3n.py_docs.md)

### `target_magnitude`

Occurrences: 8

Context: ...hidden_states to support per-layer inputs         target_magnitude = torch.mean(hidden_states_0**2, dim=-1, keepdim=...

[View in documentation](modular_gemma3n.py_docs.md)

### `target_sparsity_tensor`

Occurrences: 2

Context: ...f, inputs: torch.Tensor) -> torch.Tensor:         target_sparsity_tensor = torch.tensor(self.activation_sparsity, dtype=to...

[View in documentation](modular_gemma3n.py_docs.md)

### `temp_hidden_states`

Occurrences: 6

Context: ...     epsilon_tensor = torch.tensor(1e-5)          temp_hidden_states = [hidden_states_0]         for i in range(1, sel...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_ac`

Occurrences: 3

Context: ...        0         )  # Shape [F, N, H]          # term_ac: Query-Key content interaction         # queries:...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd`

Occurrences: 1

Context: ...ueries_p, keys_p_t)  # [B, N, U, W, C]          # term_bd: Query-Position interaction         # Original ei...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_before_shift`

Occurrences: 4

Context: ...)      def _relative_shift(         self,         term_bd_before_shift: torch.Tensor,         batch_size: int,         n...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_padded`

Occurrences: 2

Context: ...padding_tuple = (0, pad_amount_last_dim)          term_bd_padded = nn.functional.pad(term_bd_before_shift, padding...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_reshaped`

Occurrences: 2

Context: ... behavior)         # [B, N, U, W * (C+1)]         term_bd_reshaped = term_bd_padded.reshape(             (          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_shifted`

Occurrences: 4

Context: ...        # Reshape back to [B, N, U, W, C]         term_bd_shifted = term_bd_sliced.reshape(             (          ...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_sliced`

Occurrences: 2

Context: ...    # Slice to effective [B, N, U, W * C]         term_bd_sliced = term_bd_reshaped[:, :, :, : query_block_size * ...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_unshifed`

Occurrences: 4

Context: ...y-Position interaction         # Original einsum: term_bd_unshifed = torch.einsum('buwnh,fnh->bnuwf', queries, sin_e...

[View in documentation](modular_gemma3n.py_docs.md)

### `term_bd_unshifed_matmul`

Occurrences: 2

Context: ...N, H, F]         # Result: [B, N, U*W, F]         term_bd_unshifed_matmul = torch.matmul(q_reshaped, s_permuted)          #...

[View in documentation](modular_gemma3n.py_docs.md)

### `text_config`

Occurrences: 25

Context: ...Config`] for more information.      Args:         text_config (`Union[Gemma3nTextConfig, dict]`, *optional*):  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `text_config_dtype`

Occurrences: 1

Context: ...eplaced by Gemma3nVisionEmbedder         del self.text_config_dtype         self.vocab_size_per_layer_input = config....

[View in documentation](modular_gemma3n.py_docs.md)

### `text_hidden_size`

Occurrences: 3

Context: ..._size = multimodal_config.vocab_size         self.text_hidden_size = text_config.hidden_size          self.embedding...

[View in documentation](modular_gemma3n.py_docs.md)

### `this`

Occurrences: 13

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](modular_gemma3n.py_docs.md)

### `time_stride_product`

Occurrences: 3

Context: ...        t_sub = audio_encodings.shape[1]          time_stride_product = 1         for stride_pair_idx in range(len(self...

[View in documentation](modular_gemma3n.py_docs.md)

### `timing_signal`

Occurrences: 2

Context: ...ice=position.device, dtype=torch.float32)         timing_signal = torch.cat([torch.sin(scaled_time), torch.cos(sc...

[View in documentation](modular_gemma3n.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ...Model,     PaligemmaModelOutputWithPast, ) from ..timm_wrapper.configuration_timm_wrapper import TimmWrapperConf...

[View in documentation](modular_gemma3n.py_docs.md)

### `token_type_ids`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         token_type_ids: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modular_gemma3n.py_docs.md)

### `torch`

Occurrences: 273

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_gemma3n.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ... import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modular_gemma3n.py_docs.md)

### `torch.nn.functional`

Occurrences: 5

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modular_gemma3n.py_docs.md)

### `transformed_distribution`

Occurrences: 1

Context: ...ocs/stable/distributions.html#torch.distributions.transformed_distribution.TransformedDistribution.icdf         normal_dist ...

[View in documentation](modular_gemma3n.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...d the rest are dense.      ```python     >>> from transformers import Gemma3nTextModel, Gemma3nTextConfig      >...

[View in documentation](modular_gemma3n.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 3

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_gemma3n.py_docs.md)

### `type_as`

Occurrences: 6

Context: ...at()) * self.weight.float()         return output.type_as(x)   # ==== Audio Encoder ====   class Gemma3nAud...

[View in documentation](modular_gemma3n.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om collections.abc import Callable, Sequence from typing import Any, Optional, Union  import torch import ...

[View in documentation](modular_gemma3n.py_docs.md)

### `u_dim`

Occurrences: 2

Context: ...("BNuwc,BucNH->BuwNH", ...)         b_dim, n_dim, u_dim, w_dim, c_dim = probabilities.shape         h_dim...

[View in documentation](modular_gemma3n.py_docs.md)

### `unsqueeze_dim`

Occurrences: 9

Context: ... position_ids: Optional[torch.Tensor] = None,     unsqueeze_dim: int = 1, ):     """Applies Rotary Position Embed...

[View in documentation](modular_gemma3n.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ...     activations = self.act_fn(gate_proj)         up_proj = self.up_proj(hidden_states)         down_proj =...

[View in documentation](modular_gemma3n.py_docs.md)

### `upper_causal_mask`

Occurrences: 2

Context: ...ool),             diagonal=0,         ).T         upper_causal_mask = torch.tril(             torch.ones((self.chunk_...

[View in documentation](modular_gemma3n.py_docs.md)

### `use_cache`

Occurrences: 34

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `v_bun`

Occurrences: 2

Context: ...(0, 2, 1, 3, 4).reshape(-1, w_dim, c_dim)         v_bun = value_blocks.permute(0, 1, 3, 2, 4).reshape(-1,...

[View in documentation](modular_gemma3n.py_docs.md)

### `v_norm`

Occurrences: 2

Context: ...ftcapping         self.scaling = 1.0         self.v_norm = Gemma3nRMSNorm(dim=config.head_dim, eps=config....

[View in documentation](modular_gemma3n.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...m_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modular_gemma3n.py_docs.md)

### `validity_mask_for_lconv`

Occurrences: 2

Context: ...ttention(audio_encodings, audio_mel_mask)         validity_mask_for_lconv = ~audio_mel_mask  # True for valid         audio...

[View in documentation](modular_gemma3n.py_docs.md)

### `value_blocks`

Occurrences: 4

Context: ...= self._extract_block_context(key_states)         value_blocks = self._extract_block_context(value_states)      ...

[View in documentation](modular_gemma3n.py_docs.md)

### `value_states`

Occurrences: 14

Context: ...n_states).reshape(qkv_shape).contiguous()         value_states = self.v_proj(hidden_states).reshape(qkv_shape).c...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...  The config object of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_embeds`

Occurrences: 2

Context: ...on_token_id).to(inputs_embeds.device)             vision_embeds = self.embed_vision(input_ids=vision_input_ids)  ...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_input_ids`

Occurrences: 2

Context: ...et + self.embed_vision.vocab_size - 1             vision_input_ids = torch.where(vision_mask, input_ids, dummy_visio...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_mask`

Occurrences: 3

Context: ...ffset and < embed_audio.vocab_offset)             vision_mask = torch.logical_and(                 input_ids >=...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_outputs`

Occurrences: 6

Context: ..., image_length, embed_dim)`).         """         vision_outputs = self.vision_tower(             pixel_values=pix...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_soft_tokens_per_image`

Occurrences: 6

Context: ...The number of soft tokens per audio clip.         vision_soft_tokens_per_image (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma3n.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...dim)`).         """         vision_outputs = self.vision_tower(             pixel_values=pixel_values, do_poolin...

[View in documentation](modular_gemma3n.py_docs.md)

### `vocab_offset`

Occurrences: 21

Context: ... `Gemma3nForConditionalGeneration` model.         vocab_offset (`int`, *optional*, defaults to 262272):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `vocab_size`

Occurrences: 25

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 262400):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `vocab_size_per_layer_input`

Occurrences: 8

Context: ... passed when calling [`Gemma3nTextModel`]         vocab_size_per_layer_input (`int`, *optional*, defaults to 262144):         ...

[View in documentation](modular_gemma3n.py_docs.md)

### `w_dim`

Occurrences: 3

Context: ...,BucNH->BuwNH", ...)         b_dim, n_dim, u_dim, w_dim, c_dim = probabilities.shape         h_dim = valu...

[View in documentation](modular_gemma3n.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modular_gemma3n.py_docs.md)

### `which`

Occurrences: 6

Context: ... 0):             The index of the prediction from which AltUp will compute additional predictions or corr...

[View in documentation](modular_gemma3n.py_docs.md)

### `with_scale`

Occurrences: 6

Context: ...  def __init__(self, dim: int, eps: float = 1e-6, with_scale: bool = True):         super().__init__(dim, eps=...

[View in documentation](modular_gemma3n.py_docs.md)

### `x_calc`

Occurrences: 7

Context: ...ility.         calc_dtype = torch.float32         x_calc = hidden_states.to(calc_dtype)          # Prepare...

[View in documentation](modular_gemma3n.py_docs.md)

### `x_for_norm`

Occurrences: 2

Context: ...Input to norm is [B, T_out, F_out, C_out]         x_for_norm = audio_encodings_conv.permute(0, 2, 3, 1).contig...

[View in documentation](modular_gemma3n.py_docs.md)

### `x_normed`

Occurrences: 2

Context: ...ngs_conv.permute(0, 2, 3, 1).contiguous()         x_normed = self.norm(x_for_norm)         # Output of norm ...

[View in documentation](modular_gemma3n.py_docs.md)

### `x_permuted`

Occurrences: 2

Context: ...C_out_1] then flatten F_out_1 and C_out_1         x_permuted = x.permute(0, 2, 3, 1).contiguous()         outp...

[View in documentation](modular_gemma3n.py_docs.md)

### `x_unfolded`

Occurrences: 8

Context: ...e)         # step=frame_step (chunk_size)         x_unfolded = hidden_states.unfold(dimension=1, size=frame_le...

[View in documentation](modular_gemma3n.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...rch.where(per_layer_inputs_mask, input_ids, torch.zeros_like(input_ids))             per_layer_inputs = self.l...

[View in documentation](modular_gemma3n.py_docs.md)

