# Keywords: modeling_mimi.py

**File**: `src/transformers/models/mimi/modeling_mimi.py`
**Keywords extracted**: 341

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, S...

[View in documentation](modeling_mimi.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...load_dataset         >>> from transformers import AutoFeatureExtractor, MimiModel          >>> dataset = load_dataset("h...

[View in documentation](modeling_mimi.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_mimi.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_mimi.py_docs.md)

### `Cache`

Occurrences: 27

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...masking_utils ...

[View in documentation](modeling_mimi.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_mimi.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...masking_utils import create_...

[View in documentation](modeling_mimi.py_docs.md)

### `EncodecDecoder`

Occurrences: 1

Context: ...from transformers.models.encodec.modeling_encodec.EncodecDecoder.forward     def forward(self, hidden_states):    ...

[View in documentation](modeling_mimi.py_docs.md)

### `EncodecEuclideanCodebook`

Occurrences: 2

Context: ...from transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.encode     def encode(self, hidden_states):      ...

[View in documentation](modeling_mimi.py_docs.md)

### `EncodecVectorQuantization`

Occurrences: 1

Context: ...from transformers.models.encodec.modeling_encodec.EncodecVectorQuantization with Encodec->Mimi class MimiVectorQuantization(n...

[View in documentation](modeling_mimi.py_docs.md)

### `FloatTensor`

Occurrences: 11

Context: ...ed using `model.encode`.     audio_values (`torch.FloatTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_mimi.py_docs.md)

### `GemmaAttention`

Occurrences: 1

Context: ...ied from transformers.models.gemma.modeling_gemma.GemmaAttention with Gemma->Mimi # no longer copied after attenti...

[View in documentation](modeling_mimi.py_docs.md)

### `GemmaSdpaAttention`

Occurrences: 1

Context: ...ied from transformers.models.gemma.modeling_gemma.GemmaSdpaAttention with Gemma->Mimi # TODO cyril: modular class Mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_mimi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Kyutai, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mimi.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...MimiMLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.norm_eps)         ...

[View in documentation](modeling_mimi.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (MimiRMSNorm handles it correc...

[View in documentation](modeling_mimi.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Mimi class MimiRotaryEmbedding(nn.Mod...

[View in documentation](modeling_mimi.py_docs.md)

### `LongTensor`

Occurrences: 24

Context: ...ut(ModelOutput):     r"""     audio_codes (`torch.LongTensor`  of shape `(batch_size, num_quantizers, codes_le...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiAttention`

Occurrences: 7

Context: ... no longer copied after attention refactors class MimiAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiAttention.forward`

Occurrences: 1

Context: ...dapt to     SDPA API.     """      # Adapted from MimiAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiConfig`

Occurrences: 16

Context: ...ocstring, logging from .configuration_mimi import MimiConfig   if is_flash_attn_available():     from ...model...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiConv1d`

Occurrences: 19

Context: ...Conv1dPaddingCache:     """     Padding cache for MimiConv1d causal convolutions in order to support streaming...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiConv1dPaddingCache`

Occurrences: 6

Context: ...r_past_key_values: Optional[Cache] = None   class MimiConv1dPaddingCache:     """     Padding cache for MimiConv1d causal ...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiConvTranspose1d`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class MimiConvTranspose1d(nn.Module):     """ConvTranspose1d with asymmetri...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiDecoder`

Occurrences: 2

Context: ...     attentions=all_self_attns,         )   class MimiDecoder(nn.Module):     """SEANet decoder as used by Mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["MimiDecoderLayer"]     _skip_keys_device_placement = "past_key_val...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiDecoderOutput`

Occurrences: 3

Context: ...gCache] = None   @dataclass @auto_docstring class MimiDecoderOutput(ModelOutput):     r"""     audio_values (`torch.F...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiEncoder`

Occurrences: 2

Context: ...          return residual + hidden_states   class MimiEncoder(nn.Module):     """SEANet encoder as used by Mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiEncoderOutput`

Occurrences: 3

Context: ... current_cache   @dataclass @auto_docstring class MimiEncoderOutput(ModelOutput):     r"""     audio_codes (`torch.Lo...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiEuclideanCodebook`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MimiEuclideanCodebook(nn.Module):     """Codebook with Euclidean distan...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiFlashAttention2`

Occurrences: 2

Context: ...ion2 with Gemma->Mimi # TODO cyril: modular class MimiFlashAttention2(MimiAttention):     """     Mimi flash attention ...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiLayerScale`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class MimiLayerScale(nn.Module):     """Layer scale from [Touvron et a...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiMLP`

Occurrences: 2

Context: ...alf(k) * sin)     return q_embed, k_embed   class MimiMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiModel`

Occurrences: 4

Context: ...he Mimi neural audio codec model.     """ ) class MimiModel(MimiPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiOutput`

Occurrences: 3

Context: ...gger(__name__)   @dataclass @auto_docstring class MimiOutput(ModelOutput):     r"""     audio_codes (`torch.Lo...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiPreTrainedModel`

Occurrences: 3

Context: ...     return quantized_out   @auto_docstring class MimiPreTrainedModel(PreTrainedModel):     config: MimiConfig     base...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiResidualVectorQuantizer`

Occurrences: 3

Context: ....permute(0, 2, 1)         return quantize   class MimiResidualVectorQuantizer(nn.Module):     """Residual Vector Quantizer.""" ...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiResnetBlock`

Occurrences: 4

Context: ..._left : end]         return hidden_states   class MimiResnetBlock(nn.Module):     """     Residual block from SEANe...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiRotaryEmbedding`

Occurrences: 2

Context: ...llama.LlamaRotaryEmbedding with Llama->Mimi class MimiRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiSdpaAttention`

Occurrences: 2

Context: ...tion with Gemma->Mimi # TODO cyril: modular class MimiSdpaAttention(MimiAttention):     """     Mimi attention module...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiSplitResidualVectorQuantizer`

Occurrences: 2

Context: ...antized_out)         return quantized_out   class MimiSplitResidualVectorQuantizer(nn.Module):     """Split Residual Vector Quantize...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiTransformerLayer`

Occurrences: 3

Context: ...ention2,     "sdpa": MimiSdpaAttention, }   class MimiTransformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiTransformerModel`

Occurrences: 3

Context: ...lf_attn_weights,)          return outputs   class MimiTransformerModel(nn.Module):     """     Transformer decoder consi...

[View in documentation](modeling_mimi.py_docs.md)

### `MimiVectorQuantization`

Occurrences: 2

Context: ...ncodecVectorQuantization with Encodec->Mimi class MimiVectorQuantization(nn.Module):     """     Vector quantization imple...

[View in documentation](modeling_mimi.py_docs.md)

### `ModelOutput`

Occurrences: 7

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...size, dilation=dilation)]         self.block = nn.ModuleList(block)          if config.use_conv_shortcut:     ...

[View in documentation](modeling_mimi.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...ode in per_layer_padding_mode):             raise NotImplementedError(                 "`padding_cache` is not supporte...

[View in documentation](modeling_mimi.py_docs.md)

### `Optional`

Occurrences: 75

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_mimi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_mimi.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_mimi.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_mimi.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Mimi model."""  import math from collections.abc ...

[View in documentation](modeling_mimi.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_mimi.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_mimi.py_docs.md)

### `SEANet`

Occurrences: 3

Context: ...Block(nn.Module):     """     Residual block from SEANet model as used by Mimi.     """      def __init__(...

[View in documentation](modeling_mimi.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...N from ...cache_utils import Cache, DynamicCache, StaticCache from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_mimi.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...num_layers.pop() != num_layers:             raise ValueError(                 f"Expected `num_layers` ({num_la...

[View in documentation](modeling_mimi.py_docs.md)

### `__init__`

Occurrences: 35

Context: ...rd pass, given the padding size.     """      def __init__(         self,         num_layers: int,         p...

[View in documentation](modeling_mimi.py_docs.md)

### `_decode_frame`

Occurrences: 2

Context: ... encoder_past_key_values, padding_cache)      def _decode_frame(         self,         codes: torch.Tensor,      ...

[View in documentation](modeling_mimi.py_docs.md)

### `_encode_frame`

Occurrences: 2

Context: ...coder(self):         return self.encoder      def _encode_frame(         self,         input_values: torch.Tensor...

[View in documentation](modeling_mimi.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_mimi.py_docs.md)

### `_get_extra_padding_for_conv1d`

Occurrences: 3

Context: ...ers.models.encodec.modeling_encodec.EncodecConv1d._get_extra_padding_for_conv1d     def _get_extra_padding_for_conv1d(         se...

[View in documentation](modeling_mimi.py_docs.md)

### `_get_output_length`

Occurrences: 3

Context: ...tra_pad         return padded[..., :end]      def _get_output_length(self, input_length: torch.LongTensor) -> torch.Lo...

[View in documentation](modeling_mimi.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...le_fullgraph = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mimi.py_docs.md)

### `_pad1d`

Occurrences: 4

Context: ...ers.models.encodec.modeling_encodec.EncodecConv1d._pad1d     def _pad1d(hidden_states: torch.Tensor, paddi...

[View in documentation](modeling_mimi.py_docs.md)

### `acoustic_codes`

Occurrences: 2

Context: ...izers > self.num_semantic_quantizers:             acoustic_codes = self.acoustic_residual_vector_quantizer.encode(...

[View in documentation](modeling_mimi.py_docs.md)

### `acoustic_residual_vector_quantizer`

Occurrences: 3

Context: ...onfig, self.num_semantic_quantizers)         self.acoustic_residual_vector_quantizer = MimiResidualVectorQuantizer(config, self.num_ac...

[View in documentation](modeling_mimi.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_mimi.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ..._ids,         )          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mimi.py_docs.md)

### `all_indices`

Occurrences: 3

Context: ...quantizers          residual = embeddings         all_indices = []         for layer in self.layers[:num_quanti...

[View in documentation](modeling_mimi.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_mimi.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 5

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_mimi.py_docs.md)

### `apply_weight_norm`

Occurrences: 2

Context: ... self.padding_total - self.padding_right      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_mimi.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...size, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modeling_mimi.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_mimi.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_mimi.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_mimi.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_mimi.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...tic` cache implementation is not compatible with `attn_implementation==flash_attention_2` "                 "make sure ...

[View in documentation](modeling_mimi.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ....2) bugged with non-contiguous inputs with custom attn_mask,         # Reference: https://github.com/pytorch/...

[View in documentation](modeling_mimi.py_docs.md)

### `attn_output`

Occurrences: 25

Context: ...ttention_dropout, training=self.training)         attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_mimi.py_docs.md)

### `attn_weights`

Occurrences: 12

Context: ...value_states, self.num_key_value_groups)          attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_mimi.py_docs.md)

### `audio_channels`

Occurrences: 2

Context: ...it__()         model = [MimiConv1d(config, config.audio_channels, config.num_filters, config.kernel_size)]        ...

[View in documentation](modeling_mimi.py_docs.md)

### `audio_codes`

Occurrences: 25

Context: ...tring class MimiOutput(ModelOutput):     r"""     audio_codes (`torch.LongTensor`  of shape `(batch_size, num_q...

[View in documentation](modeling_mimi.py_docs.md)

### `audio_codes_mask`

Occurrences: 7

Context: ...encoded_length(padding_mask.sum(dim=-1))          audio_codes_mask = torch.arange(encoded_lengths.max(), device=enco...

[View in documentation](modeling_mimi.py_docs.md)

### `audio_sample`

Occurrences: 2

Context: ...-testing/ashraq-esc50-1-dog-example")         >>> audio_sample = dataset["train"]["audio"][0]["array"]          ...

[View in documentation](modeling_mimi.py_docs.md)

### `audio_values`

Occurrences: 24

Context: ...ode embeddings computed using `model.encode`.     audio_values (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_mimi.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_mimi import MimiConf...

[View in documentation](modeling_mimi.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: MimiConfig     base_model_prefix = "mimi"     main_input_name = "input_values"    ...

[View in documentation](modeling_mimi.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ..."     audio_codes (`torch.LongTensor`  of shape `(batch_size, num_quantizers, codes_length)`, *optional*):    ...

[View in documentation](modeling_mimi.py_docs.md)

### `bits_per_codebook`

Occurrences: 2

Context: ...plitResidualVectorQuantizer(config)          self.bits_per_codebook = int(math.log2(self.config.codebook_size))      ...

[View in documentation](modeling_mimi.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_mimi.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,     ) -> tupl...

[View in documentation](modeling_mimi.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...m...

[View in documentation](modeling_mimi.py_docs.md)

### `causal_mask`

Occurrences: 10

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_mimi.py_docs.md)

### `cluster_usage`

Occurrences: 2

Context: ...ype=torch.float32))         self.register_buffer("cluster_usage", torch.ones(config.codebook_size))         self....

[View in documentation](modeling_mimi.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ... embed = torch.zeros(config.codebook_size, config.codebook_dim)          self.codebook_size = config.codebook_si...

[View in documentation](modeling_mimi.py_docs.md)

### `codebook_size`

Occurrences: 11

Context: ...r().__init__()         embed = torch.zeros(config.codebook_size, config.codebook_dim)          self.codebook_size...

[View in documentation](modeling_mimi.py_docs.md)

### `codes_length`

Occurrences: 4

Context: ...ngTensor`  of shape `(batch_size, num_quantizers, codes_length)`, *optional*):         Discret code embeddings c...

[View in documentation](modeling_mimi.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ense. """PyTorch Mimi model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_mimi.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_mimi.py_docs.md)

### `configuration_mimi`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_mimi import MimiConfig   if is_flash_attn_available():...

[View in documentation](modeling_mimi.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...merate(self._mimiconv1d_layer_names):             conv_layer = self.get_submodule(layername)             setat...

[View in documentation](modeling_mimi.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...icCache, StaticCache from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import fla...

[View in documentation](modeling_mimi.py_docs.md)

### `current_cache`

Occurrences: 4

Context: ...   if padding_mode == "constant":                 current_cache = torch.zeros(                     batch_size,   ...

[View in documentation](modeling_mimi.py_docs.md)

### `current_scale`

Occurrences: 8

Context: ...n reversed(config.upsampling_ratios):             current_scale = scaling * config.num_filters             # Add ...

[View in documentation](modeling_mimi.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...layer_scale_initial_scale)   @auto_docstring(     custom_intro="""     The Mimi neural audio codec model.     ""...

[View in documentation](modeling_mimi.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_mimi.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_mimi.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from datasets import load_dataset         >>> from transformers...

[View in documentation](modeling_mimi.py_docs.md)

### `decode`

Occurrences: 13

Context: ...encodec.modeling_encodec.EncodecEuclideanCodebook.decode     def decode(self, embed_ind):         quantize...

[View in documentation](modeling_mimi.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...st_key_values` is used, optionally only the last `decoder_input_ids` have to be input (see                 `past_key_...

[View in documentation](modeling_mimi.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_mimi.py_docs.md)

### `decoder_outputs`

Occurrences: 10

Context: ...   embeddings = self.upsample(embeddings)         decoder_outputs = self.decoder_transformer(             embedding...

[View in documentation](modeling_mimi.py_docs.md)

### `decoder_past_key_values`

Occurrences: 18

Context: ...r past key value states given to this model).     decoder_past_key_values (`Cache`, *optional*):         Pre-computed hidde...

[View in documentation](modeling_mimi.py_docs.md)

### `decoder_transformer`

Occurrences: 2

Context: ...nfig.upsample_groups,             )          self.decoder_transformer = MimiTransformerModel(config)         self.decod...

[View in documentation](modeling_mimi.py_docs.md)

### `device_type`

Occurrences: 5

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_mimi.py_docs.md)

### `dilation_growth_rate`

Occurrences: 2

Context: ...= [MimiResnetBlock(config, current_scale, [config.dilation_growth_rate**j, 1])]             # Add downsampling layers   ...

[View in documentation](modeling_mimi.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...s,             attn_mask=causal_mask,             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modeling_mimi.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...ue_states = value_states.transpose(1, 2)          dropout_rate = self.attention_dropout if self.training else 0....

[View in documentation](modeling_mimi.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_mimi.py_docs.md)

### `embed`

Occurrences: 5

Context: ...float = 1e-5):         super().__init__()         embed = torch.zeros(config.codebook_size, config.codebo...

[View in documentation](modeling_mimi.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_mimi.py_docs.md)

### `embed_in`

Occurrences: 2

Context: ...n_states = hidden_states.permute(0, 2, 1)         embed_in = self.codebook.encode(hidden_states)         ret...

[View in documentation](modeling_mimi.py_docs.md)

### `embed_ind`

Occurrences: 10

Context: ...loat(), self.embed[None].float(), p=2)[0]         embed_ind = dists.argmin(dim=-1)         return embed_ind  ...

[View in documentation](modeling_mimi.py_docs.md)

### `embed_sum`

Occurrences: 2

Context: ...fig.codebook_size))         self.register_buffer("embed_sum", embed)         self._embed = None         self....

[View in documentation](modeling_mimi.py_docs.md)

### `encode`

Occurrences: 19

Context: ...    Discret code embeddings computed using `model.encode`.     audio_values (`torch.FloatTensor` of shape ...

[View in documentation](modeling_mimi.py_docs.md)

### `encodec_frame_rate`

Occurrences: 3

Context: ...ple = None         if config.frame_rate != config.encodec_frame_rate:             self.downsample = MimiConv1d(       ...

[View in documentation](modeling_mimi.py_docs.md)

### `encoded_frames`

Occurrences: 3

Context: ...els=per_layer_in_channels,             )          encoded_frames, encoder_past_key_values, padding_cache = self._e...

[View in documentation](modeling_mimi.py_docs.md)

### `encoded_lengths`

Occurrences: 5

Context: ...om the original padding mask.         """         encoded_lengths = self.get_encoded_length(padding_mask.sum(dim=-1...

[View in documentation](modeling_mimi.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ...nvert the padding mask to attention mask.         encoder_outputs = self.encoder_transformer(             embedding...

[View in documentation](modeling_mimi.py_docs.md)

### `encoder_past_key_values`

Occurrences: 18

Context: ...ues, obtained using the decoder part of Mimi.     encoder_past_key_values (`Cache`, *optional*):         Pre-computed hidde...

[View in documentation](modeling_mimi.py_docs.md)

### `encoder_transformer`

Occurrences: 2

Context: ...  self.encoder = MimiEncoder(config)         self.encoder_transformer = MimiTransformerModel(config)          self.down...

[View in documentation](modeling_mimi.py_docs.md)

### `extra_pad`

Occurrences: 4

Context: ...ax_pad = max(padding_left, padding_right)         extra_pad = 0         if length <= max_pad:             ext...

[View in documentation](modeling_mimi.py_docs.md)

### `extra_padding`

Occurrences: 6

Context: ...e + self.kernel_size - self.padding_total         extra_padding = ideal_length - input_length          if self.ca...

[View in documentation](modeling_mimi.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...= MimiModel.from_pretrained(model_id)         >>> feature_extractor = AutoFeatureExtractor.from_pretrained(model_id) ...

[View in documentation](modeling_mimi.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_mimi.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_mimi.py_docs.md)

### `forward`

Occurrences: 21

Context: ...e cached from the previous call to the MimiConv1d forward pass, given the padding size.     """      def __...

[View in documentation](modeling_mimi.py_docs.md)

### `frame_rate`

Occurrences: 7

Context: ...codebook_size = config.codebook_size         self.frame_rate = config.frame_rate         self.num_quantizers =...

[View in documentation](modeling_mimi.py_docs.md)

### `from`

Occurrences: 45

Context: ...e License. """PyTorch Mimi model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_mimi.py_docs.md)

### `from_args_num_layers`

Occurrences: 3

Context: ...ure correct number of layers for each arg         from_args_num_layers = {len(per_layer_padding), len(per_layer_padding_...

[View in documentation](modeling_mimi.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..._id = "kyutai/mimi"         >>> model = MimiModel.from_pretrained(model_id)         >>> feature_extractor = AutoFea...

[View in documentation](modeling_mimi.py_docs.md)

### `get_audio_codes_mask`

Occurrences: 1

Context: ...ut_length)          return output_length      def get_audio_codes_mask(self, padding_mask: torch.Tensor, padding_side: s...

[View in documentation](modeling_mimi.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_mimi.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_mimi.py_docs.md)

### `get_encoded_length`

Occurrences: 2

Context: ...rn codes, past_key_values, padding_cache      def get_encoded_length(self, input_length: torch.LongTensor) -> torch.Lo...

[View in documentation](modeling_mimi.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.encoder      def _enco...

[View in documentation](modeling_mimi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport _flash_attention_forward   logger = logging.get_logger(__name__)   @dataclass @auto_docstring class Mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_mimi.py_docs.md)

### `get_submodule`

Occurrences: 5

Context: ...onv1d_layer_names):             conv_layer = self.get_submodule(layername)             setattr(conv_layer, "layer...

[View in documentation](modeling_mimi.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...ation = config._attn_implementation          self.gradient_checkpointing = False         self.config = config      def for...

[View in documentation](modeling_mimi.py_docs.md)

### `head_dim`

Occurrences: 29

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_mimi.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_mimi.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we just need to keep the orig...

[View in documentation](modeling_mimi.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...nv1d(config, scaling * config.num_filters, config.hidden_size, config.last_kernel_size)]          self.layers =...

[View in documentation](modeling_mimi.py_docs.md)

### `hidden_states`

Occurrences: 124

Context: ...cache = [None] * num_layers      def update(self, hidden_states: torch.Tensor, layer_idx: int):         """      ...

[View in documentation](modeling_mimi.py_docs.md)

### `ideal_length`

Occurrences: 4

Context: ... torch.ceil(n_frames).to(torch.int64) - 1         ideal_length = n_frames * self.stride + self.kernel_size - sel...

[View in documentation](modeling_mimi.py_docs.md)

### `in_channels`

Occurrences: 13

Context: ... = self.per_layer_padding_mode[layer_idx]         in_channels = self.per_layer_in_channels[layer_idx]          ...

[View in documentation](modeling_mimi.py_docs.md)

### `in_chs`

Occurrences: 2

Context: ...merate(zip(kernel_sizes, dilations)):             in_chs = dim if i == 0 else hidden             out_chs =...

[View in documentation](modeling_mimi.py_docs.md)

### `initial_scale`

Occurrences: 2

Context: ..._()         channels = config.hidden_size         initial_scale = config.layer_scale_initial_scale         self.s...

[View in documentation](modeling_mimi.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mimi.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_mimi.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...fp32. (MimiRMSNorm handles it correctly)          input_dtype = query_states.dtype         device_type = query_...

[View in documentation](modeling_mimi.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_mimi.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...sed, the user can optionally input only the last `input_ids` (those that don't                 have their pas...

[View in documentation](modeling_mimi.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...          self.mlp = MimiMLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_mimi.py_docs.md)

### `input_length`

Occurrences: 9

Context: ...dded[..., :end]      def _get_output_length(self, input_length: torch.LongTensor) -> torch.LongTensor:         "...

[View in documentation](modeling_mimi.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "mimi"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_mimi.py_docs.md)

### `input_proj`

Occurrences: 4

Context: ...r _ in range(self.num_quantizers)])          self.input_proj = None         self.output_proj = None         if...

[View in documentation](modeling_mimi.py_docs.md)

### `input_values`

Occurrences: 12

Context: ...base_model_prefix = "mimi"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modeling_mimi.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size, bias=False)         self.fc2 = nn.Linear(config....

[View in documentation](modeling_mimi.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...a->Mimi class MimiRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_mimi.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_mimi.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_mimi.py_docs.md)

### `is_causal`

Occurrences: 7

Context: ...gs = config.max_position_embeddings          self.is_causal = True         self.scaling = 1 / math.sqrt(confi...

[View in documentation](modeling_mimi.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mimi.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_mimi.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_mimi.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_mimi.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...nn.Conv1d, nn.ConvTranspose1d)):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_mimi.py_docs.md)

### `kernel_size`

Occurrences: 31

Context: ...channels: int,         out_channels: int,         kernel_size: int,         stride: int = 1,         dilation: ...

[View in documentation](modeling_mimi.py_docs.md)

### `kernel_sizes`

Occurrences: 4

Context: ...s: list[int]):         super().__init__()         kernel_sizes = (config.residual_kernel_size, 1)         if len...

[View in documentation](modeling_mimi.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_mimi.py_docs.md)

### `key_states`

Occurrences: 36

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_mimi.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  If `past_key_values` are used,...

[View in documentation](modeling_mimi.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_mimi.py_docs.md)

### `last_kernel_size`

Occurrences: 2

Context: ... * config.num_filters, config.hidden_size, config.last_kernel_size)]          self.layers = nn.ModuleList(model)    ...

[View in documentation](modeling_mimi.py_docs.md)

### `layer_idx`

Occurrences: 32

Context: ...    def update(self, hidden_states: torch.Tensor, layer_idx: int):         """         Updates the padding ca...

[View in documentation](modeling_mimi.py_docs.md)

### `layer_name`

Occurrences: 6

Context: ...gth = input_length          # encoder         for layer_name in self.encoder._mimiconv1d_layer_names:         ...

[View in documentation](modeling_mimi.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_mimi.py_docs.md)

### `layer_padding_cache`

Occurrences: 2

Context: ...causal and padding_cache is not None:             layer_padding_cache = padding_cache.update(hidden_states, self.layer_...

[View in documentation](modeling_mimi.py_docs.md)

### `layer_scale_initial_scale`

Occurrences: 2

Context: ...config.hidden_size         initial_scale = config.layer_scale_initial_scale         self.scale = nn.Parameter(torch.full((cha...

[View in documentation](modeling_mimi.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...       ```python         >>> from datasets import load_dataset         >>> from transformers import AutoFeatureE...

[View in documentation](modeling_mimi.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: MimiConfig     base_model_prefix = "mimi"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_mimi.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...s import Cache, DynamicCache, StaticCache from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_mimi.py_docs.md)

### `math`

Occurrences: 5

Context: ...er the License. """PyTorch Mimi model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_mimi.py_docs.md)

### `max_num_quantizers`

Occurrences: 4

Context: ... self.frame_rate = config.frame_rate         self.max_num_quantizers = config.num_quantizers          self.num_semanti...

[View in documentation](modeling_mimi.py_docs.md)

### `max_pad`

Occurrences: 3

Context: ...ad(hidden_states, paddings, mode, value)          max_pad = max(padding_left, padding_right)         extra_...

[View in documentation](modeling_mimi.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_mimi.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_mimi.py_docs.md)

### `mlp_layer_scale`

Occurrences: 2

Context: ...layer_scale = MimiLayerScale(config)         self.mlp_layer_scale = MimiLayerScale(config)      def forward(       ...

[View in documentation](modeling_mimi.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...ataset["train"]["audio"][0]["array"]          >>> model_id = "kyutai/mimi"         >>> model = MimiModel.fro...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...alse)      # Copied from transformers.models.clip.modeling_clip.CLIPMLP.forward     def forward(self, hidden_stat...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_encodec`

Occurrences: 6

Context: ...v)      # Copied from transformers.models.encodec.modeling_encodec.EncodecConv1d._get_extra_padding_for_conv1d     d...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_gemma`

Occurrences: 3

Context: ...ad_dim)   # copied from transformers.models.gemma.modeling_gemma.GemmaAttention with Gemma->Mimi # no longer copie...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_llama`

Occurrences: 4

Context: ...ale * x   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Mimi class MimiR...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_opt`

Occurrences: 1

Context: ...ant to change padding behavior, you should read [`modeling_opt._prepare_decoder_attention_mask`]                ...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_mimi.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_mimi.py_docs.md)

### `n_frames`

Occurrences: 8

Context: ...         length = hidden_states.shape[-1]         n_frames = (length - self.kernel_size + self.padding_total...

[View in documentation](modeling_mimi.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...Selected in the range `[0,                 config.n_positions - 1]`.                  [What are position IDs?](...

[View in documentation](modeling_mimi.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_mimi.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_mimi.py_docs.md)

### `norm_eps`

Occurrences: 2

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.norm_eps)         self.post_attention_layernorm = nn.Layer...

[View in documentation](modeling_mimi.py_docs.md)

### `num_acoustic_quantizers`

Occurrences: 2

Context: ...ers = config.num_semantic_quantizers         self.num_acoustic_quantizers = config.num_quantizers - config.num_semantic_qua...

[View in documentation](modeling_mimi.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_mimi.py_docs.md)

### `num_codebooks`

Occurrences: 1

Context: ...ns:             `codebook` of shape `[batch_size, num_codebooks, frames]`, the discrete encoded codes for the inp...

[View in documentation](modeling_mimi.py_docs.md)

### `num_filters`

Occurrences: 6

Context: ...[MimiConv1d(config, config.audio_channels, config.num_filters, config.kernel_size)]         scaling = 1        ...

[View in documentation](modeling_mimi.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_mimi.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`MimiTransformerLayer`]...

[View in documentation](modeling_mimi.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modeling_mimi.py_docs.md)

### `num_key_value_heads`

Occurrences: 15

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_mimi.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...     """      def __init__(         self,         num_layers: int,         per_layer_padding: list[int],      ...

[View in documentation](modeling_mimi.py_docs.md)

### `num_quantizers`

Occurrences: 45

Context: ...codes (`torch.LongTensor`  of shape `(batch_size, num_quantizers, codes_length)`, *optional*):         Discret cod...

[View in documentation](modeling_mimi.py_docs.md)

### `num_residual_layers`

Occurrences: 2

Context: ...residual layers             for j in range(config.num_residual_layers):                 mimiconv1d_layer_names.extend([...

[View in documentation](modeling_mimi.py_docs.md)

### `num_semantic_quantizers`

Occurrences: 12

Context: ..._quantizers = config.num_quantizers          self.num_semantic_quantizers = config.num_semantic_quantizers         self.num...

[View in documentation](modeling_mimi.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_mimi.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...ng_mask is None:             padding_mask = torch.ones_like(input_values).bool()          if use_streaming an...

[View in documentation](modeling_mimi.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_mimi.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_mimi.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...        config,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modeling_mimi.py_docs.md)

### `out_chs`

Occurrences: 2

Context: ...   in_chs = dim if i == 0 else hidden             out_chs = dim if i == len(kernel_sizes) - 1 else hidden  ...

[View in documentation](modeling_mimi.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...d             all_indices.append(indices)         out_indices = torch.stack(all_indices)         return out_ind...

[View in documentation](modeling_mimi.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_mimi.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mimi.py_docs.md)

### `output_length`

Occurrences: 8

Context: ...ding_left + padding_right          # conv         output_length = (             input_length + 2 * self.conv.padd...

[View in documentation](modeling_mimi.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...s)])          self.input_proj = None         self.output_proj = None         if config.vector_quantization_hidd...

[View in documentation](modeling_mimi.py_docs.md)

### `pad_mode`

Occurrences: 10

Context: ...lation: int = 1,         groups: int = 1,         pad_mode: Optional[str] = None,         bias: bool = True,...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_cache`

Occurrences: 35

Context: ...     raise NotImplementedError(                 "`padding_cache` is not supported for convolutions using other th...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_left`

Occurrences: 10

Context: ...ding_right = self.padding_total // 2         self.padding_left = self.padding_total - self.padding_right      de...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_mask`

Occurrences: 21

Context: ...orch.Tensor,         num_quantizers: int,         padding_mask: int,         past_key_values: Optional[Cache] = ...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_mode`

Occurrences: 3

Context: ...dding = self.per_layer_padding[layer_idx]         padding_mode = self.per_layer_padding_mode[layer_idx]         ...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_right`

Occurrences: 13

Context: ...ric padding required for odd strides         self.padding_right = self.padding_total // 2         self.padding_le...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...udio_codes_mask(self, padding_mask: torch.Tensor, padding_side: str = "right"):         """         Get the mask...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_states`

Occurrences: 3

Context: ...ate the cache         if padding > 0:             padding_states = hidden_states[:, :, -padding:]         else:   ...

[View in documentation](modeling_mimi.py_docs.md)

### `padding_total`

Occurrences: 15

Context: ..., persistent=False)         self.register_buffer("padding_total", kernel_size - stride, persistent=False)        ...

[View in documentation](modeling_mimi.py_docs.md)

### `past_key_values`

Occurrences: 69

Context: ...nsformer.         This typically consists in the `past_key_values` returned by the model at a previous stage of dec...

[View in documentation](modeling_mimi.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_mimi.py_docs.md)

### `per_layer_in_channels`

Occurrences: 11

Context: ...       per_layer_padding_mode: list[str],         per_layer_in_channels: list[int],     ):         # ensure correct numbe...

[View in documentation](modeling_mimi.py_docs.md)

### `per_layer_is_init`

Occurrences: 1

Context: ..._in_channels = per_layer_in_channels         self.per_layer_is_init = [True] * num_layers          self.padding_cache...

[View in documentation](modeling_mimi.py_docs.md)

### `per_layer_padding`

Occurrences: 11

Context: ..._(         self,         num_layers: int,         per_layer_padding: list[int],         per_layer_padding_mode: list[...

[View in documentation](modeling_mimi.py_docs.md)

### `per_layer_padding_mode`

Occurrences: 12

Context: ...nt,         per_layer_padding: list[int],         per_layer_padding_mode: list[str],         per_layer_in_channels: list[i...

[View in documentation](modeling_mimi.py_docs.md)

### `position_ids`

Occurrences: 30

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_mimi.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_mimi.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_mimi.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_encoder(self):         return self...

[View in documentation](modeling_mimi.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_mimi.py_docs.md)

### `q_len`

Occurrences: 19

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_mimi.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...: {self.num_heads})."             )          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_mimi.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_mimi.py_docs.md)

### `quantize`

Occurrences: 9

Context: ...lon)[:, None]         return self._embed      def quantize(self, hidden_states):         # Projects each vec...

[View in documentation](modeling_mimi.py_docs.md)

### `quantized_out`

Occurrences: 9

Context: ...K, T] to the quantized representation."""         quantized_out = torch.tensor(0.0, device=codes.device)         ...

[View in documentation](modeling_mimi.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_mimi.py_docs.md)

### `query_states`

Occurrences: 29

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_mimi.py_docs.md)

### `raw_audio`

Occurrences: 1

Context: ...model_id)          >>> inputs = feature_extractor(raw_audio=audio_sample, return_tensors="pt")          >>> o...

[View in documentation](modeling_mimi.py_docs.md)

### `register_buffer`

Occurrences: 8

Context: ... * dilation + 1, dtype=torch.int64)          self.register_buffer("stride", stride, persistent=False)         self....

[View in documentation](modeling_mimi.py_docs.md)

### `remove_weight_norm`

Occurrences: 4

Context: ...ght_norm          weight_norm(self.conv)      def remove_weight_norm(self):         nn.utils.remove_weight_norm(self.c...

[View in documentation](modeling_mimi.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_mimi.py_docs.md)

### `repeat_kv`

Occurrences: 6

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_mimi.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ....Parameter(torch.full((channels,), initial_scale, requires_grad=True))      def forward(self, x: torch.Tensor):  ...

[View in documentation](modeling_mimi.py_docs.md)

### `residual_kernel_size`

Occurrences: 1

Context: ...super().__init__()         kernel_sizes = (config.residual_kernel_size, 1)         if len(kernel_sizes) != len(dilations...

[View in documentation](modeling_mimi.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_mimi.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nputs = feature_extractor(raw_audio=audio_sample, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_mimi.py_docs.md)

### `right`

Occurrences: 7

Context: ...his is the case, we insert extra 0 padding to the right before the reflection happens.         """       ...

[View in documentation](modeling_mimi.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_mimi.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_mimi.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_mimi.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_mimi.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...en_size, bias=config.attention_bias)         self.rotary_emb = MimiRotaryEmbedding(config)         self.slidin...

[View in documentation](modeling_mimi.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_mimi.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ...  Mimi attention module using torch.nn.functional.scaled_dot_product_attention. This module inherits from     `MimiAttention` as...

[View in documentation](modeling_mimi.py_docs.md)

### `segment_length`

Occurrences: 1

Context: ...lues (`torch.FloatTensor`  of shape `(batch_size, segment_length)`, *optional*):         Decoded audio values, obt...

[View in documentation](modeling_mimi.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = MIMI_ATTENTION_CLASSES[config._attn_implementat...

[View in documentation](modeling_mimi.py_docs.md)

### `self_attn_layer_scale`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.self_attn_layer_scale = MimiLayerScale(config)         self.mlp_layer_s...

[View in documentation](modeling_mimi.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_mimi.py_docs.md)

### `semantic_residual_vector_quantizer`

Occurrences: 3

Context: ...rs - config.num_semantic_quantizers          self.semantic_residual_vector_quantizer = MimiResidualVectorQuantizer(config, self.num_se...

[View in documentation](modeling_mimi.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_mimi.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...he input to have the shape         # batch_size x seq_length x head_dim x hidden_dim         # therefore we ju...

[View in documentation](modeling_mimi.py_docs.md)

### `sequence_length`

Occurrences: 13

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, sequence_length)`, *optional*):         Decoded audio values, obt...

[View in documentation](modeling_mimi.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...ry_emb = MimiRotaryEmbedding(config)         self.sliding_window = config.sliding_window  # Ignore copy      def f...

[View in documentation](modeling_mimi.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _no_split_modules = ["MimiDecoderLayer...

[View in documentation](modeling_mimi.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_mimi.py_docs.md)

### `torch`

Occurrences: 158

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers`

Occurrences: 18

Context: ....remove_weight_norm(self.conv)      # Copied from transformers.models.encodec.modeling_encodec.EncodecConv1d._ge...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP.forward`

Occurrences: 1

Context: ...onfig.hidden_size, bias=False)      # Copied from transformers.models.clip.modeling_clip.CLIPMLP.forward     def forward(self, hidden_states: torch.Tensor...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecConv1d._get_extra_padding_for_conv1d`

Occurrences: 1

Context: ....remove_weight_norm(self.conv)      # Copied from transformers.models.encodec.modeling_encodec.EncodecConv1d._get_extra_padding_for_conv1d     def _get_extra_padding_for_conv1d(         se...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecConv1d._pad1d`

Occurrences: 1

Context: ...gth - length      @staticmethod     # Copied from transformers.models.encodec.modeling_encodec.EncodecConv1d._pad1d     def _pad1d(hidden_states: torch.Tensor, paddi...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecDecoder.forward`

Occurrences: 1

Context: ....layers = nn.ModuleList(model)      # Copied from transformers.models.encodec.modeling_encodec.EncodecDecoder.forward     def forward(self, hidden_states):         for...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.decode`

Occurrences: 1

Context: ...:-1])         return embed_ind      # Copied from transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.decode     def decode(self, embed_ind):         quantize...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.encode`

Occurrences: 1

Context: ...m=-1)         return embed_ind      # Copied from transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.encode     def encode(self, hidden_states):         shap...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecVectorQuantization`

Occurrences: 1

Context: ...lf.embed)         return quantize   # Copied from transformers.models.encodec.modeling_encodec.EncodecVectorQuantization with Encodec->Mimi class MimiVectorQuantization(n...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaAttention`

Occurrences: 1

Context: ...ue_heads * n_rep, slen, head_dim)   # copied from transformers.models.gemma.modeling_gemma.GemmaAttention with Gemma->Mimi # no longer copied after attenti...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaFlashAttention2`

Occurrences: 1

Context: ...put, attn_weights   # NO LONGER EXIST Copied from transformers.models.gemma.modeling_gemma.GemmaFlashAttention2 with Gemma->Mimi # TODO cyril: modular class Mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaSdpaAttention`

Occurrences: 1

Context: ...put, attn_weights   # NO LONGER EXIST Copied from transformers.models.gemma.modeling_gemma.GemmaSdpaAttention with Gemma->Mimi # TODO cyril: modular class Mimi...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...r):         return self.scale * x   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Mimi class MimiRotaryEmbedding(nn.Mod...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_mimi.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_mimi.py_docs.md)

### `trim_right_ratio`

Occurrences: 6

Context: ...self.causal = config.use_causal_conv         self.trim_right_ratio = config.trim_right_ratio         self.conv = nn....

[View in documentation](modeling_mimi.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mimi.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_mimi.py_docs.md)

### `update`

Occurrences: 6

Context: ...self.padding_cache = [None] * num_layers      def update(self, hidden_states: torch.Tensor, layer_idx: int...

[View in documentation](modeling_mimi.py_docs.md)

### `upsample_groups`

Occurrences: 1

Context: ...        bias=False,                 groups=config.upsample_groups,             )          self.decoder_transformer ...

[View in documentation](modeling_mimi.py_docs.md)

### `upsampling_ratios`

Occurrences: 3

Context: ... audio scale         for ratio in reversed(config.upsampling_ratios):             current_scale = scaling * config.nu...

[View in documentation](modeling_mimi.py_docs.md)

### `use_cache`

Occurrences: 36

Context: ... the model at a previous stage of decoding, when `use_cache=True` or `config.use_cache=True`.          The mo...

[View in documentation](modeling_mimi.py_docs.md)

### `use_causal_conv`

Occurrences: 2

Context: ...  super().__init__()         self.causal = config.use_causal_conv         self.pad_mode = config.pad_mode if pad_mo...

[View in documentation](modeling_mimi.py_docs.md)

### `use_conv_shortcut`

Occurrences: 1

Context: ...f.block = nn.ModuleList(block)          if config.use_conv_shortcut:             self.shortcut = MimiConv1d(config, d...

[View in documentation](modeling_mimi.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.gradient_checkpointing and self....

[View in documentation](modeling_mimi.py_docs.md)

### `use_streaming`

Occurrences: 6

Context: ... Optional[MimiConv1dPaddingCache] = None,         use_streaming: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mimi.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...            is_causal=self.is_causal,             use_top_left_mask=self._flash_attn_uses_top_left_mask,         )   ...

[View in documentation](modeling_mimi.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_mimi.py_docs.md)

### `value_states`

Occurrences: 31

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modeling_mimi.py_docs.md)

### `vector_quantization_hidden_dimension`

Occurrences: 3

Context: ...        self.output_proj = None         if config.vector_quantization_hidden_dimension != config.hidden_size:             self.input_pro...

[View in documentation](modeling_mimi.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_mimi.py_docs.md)

### `weight_norm`

Occurrences: 12

Context: ...g_right      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_mimi.py_docs.md)

