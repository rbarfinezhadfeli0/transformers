# Keywords: modular_janus.py

**File**: `src/transformers/models/janus/modular_janus.py`
**Keywords extracted**: 358

---

## Keyword Index

### `ACT2FN`

Occurrences: 5

Context: ...rt BlipImageProcessor  from ...activations import ACT2FN from ...cache_utils import Cache from ...configur...

[View in documentation](modular_janus.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_janus.py_docs.md)

### `AutoConfig`

Occurrences: 5

Context: ...    logging, ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..blip_2.modeling_blip_2 import B...

[View in documentation](modular_janus.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ... ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..blip_2.modeling_blip_2 import Blip2VisionM...

[View in documentation](modular_janus.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...rOnlyOutput from ...image_processing_utils import BatchFeature, get_size_dict from ...image_transforms import co...

[View in documentation](modular_janus.py_docs.md)

### `Blip2VisionModel`

Occurrences: 2

Context: ...g, AutoModel from ..blip_2.modeling_blip_2 import Blip2VisionModel from ..chameleon.configuration_chameleon import C...

[View in documentation](modular_janus.py_docs.md)

### `BlipImageProcessor`

Occurrences: 2

Context: ...sformers.models.blip.image_processing_blip import BlipImageProcessor  from ...activations import ACT2FN from ...cache_...

[View in documentation](modular_janus.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...sion_available,     logging, ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..blip_2.modeling_bli...

[View in documentation](modular_janus.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_janus.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...License.  import copy from collections.abc import Callable, Iterable from dataclasses import dataclass from ...

[View in documentation](modular_janus.py_docs.md)

### `ChameleonVQVAEConfig`

Occurrences: 2

Context: ...l from ..chameleon.configuration_chameleon import ChameleonVQVAEConfig from ..chameleon.modeling_chameleon import (     ...

[View in documentation](modular_janus.py_docs.md)

### `ChannelDimension`

Occurrences: 37

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](modular_janus.py_docs.md)

### `ClassifierFreeGuidanceLogitsProcessor`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import ClassifierFreeGuidanceLogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessor...

[View in documentation](modular_janus.py_docs.md)

### `FloatTensor`

Occurrences: 18

Context: ...utput):     r"""     decoded_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size,...

[View in documentation](modular_janus.py_docs.md)

### `GenerateDecoderOnlyOutput`

Occurrences: 2

Context: ...gitsProcessorList from ...generation.utils import GenerateDecoderOnlyOutput from ...image_processing_utils import BatchFeatur...

[View in documentation](modular_janus.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ion import ClassifierFreeGuidanceLogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessorList from ...gene...

[View in documentation](modular_janus.py_docs.md)

### `GenerationMode`

Occurrences: 3

Context: ...fierFreeGuidanceLogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessorList from ...generation.utils imp...

[View in documentation](modular_janus.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...nfig, block_in)          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=block_in, eps=1e-6, a...

[View in documentation](modular_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_janus.py_docs.md)

### `IdeficsBaseModelOutputWithPast`

Occurrences: 2

Context: ...antizer, ) from ..idefics.modeling_idefics import IdeficsBaseModelOutputWithPast, IdeficsCausalLMOutputWithPast from ..llama.model...

[View in documentation](modular_janus.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](modular_janus.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import ImagesKwargs, Unpack from ...utils import (     TensorType,   ...

[View in documentation](modular_janus.py_docs.md)

### `JanusBaseModelOutputWithPast`

Occurrences: 2

Context: ..._loss: Optional[torch.FloatTensor] = None   class JanusBaseModelOutputWithPast(IdeficsBaseModelOutputWithPast):     pass   class...

[View in documentation](modular_janus.py_docs.md)

### `JanusCausalLMOutputWithPast`

Occurrences: 2

Context: ...IdeficsBaseModelOutputWithPast):     pass   class JanusCausalLMOutputWithPast(IdeficsCausalLMOutputWithPast):     pass   class ...

[View in documentation](modular_janus.py_docs.md)

### `JanusConfig`

Occurrences: 7

Context: ...tn_resolutions         del self.attn_type   class JanusConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_janus.py_docs.md)

### `JanusForConditionalGeneration`

Occurrences: 4

Context: ...:      ```python     >>> from transformers import JanusForConditionalGeneration, JanusConfig, JanusVisionConfig, JanusVQVAEConfig...

[View in documentation](modular_janus.py_docs.md)

### `JanusImageProcessor`

Occurrences: 2

Context: ...fter resizing.     """      min_size: int   class JanusImageProcessor(BlipImageProcessor):     r"""     Constructs a JA...

[View in documentation](modular_janus.py_docs.md)

### `JanusImageProcessorKwargs`

Occurrences: 2

Context: ...else:             return generated_tokens   class JanusImageProcessorKwargs(ImagesKwargs, total=False):     r"""     min_size...

[View in documentation](modular_janus.py_docs.md)

### `JanusModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`JanusModel`]. It is used to instantiate an     Janus model a...

[View in documentation](modular_janus.py_docs.md)

### `JanusPreTrainedModel`

Occurrences: 4

Context: ...uper().__init__(**kwargs)   @auto_docstring class JanusPreTrainedModel(PreTrainedModel):     config: JanusConfig     bas...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAE`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class JanusVQVAE(ChameleonVQVAE):     _no_split_modules = [       ...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEAlignerMLP`

Occurrences: 2

Context: ...put(decoded_pixel_values, embedding_loss)   class JanusVQVAEAlignerMLP(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEAttnBlock`

Occurrences: 5

Context: ...ameleonVQVAEEncoderResnetBlock):     pass   class JanusVQVAEAttnBlock(ChameleonVQVAEEncoderAttnBlock):     pass   class...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEConfig`

Occurrences: 16

Context: ... self.num_image_tokens = num_image_tokens   class JanusVQVAEConfig(ChameleonVQVAEConfig):     r"""     This is the c...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEConvDownsample`

Occurrences: 2

Context: ...ChameleonVQVAEEncoderAttnBlock):     pass   class JanusVQVAEConvDownsample(ChameleonVQVAEEncoderConvDownsample):     pass   ...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEConvUpsample`

Occurrences: 2

Context: ...leonVQVAEEncoderConvDownsample):     pass   class JanusVQVAEConvUpsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEDecoder`

Occurrences: 2

Context: ...n_state)         return last_hidden_state   class JanusVQVAEDecoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEEncoder`

Occurrences: 1

Context: ...dden_states)         return hidden_states   class JanusVQVAEEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JanusVQVAEHead(nn.Module):     """Head used for sampling tokens ...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEMidBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class JanusVQVAEMidBlock(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEOutput`

Occurrences: 2

Context: ... Janus VQ-VAE mode model outputs.     """ ) class JanusVQVAEOutput(ModelOutput):     r"""     decoded_pixel_values (...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEResnetBlock`

Occurrences: 6

Context: ...uous()          return hidden_state_quant   class JanusVQVAEResnetBlock(ChameleonVQVAEEncoderResnetBlock):     pass   cla...

[View in documentation](modular_janus.py_docs.md)

### `JanusVQVAEVectorQuantizer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JanusVQVAEVectorQuantizer(ChameleonVQVAEVectorQuantizer):     def __init__(...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionAlignerMLP`

Occurrences: 2

Context: ...self.encoder = JanusVisionEncoder(config)   class JanusVisionAlignerMLP(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionAttention`

Occurrences: 2

Context: ...s + pos_embeds          return embeddings   class JanusVisionAttention(nn.Module):     """Attention Class for Janus Visi...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionConfig`

Occurrences: 17

Context: ...get_logger(__name__)  # General docstring   class JanusVisionConfig(SiglipVisionConfig):     r"""     This is the con...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionEmbeddings`

Occurrences: 1

Context: ...(IdeficsCausalLMOutputWithPast):     pass   class JanusVisionEmbeddings(SiglipVisionEmbeddings):     def forward(self, pi...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionEncoder`

Occurrences: 2

Context: ...        self.mlp = JanusVisionMLP(config)   class JanusVisionEncoder(SiglipEncoder):     def __init__(self, config: Ja...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionEncoderLayer`

Occurrences: 3

Context: ...ue     _no_split_modules = ["LlamaDecoderLayer", "JanusVisionEncoderLayer"]     _skip_keys_device_placement = ["past_key_va...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionMLP`

Occurrences: 2

Context: ...tput)         return output, attn_weights   class JanusVisionMLP(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modular_janus.py_docs.md)

### `JanusVisionModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`JanusVisionModel`]. It is used to instantiate a     `JanusVisionMo...

[View in documentation](modular_janus.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ... > 0 else nn.Identity()          self.q_norm = nn.LayerNorm(self.embed_dim) if qk_norm else nn.Identity()    ...

[View in documentation](modular_janus.py_docs.md)

### `LlamaConfig`

Occurrences: 4

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](modular_janus.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["LlamaDecoderLayer", "JanusVisionEncoderLayer"]     _skip_keys_devic...

[View in documentation](modular_janus.py_docs.md)

### `LogitsProcessorList`

Occurrences: 3

Context: ...LogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessorList from ...generation.utils import GenerateDecoderOn...

[View in documentation](modular_janus.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ... def get_codebook_entry(self, image_tokens: torch.LongTensor) -> torch.FloatTensor:         batch_size = image...

[View in documentation](modular_janus.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...cess_arguments, ) from ...modeling_outputs import ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_janus.py_docs.md)

### `ModuleList`

Occurrences: 9

Context: ...super().__init__(config)         self.layers = nn.ModuleList([JanusVisionEncoderLayer(config) for _ in range(c...

[View in documentation](modular_janus.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...          image = to_numpy_array(image)  # Ensure NumPy format              if do_normalize:             ...

[View in documentation](modular_janus.py_docs.md)

### `Optional`

Occurrences: 54

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modular_janus.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...generation import ClassifierFreeGuidanceL...

[View in documentation](modular_janus.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ImagesKwargs, Unp...

[View in documentation](modular_janus.py_docs.md)

### `SiglipEncoder`

Occurrences: 2

Context: ...VisionConfig from ..siglip.modeling_siglip import SiglipEncoder, SiglipEncoderLayer, SiglipVisionEmbeddings   if ...

[View in documentation](modular_janus.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 2

Context: ...om ..siglip.modeling_siglip import SiglipEncoder, SiglipEncoderLayer, SiglipVisionEmbeddings   if is_vision_available(...

[View in documentation](modular_janus.py_docs.md)

### `SiglipModel`

Occurrences: 1

Context: ...This is necessary for backward compatibility, see SiglipModel initialization         self.vision_model = JanusV...

[View in documentation](modular_janus.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...forward from ..siglip.configuration_siglip import SiglipVisionConfig from ..siglip.modeling_siglip import SiglipEncode...

[View in documentation](modular_janus.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 2

Context: ..._siglip import SiglipEncoder, SiglipEncoderLayer, SiglipVisionEmbeddings   if is_vision_available():     import PIL  logge...

[View in documentation](modular_janus.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...t ImagesKwargs, Unpack from ...utils import (     TensorType,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modular_janus.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     TransformersKwargs,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modular_janus.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ...fig = text_config         else:             raise ValueError(                 f"Invalid type for `text_config`...

[View in documentation](modular_janus.py_docs.md)

### `__init__`

Occurrences: 40

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](modular_janus.py_docs.md)

### `activation_fn`

Occurrences: 8

Context: ...nfig.hidden_size * config.mlp_ratio)         self.activation_fn = ACT2FN[config.hidden_act]  # Gelu act         s...

[View in documentation](modular_janus.py_docs.md)

### `attention_bias`

Occurrences: 7

Context: ...mensionality to embedding dimensionality.         attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_janus.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ...     The size (resolution) of each image.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_janus.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_janus.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_janus.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_janus.py_docs.md)

### `attn_resolutions`

Occurrences: 1

Context: ...dim          del self.resolution         del self.attn_resolutions         del self.attn_type   class JanusConfig(Pr...

[View in documentation](modular_janus.py_docs.md)

### `attn_type`

Occurrences: 1

Context: ...       del self.attn_resolutions         del self.attn_type   class JanusConfig(PreTrainedConfig):     r"""  ...

[View in documentation](modular_janus.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_janus.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...ort (     TensorType,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modular_janus.py_docs.md)

### `background_color`

Occurrences: 20

Context: ...e         if image_mean is None:             self.background_color = (127, 127, 127)         else:             self....

[View in documentation](modular_janus.py_docs.md)

### `base_channels`

Occurrences: 13

Context: ...o 3):             Number of out channels.         base_channels (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_janus.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...   """      model_type = "janus_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_janus.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: JanusConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modular_janus.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...oded_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):        ...

[View in documentation](modular_janus.py_docs.md)

### `block_in`

Occurrences: 19

Context: ...()             attn = nn.ModuleList()             block_in = base_channels * in_channel_multiplier[i_level] ...

[View in documentation](modular_janus.py_docs.md)

### `block_out`

Occurrences: 6

Context: ...nels * in_channel_multiplier[i_level]             block_out = base_channels * channel_multiplier[i_level]    ...

[View in documentation](modular_janus.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...size:, :] != generation_config.generation_kwargs["boi_token_id"]         )         input_tokens[batch_size:, :]....

[View in documentation](modular_janus.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...del_inputs(             inputs, generation_config.bos_token_id, model_kwargs         )         dtype, device = i...

[View in documentation](modular_janus.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...t_key_values"] = self._get_cache(                 cache_implementation=generation_config.cache_implementation or "static...

[View in documentation](modular_janus.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_janus.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...cessor  from ...activations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_janus.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     is_visi...

[View in documentation](modular_janus.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...skip_keys_device_placement = ["past_key_values", "causal_mask"]     _supports_flash_attn = True     _supports_s...

[View in documentation](modular_janus.py_docs.md)

### `channel_multiplier`

Occurrences: 12

Context: ... to 128):             Base channel count.         channel_multiplier (`list[int]`, *optional*, defaults to `[1, 1, 2, ...

[View in documentation](modular_janus.py_docs.md)

### `channels_first`

Occurrences: 7

Context: ...put image. Can be one of:                     - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](modular_janus.py_docs.md)

### `channels_last`

Occurrences: 7

Context: ...s, height, width) format.                     - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](modular_janus.py_docs.md)

### `codebook_entry`

Occurrences: 2

Context: ...pe `{image_tokens.shape}`."             )         codebook_entry = self.quantize.get_codebook_entry(image_tokens) ...

[View in documentation](modular_janus.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import copy from collections.abc import Callable, Iterable from dataclasses import...

[View in documentation](modular_janus.py_docs.md)

### `configuration_chameleon`

Occurrences: 1

Context: ...g_blip_2 import Blip2VisionModel from ..chameleon.configuration_chameleon import ChameleonVQVAEConfig from ..chameleon.mode...

[View in documentation](modular_janus.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ...lama import eager_attention_forward from ..siglip.configuration_siglip import SiglipVisionConfig from ..siglip.modeling_...

[View in documentation](modular_janus.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modular_janus.py_docs.md)

### `conv_in`

Occurrences: 4

Context: ...tiplier = config.channel_multiplier          self.conv_in = torch.nn.Conv2d(in_channels, base_channels, ker...

[View in documentation](modular_janus.py_docs.md)

### `conv_out`

Occurrences: 4

Context: ...els=block_in, eps=1e-6, affine=True)         self.conv_out = torch.nn.Conv2d(             block_in,         ...

[View in documentation](modular_janus.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...imag...

[View in documentation](modular_janus.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modular_janus.py_docs.md)

### `curr_res`

Occurrences: 1

Context: ...nnels          # compute in_ch_mult, block_in and curr_res at lowest res         block_in = base_channels * ...

[View in documentation](modular_janus.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ignment = False   @dataclass @auto_docstring(     custom_intro="""     Base class for Janus VQ-VAE mode model ou...

[View in documentation](modular_janus.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...or: Union[int, tuple[int, int, int]] = 0,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](modular_janus.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...import Callable, Iterable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modular_janus.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...om collections.abc import Callable, Iterable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_janus.py_docs.md)

### `decode`

Occurrences: 3

Context: ...he VQVAE model.         self.post_init()      def decode(self, image_tokens: torch.LongTensor) -> torch.Fl...

[View in documentation](modular_janus.py_docs.md)

### `decode_image_tokens`

Occurrences: 1

Context: ...ixel_values          return model_inputs      def decode_image_tokens(self, image_tokens: torch.Tensor):         """   ...

[View in documentation](modular_janus.py_docs.md)

### `decoded_image`

Occurrences: 4

Context: ...sponding to the input images.         """         decoded_image = self.model.vqmodel.decode(image_tokens)        ...

[View in documentation](modular_janus.py_docs.md)

### `decoded_pixel_values`

Occurrences: 4

Context: ...class JanusVQVAEOutput(ModelOutput):     r"""     decoded_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modular_janus.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...erate and output_hidden_states) else None         decoder_attentions = () if (return_dict_in_generate and output_atten...

[View in documentation](modular_janus.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ..._in_generate and output_logits) else None         decoder_hidden_states = () if (return_dict_in_generate and output_hidde...

[View in documentation](modular_janus.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...eight, width)          size = get_size_dict(size, default_to_square=True)         if size["height"] != size["width"]:...

[View in documentation](modular_janus.py_docs.md)

### `do_convert_rgb`

Occurrences: 10

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_janus.py_docs.md)

### `do_normalize`

Occurrences: 23

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_janus.py_docs.md)

### `do_pad`

Occurrences: 12

Context: ...     Whether to convert the image to RGB.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_janus.py_docs.md)

### `do_rescale`

Occurrences: 25

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_janus.py_docs.md)

### `do_resize`

Occurrences: 15

Context: ...ructs a JANUS image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_janus.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...mple next token.             if generation_config.do_sample:                 probs = torch.softmax(next_token...

[View in documentation](modular_janus.py_docs.md)

### `double_latent`

Occurrences: 7

Context: ...           Number of codebook embeddings.         double_latent (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_janus.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...OutputWithPast from ..llama.modeling_llama import eager_attention_forward from ..siglip.configuration_siglip import SiglipV...

[View in documentation](modular_janus.py_docs.md)

### `emb_dim`

Occurrences: 2

Context: ...       batch_size = image_tokens.shape[0]         emb_dim: int = self.embedding.weight.shape[-1]          #...

[View in documentation](modular_janus.py_docs.md)

### `embed_dim`

Occurrences: 23

Context: ...pseek-community/Janus-Pro-1B).      Args:         embed_dim (`int`, *optional*, defaults to 8):             D...

[View in documentation](modular_janus.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}     output_modalities = ["image", "text"...

[View in documentation](modular_janus.py_docs.md)

### `embedding_loss`

Occurrences: 4

Context: ...values after encoding and decoding the input.     embedding_loss (`torch.FloatTensor`):         Embedding loss.   ...

[View in documentation](modular_janus.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...ta_format) for image in images         ]          encoded_outputs = BatchFeature(data={"pixel_values": images}, ten...

[View in documentation](modular_janus.py_docs.md)

### `encoder_input_ids`

Occurrences: 1

Context: ...ut_ids_seq_length=input_ids.shape[1],             encoder_input_ids=input_ids,             prefix_allowed_tokens_fn=N...

[View in documentation](modular_janus.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modular_janus.py_docs.md)

### `expand_size`

Occurrences: 1

Context: ...       attention_mask=attention_mask,             expand_size=generation_config.num_return_sequences,          ...

[View in documentation](modular_janus.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...e, default_to_square=False)         images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](modular_janus.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...gs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     is_vision_available,     logging, ) from ..a...

[View in documentation](modular_janus.py_docs.md)

### `forward`

Occurrences: 13

Context: ...VisionEmbeddings(SiglipVisionEmbeddings):     def forward(self, pixel_values: torch.Tensor, interpolate_pos...

[View in documentation](modular_janus.py_docs.md)

### `from`

Occurrences: 41

Context: ...and # limitations under the License.  import copy from collections.abc import Callable, Iterable from da...

[View in documentation](modular_janus.py_docs.md)

### `from_config`

Occurrences: 1

Context: ....config)          self.language_model = AutoModel.from_config(config=config.text_config)          self.gradient...

[View in documentation](modular_janus.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ..., `"gelu"`,             `"relu"`, `"selu"`, and `"gelu_new"` are supported.         mlp_ratio (`float`, *opt...

[View in documentation](modular_janus.py_docs.md)

### `generate`

Occurrences: 3

Context: ...eturn decoded_image      @torch.no_grad()     def generate(         self,         inputs: Optional[torch.Ten...

[View in documentation](modular_janus.py_docs.md)

### `generated_tokens`

Occurrences: 4

Context: ...      # Placeholder for generated tokens.         generated_tokens = torch.zeros((batch_size, num_image_tokens), dty...

[View in documentation](modular_janus.py_docs.md)

### `generation_aligner`

Occurrences: 2

Context: ...ings, self.vqmodel.config.embed_dim)         self.generation_aligner = JanusVQVAEAlignerMLP(self.vqmodel.config)      ...

[View in documentation](modular_janus.py_docs.md)

### `generation_config`

Occurrences: 33

Context: ...Handle generation config and model kwargs         generation_config = kwargs.pop("generation_config", self.generation...

[View in documentation](modular_janus.py_docs.md)

### `generation_embeddings`

Occurrences: 2

Context: ... instead of Janus vision embeddings.         self.generation_embeddings = nn.Embedding(self.vqmodel.config.num_embeddings...

[View in documentation](modular_janus.py_docs.md)

### `generation_head`

Occurrences: 2

Context: ...VQVAEAlignerMLP(self.vqmodel.config)         self.generation_head = JanusVQVAEHead(self.vqmodel.config)          se...

[View in documentation](modular_janus.py_docs.md)

### `generation_kwargs`

Occurrences: 1

Context: ...input_tokens[batch_size:, :] != generation_config.generation_kwargs["boi_token_id"]         )         input_tokens[ba...

[View in documentation](modular_janus.py_docs.md)

### `generation_mode`

Occurrences: 3

Context: ... "text" generation if mode isn't provided         generation_mode = kwargs.pop("generation_mode", "text")         i...

[View in documentation](modular_janus.py_docs.md)

### `get_codebook_entry`

Occurrences: 2

Context: ...nt_state_dims = [config.num_patches] * 2      def get_codebook_entry(self, image_tokens: torch.LongTensor) -> torch.Fl...

[View in documentation](modular_janus.py_docs.md)

### `get_generation_mode`

Occurrences: 1

Context: ...date generation mode         if generation_config.get_generation_mode() not in (GenerationMode.SAMPLE, GenerationMode.G...

[View in documentation](modular_janus.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_image_features(self, pixel_values):         image_embeds = self....

[View in documentation](modular_janus.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](modular_janus.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...nal processing.         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modular_janus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_available():     import PIL  logger = logging.get_logger(__name__)  # General docstring   class JanusVisio...

[View in documentation](modular_janus.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...idden_state)         return image_embeds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modular_janus.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, r...

[View in documentation](modular_janus.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ....decoder = JanusVQVAEDecoder(config)         self.gradient_checkpointing = False          # Initialize the VQVAE model.   ...

[View in documentation](modular_janus.py_docs.md)

### `guidance_scale`

Occurrences: 11

Context: ...  if generation_mode == "text":             # Set guidance_scale=None to prevent running UnbatchedCFG processor.  ...

[View in documentation](modular_janus.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modular_janus.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...n used by the layer normalization layers.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_janus.py_docs.md)

### `hidden_dropout_rate`

Occurrences: 6

Context: ...keys, and values in the attention layers.         hidden_dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_janus.py_docs.md)

### `hidden_layers`

Occurrences: 4

Context: ....hidden_size, config.projection_dim)         self.hidden_layers = nn.ModuleList(             [nn.Linear(config.pr...

[View in documentation](modular_janus.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...dConfig`] for more information.     Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_janus.py_docs.md)

### `hidden_state`

Occurrences: 29

Context: ...ck in range(self.num_res_blocks):                 hidden_state = self.down[i_level].block[i_block](             ...

[View in documentation](modular_janus.py_docs.md)

### `hidden_state_quant`

Occurrences: 8

Context: ...]          # get quantized latent vectors         hidden_state_quant = self.embedding(image_tokens)         # l2 norma...

[View in documentation](modular_janus.py_docs.md)

### `hidden_states`

Occurrences: 71

Context: ...dentity()      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_janus.py_docs.md)

### `i_block`

Occurrences: 8

Context: ...els * channel_multiplier[i_level]             for i_block in range(self.num_res_blocks):                 bl...

[View in documentation](modular_janus.py_docs.md)

### `i_level`

Occurrences: 21

Context: ...r         self.down = nn.ModuleList()         for i_level in range(self.num_resolutions):             block...

[View in documentation](modular_janus.py_docs.md)

### `image_attention_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             image_attention_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_janus.py_docs.md)

### `image_embeds`

Occurrences: 7

Context: ...f get_image_features(self, pixel_values):         image_embeds = self.vision_model(pixel_values)         image_e...

[View in documentation](modular_janus.py_docs.md)

### `image_features`

Occurrences: 10

Context: ...rch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTensor     ):         """         Obt...

[View in documentation](modular_janus.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...     attentions=lm_output.attentions,             image_hidden_states=image_embeds if pixel_values is not None else Non...

[View in documentation](modular_janus.py_docs.md)

### `image_mean`

Occurrences: 32

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_janus.py_docs.md)

### `image_processing_blip`

Occurrences: 1

Context: ...om torch import nn  from transformers.models.blip.image_processing_blip import BlipImageProcessor  from ...activations im...

[View in documentation](modular_janus.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...on.utils import GenerateDecoderOnlyOutput from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](modular_janus.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...     The size (resolution) of each patch.         image_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](modular_janus.py_docs.md)

### `image_std`

Occurrences: 31

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_janus.py_docs.md)

### `image_token_embed_dim`

Occurrences: 5

Context: ... `"silu"` and `"gelu_new"` are supported.         image_token_embed_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_janus.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...ject or dictionary of the VQVAE backbone.         image_token_id (`int`, *optional*, defaults to 100581):         ...

[View in documentation](modular_janus.py_docs.md)

### `image_tokens`

Occurrences: 12

Context: ...um_patches] * 2      def get_codebook_entry(self, image_tokens: torch.LongTensor) -> torch.FloatTensor:         ...

[View in documentation](modular_janus.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimensi...

[View in documentation](modular_janus.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._rgb, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](modular_janus.py_docs.md)

### `in_ch_mult`

Occurrences: 1

Context: ...channels = config.out_channels          # compute in_ch_mult, block_in and curr_res at lowest res         bloc...

[View in documentation](modular_janus.py_docs.md)

### `in_channel_multiplier`

Occurrences: 4

Context: ...els, kernel_size=3, stride=1, padding=1)          in_channel_multiplier = (1,) + tuple(channel_multiplier)         self.i...

[View in documentation](modular_janus.py_docs.md)

### `in_channels`

Occurrences: 14

Context: ...hes the input images can be divided into.         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_janus.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](modular_janus.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ... to normalize the query and key matrices.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_janus.py_docs.md)

### `input`

Occurrences: 25

Context: ...ional*, defaults to 3):             The number of input channels.         patch_size (`int`, *optional*, ...

[View in documentation](modular_janus.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](modular_janus.py_docs.md)

### `input_data_format`

Occurrences: 38

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](modular_janus.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ...beds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modular_janus.py_docs.md)

### `input_ids_seq_length`

Occurrences: 1

Context: ... generation_config=generation_config,             input_ids_seq_length=input_ids.shape[1],             encoder_input_ids...

[View in documentation](modular_janus.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...: JanusConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modular_janus.py_docs.md)

### `input_tokens`

Occurrences: 6

Context: ...   batch_size, seq_len = input_ids.shape          input_tokens = input_ids.repeat(2, 1)  # Double batch size for...

[View in documentation](modular_janus.py_docs.md)

### `inputs_embeds`

Occurrences: 33

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modular_janus.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...             **kwargs,         )         del self.intermediate_size          self.mlp_ratio = mlp_ratio         self....

[View in documentation](modular_janus.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...    def forward(self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = False) -> torch.Tensor:         _, _, hei...

[View in documentation](modular_janus.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...        qk_norm = config.use_qk_norm         self.is_causal = False          # Janus has no MHA, hence for `e...

[View in documentation](modular_janus.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](modular_janus.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...n_tuple,     filter_out_non_signature_kwargs,     is_vision_available,     logging, ) from ..auto import CONFIG_MAPPING...

[View in documentation](modular_janus.py_docs.md)

### `janus_vision_model`

Occurrences: 1

Context: ...umber of image tokens.     """      model_type = "janus_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](modular_janus.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...d_dim) if qk_norm else nn.Identity()         self.k_norm = nn.LayerNorm(self.embed_dim) if qk_norm else nn...

[View in documentation](modular_janus.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modular_janus.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ....conv = torch.nn.Conv2d(in_channels, in_channels, kernel_size=3, stride=1, padding=1)      def forward(self, hi...

[View in documentation](modular_janus.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modular_janus.py_docs.md)

### `kwargs_has_attention_mask`

Occurrences: 2

Context: ...s which will be used generate internally.         kwargs_has_attention_mask = attention_mask is not None         self._prepar...

[View in documentation](modular_janus.py_docs.md)

### `language`

Occurrences: 4

Context: ...ss or implied. # See the License for the specific language governing permissions and # limitations under the...

[View in documentation](modular_janus.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...JanusVQVAEHead(self.vqmodel.config)          self.language_model = AutoModel.from_config(config=config.text_config...

[View in documentation](modular_janus.py_docs.md)

### `last_hidden_state`

Occurrences: 15

Context: ...ple(hidden_states[-1]))          # middle         last_hidden_state = hidden_states[-1]         last_hidden_state = s...

[View in documentation](modular_janus.py_docs.md)

### `latent_channels`

Occurrences: 11

Context: ...        Whether to use double z channels.         latent_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_janus.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...ropout probability for attention weights.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_janus.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modular_janus.py_docs.md)

### `lm_output`

Occurrences: 5

Context: ...er(image_attention_mask, image_features)          lm_output = self.language_model(             inputs_embeds=...

[View in documentation](modular_janus.py_docs.md)

### `logits_processor`

Occurrences: 9

Context: ..._mask: Optional[torch.LongTensor] = None,         logits_processor: Optional[LogitsProcessorList] = None,         **...

[View in documentation](modular_janus.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_janus.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_janus.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...",         "JanusVQVAEVectorQuantizer",     ]     main_input_name = "pixel_values"      def __init__(self, config: ...

[View in documentation](modular_janus.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](modular_janus.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ..."]         )         input_tokens[batch_size:, :].masked_fill_(mask, generation_config.pad_token_id)          in...

[View in documentation](modular_janus.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_attention_mask, image_features)          lm...

[View in documentation](modular_janus.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...en of seq_len + num_image_tokens.                 max_cache_len=max(generation_config.max_length, num_image_token...

[View in documentation](modular_janus.py_docs.md)

### `max_dim`

Occurrences: 9

Context: ...e             )             return image          max_dim = max(height, width)          # Ensure background...

[View in documentation](modular_janus.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...              max_cache_len=max(generation_config.max_length, num_image_tokens + seq_len),                 mod...

[View in documentation](modular_janus.py_docs.md)

### `max_size`

Occurrences: 2

Context: ... get_image_size(image, input_data_format)         max_size = max(height, width)          size = get_size_dic...

[View in documentation](modular_janus.py_docs.md)

### `min_size`

Occurrences: 8

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     min_size (`int`, *optional*, defaults to 14):         The ...

[View in documentation](modular_janus.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...`"selu"`, and `"gelu_new"` are supported.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](modular_janus.py_docs.md)

### `model_input_name`

Occurrences: 1

Context: ...     # 3. Prepare model inputs         input_ids, model_input_name, model_kwargs = self._prepare_model_inputs(      ...

[View in documentation](modular_janus.py_docs.md)

### `model_inputs`

Occurrences: 10

Context: ...# Overwritten -- extra custom processing          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_janus.py_docs.md)

### `model_kwargs`

Occurrences: 20

Context: ...                 **kwargs,             )          model_kwargs = generation_config.update(**kwargs)  # All unuse...

[View in documentation](modular_janus.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...             Number of image tokens.     """      model_type = "janus_vision_model"     base_config_key = "vis...

[View in documentation](modular_janus.py_docs.md)

### `modeling_chameleon`

Occurrences: 1

Context: ...leon import ChameleonVQVAEConfig from ..chameleon.modeling_chameleon import (     ChameleonVQVAE,     ChameleonVQVAEEn...

[View in documentation](modular_janus.py_docs.md)

### `modeling_idefics`

Occurrences: 1

Context: ...  ChameleonVQVAEVectorQuantizer, ) from ..idefics.modeling_idefics import IdeficsBaseModelOutputWithPast, IdeficsCau...

[View in documentation](modular_janus.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...hPast, IdeficsCausalLMOutputWithPast from ..llama.modeling_llama import eager_attention_forward from ..siglip.conf...

[View in documentation](modular_janus.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modular_janus.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...on_siglip import SiglipVisionConfig from ..siglip.modeling_siglip import SiglipEncoder, SiglipEncoderLayer, SiglipV...

[View in documentation](modular_janus.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_janus.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...k].numel() != image_features.numel():             n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modular_janus.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_janus.py_docs.md)

### `next_token`

Occurrences: 9

Context: ...oftmax(next_token_scores, dim=-1)                 next_token = torch.multinomial(probs, num_samples=1).squeeze...

[View in documentation](modular_janus.py_docs.md)

### `next_token_scores`

Occurrences: 3

Context: ...f.model.generation_head(hidden_state)             next_token_scores = logits_processor(input_ids, scores)            ...

[View in documentation](modular_janus.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...2, 3, 1)         return decoded_image      @torch.no_grad()     def generate(         self,         inputs:...

[View in documentation](modular_janus.py_docs.md)

### `norm_out`

Occurrences: 4

Context: ...anusVQVAEMidBlock(config, block_in)          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=...

[View in documentation](modular_janus.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_janus.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...sure that beam search is de-activated by setting `num_beams=1`."             )          # Validate the config...

[View in documentation](modular_janus.py_docs.md)

### `num_channels`

Occurrences: 36

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_janus.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ... Dimensionality of each embedding vector.         num_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](modular_janus.py_docs.md)

### `num_groups`

Occurrences: 2

Context: ...k_in)          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=block_in, eps=1e-6, affine=True)...

[View in documentation](modular_janus.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modular_janus.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](modular_janus.py_docs.md)

### `num_image_tokens`

Occurrences: 10

Context: ...r of hidden layers in the aligner module.         num_image_tokens (`int`, *optional*, defaults to 576):            ...

[View in documentation](modular_janus.py_docs.md)

### `num_key_value_groups`

Occurrences: 2

Context: ...hence for `eager_attention_forward` call setting `num_key_value_groups` to 1.         self.num_key_value_groups = 1     ...

[View in documentation](modular_janus.py_docs.md)

### `num_of_tokens`

Occurrences: 1

Context: ...tokens (`torch.LongTensor` of shape `(batch_size, num_of_tokens)`):                 The tensors corresponding to ...

[View in documentation](modular_janus.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ... Number of channels for the latent space.         num_patches (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_janus.py_docs.md)

### `num_res_blocks`

Occurrences: 12

Context: ... Channel multipliers for each resolution.         num_res_blocks (`int`, *optional*, defaults to 2):             N...

[View in documentation](modular_janus.py_docs.md)

### `num_resolutions`

Occurrences: 12

Context: ...config):         super().__init__()          self.num_resolutions = len(config.channel_multiplier)         self.num...

[View in documentation](modular_janus.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...n_mask,             expand_size=generation_config.num_return_sequences,             **model_kwargs,         )          #...

[View in documentation](modular_janus.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...            next_token = torch.multinomial(probs, num_samples=1).squeeze(-1)             else:                 ...

[View in documentation](modular_janus.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...aclass from typing import Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modular_janus.py_docs.md)

### `out_channels`

Occurrences: 11

Context: ...3):             Number of input channels.         out_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_janus.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...attention / hidden states / scores tuples         output_attentions = generation_config.output_attentions         out...

[View in documentation](modular_janus.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...ons = generation_config.output_attentions         output_hidden_states = generation_config.output_hidden_states         ...

[View in documentation](modular_janus.py_docs.md)

### `output_logits`

Occurrences: 4

Context: ..._scores = generation_config.output_scores         output_logits = generation_config.output_logits         return_...

[View in documentation](modular_janus.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...: "model.language_model.embed_tokens.weight"}     output_modalities = ["image", "text"]     _can_compile_fullgraph = ...

[View in documentation](modular_janus.py_docs.md)

### `output_scores`

Occurrences: 4

Context: ... = generation_config.output_hidden_states         output_scores = generation_config.output_scores         output_...

[View in documentation](modular_janus.py_docs.md)

### `output_size_nonpadded`

Occurrences: 2

Context: ... is scaled according to the aspect ratio.         output_size_nonpadded = [             max(int(height * delta), self.min...

[View in documentation](modular_janus.py_docs.md)

### `pad_to_square`

Occurrences: 2

Context: ... tuple(int(x * 255) for x in image_mean)      def pad_to_square(         self,         image: np.ndarray,        ...

[View in documentation](modular_janus.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ch_size:, :].masked_fill_(mask, generation_config.pad_token_id)          inputs_embeds = self.get_input_embeddin...

[View in documentation](modular_janus.py_docs.md)

### `past_key_values`

Occurrences: 18

Context: ...ncoderLayer"]     _skip_keys_device_placement = ["past_key_values", "causal_mask"]     _supports_flash_attn = True ...

[View in documentation](modular_janus.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ... = pixel_values.shape         target_dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_em...

[View in documentation](modular_janus.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modular_janus.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...            The number of input channels.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_janus.py_docs.md)

### `pixel_values`

Occurrences: 29

Context: ...gs(SiglipVisionEmbeddings):     def forward(self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = F...

[View in documentation](modular_janus.py_docs.md)

### `pos_embeds`

Occurrences: 3

Context: ...         if interpolate_pos_encoding:             pos_embeds = self.interpolate_pos_encoding(embeddings, heigh...

[View in documentation](modular_janus.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...idth)         else:             pos_embeds = self.position_embedding(self.position_ids)          embeddings = embeddin...

[View in documentation](modular_janus.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...        pos_embeds = self.position_embedding(self.position_ids)          embeddings = embeddings + pos_embeds   ...

[View in documentation](modular_janus.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...       # Initialize the VQVAE model.         self.post_init()      def decode(self, image_tokens: torch.LongT...

[View in documentation](modular_janus.py_docs.md)

### `post_quant_conv`

Occurrences: 1

Context: ..._entry(image_tokens)         hidden_states = self.post_quant_conv(codebook_entry)         pixel_values = self.decod...

[View in documentation](modular_janus.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...tensors)          return encoded_outputs      def postprocess(         self,         images: ImageInput,       ...

[View in documentation](modular_janus.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 1

Context: ...         encoder_input_ids=input_ids,             prefix_allowed_tokens_fn=None,             logits_processor=logits_process...

[View in documentation](modular_janus.py_docs.md)

### `prepare_embeddings_for_image_generation`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def prepare_embeddings_for_image_generation(self, inputs: torch.Tensor) -> torch.Tensor:     ...

[View in documentation](modular_janus.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         pixel_v...

[View in documentation](modular_janus.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](modular_janus.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](modular_janus.py_docs.md)

### `proj_dropout`

Occurrences: 3

Context: ...ention_dropout = config.attention_dropout         proj_dropout = config.projection_dropout         qk_norm = con...

[View in documentation](modular_janus.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...EConfig):         super().__init__()         self.proj_out = nn.Linear(config.image_token_embed_dim, config....

[View in documentation](modular_janus.py_docs.md)

### `projection_dim`

Occurrences: 16

Context: ...or fully connected layers in the encoder.         projection_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_janus.py_docs.md)

### `projection_dropout`

Occurrences: 7

Context: ...imensionality of the MLP projection head.         projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_janus.py_docs.md)

### `projection_layer`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.projection_layer = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modular_janus.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...proj_dropout > 0 else nn.Identity()          self.q_norm = nn.LayerNorm(self.embed_dim) if qk_norm else nn...

[View in documentation](modular_janus.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...      self.num_key_value_groups = 1          self.q_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modular_janus.py_docs.md)

### `qk_norm`

Occurrences: 3

Context: ... proj_dropout = config.projection_dropout         qk_norm = config.use_qk_norm         self.is_causal = Fal...

[View in documentation](modular_janus.py_docs.md)

### `quant_state_dims`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.quant_state_dims = [config.num_patches] * 2      def get_codebook_...

[View in documentation](modular_janus.py_docs.md)

### `query_states`

Occurrences: 8

Context: ..._size, seq_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modular_janus.py_docs.md)

### `raw_logits`

Occurrences: 3

Context: ..._in_generate and output_scores) else None         raw_logits = () if (return_dict_in_generate and output_logit...

[View in documentation](modular_janus.py_docs.md)

### `raw_scores`

Occurrences: 2

Context: ...eneration_config.return_dict_in_generate          raw_scores = () if (return_dict_in_generate and output_score...

[View in documentation](modular_janus.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](modular_janus.py_docs.md)

### `resize`

Occurrences: 9

Context: ...t from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](modular_janus.py_docs.md)

### `return_dict_in_generate`

Occurrences: 8

Context: ..._logits = generation_config.output_logits         return_dict_in_generate = generation_config.return_dict_in_generate      ...

[View in documentation](modular_janus.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](modular_janus.py_docs.md)

### `rev_image_mean`

Occurrences: 2

Context: ...  image_std = [image_std] * num_channels          rev_image_mean = tuple(-mean / std for mean, std in zip(image_me...

[View in documentation](modular_janus.py_docs.md)

### `rev_image_std`

Occurrences: 2

Context: ... mean, std in zip(image_mean, image_std))         rev_image_std = tuple(1 / std for std in image_std)         ima...

[View in documentation](modular_janus.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...     hidden_states = F.interpolate(hidden_states, scale_factor=2.0, mode="nearest")         hidden_states = self...

[View in documentation](modular_janus.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ... self.embed_dim = config.hidden_size         self.self_attn = JanusVisionAttention(config)         self.layer...

[View in documentation](modular_janus.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ...k[TransformersKwargs],     ):         batch_size, seq_len, _ = hidden_states.size()          query_states =...

[View in documentation](modular_janus.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_janus.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modular_janus.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...of the image is resized to                 `size["shortest_edge"]` whilst preserving the aspect ratio. If the lon...

[View in documentation](modular_janus.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_janus.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_janus.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "janus"     sub_configs = {         "text_config": AutoConfig,         "v...

[View in documentation](modular_janus.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["LlamaDecoderLaye...

[View in documentation](modular_janus.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ... _, _, height, width = pixel_values.shape         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modular_janus.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...uts = BatchFeature(data={"pixel_values": images}, tensor_type=return_tensors)          return encoded_outputs  ...

[View in documentation](modular_janus.py_docs.md)

### `text_config`

Occurrences: 24

Context: ...Config`] for more information.      Args:         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](modular_janus.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: .....image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](modular_janus.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](modular_janus.py_docs.md)

### `torch`

Occurrences: 75

Context: ...import Optional, Union  import numpy as np import torch import torch.nn.functional as F import torch.util...

[View in documentation](modular_janus.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F import torch.utils.checkpoint from torch imp...

[View in documentation](modular_janus.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 1

Context: ...port torch import torch.nn.functional as F import torch.utils.checkpoint from torch import nn  from transformers.models.bl...

[View in documentation](modular_janus.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...torch.utils.checkpoint from torch import nn  from transformers.models.blip.image_processing_blip import BlipImag...

[View in documentation](modular_janus.py_docs.md)

### `transformers.models.blip.image_processing_blip`

Occurrences: 1

Context: ...torch.utils.checkpoint from torch import nn  from transformers.models.blip.image_processing_blip import BlipImageProcessor  from ...activations im...

[View in documentation](modular_janus.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         pro...

[View in documentation](modular_janus.py_docs.md)

### `typing`

Occurrences: 1

Context: ..., Iterable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_janus.py_docs.md)

### `unnormalize`

Occurrences: 2

Context: ...    if do_normalize:                 image = self.unnormalize(                     image=image, image_mean=imag...

[View in documentation](modular_janus.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         logits_to_keep: U...

[View in documentation](modular_janus.py_docs.md)

### `use_qk_norm`

Occurrences: 5

Context: ...out probability for the projection layer.         use_qk_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_janus.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modular_janus.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...mod...

[View in documentation](modular_janus.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...r to pad the image to square or not.     """      valid_kwargs = JanusImageProcessorKwargs      def __init__(   ...

[View in documentation](modular_janus.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...modeling_outputs import ModelOutput fr...

[View in documentation](modular_janus.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modular_janus.py_docs.md)

### `vision_config`

Occurrences: 22

Context: ...ype = "janus_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](modular_janus.py_docs.md)

### `vision_head`

Occurrences: 2

Context: ...ation_fn = ACT2FN[config.hidden_act]         self.vision_head = nn.Linear(config.projection_dim, config.num_emb...

[View in documentation](modular_janus.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...lity, see SiglipModel initialization         self.vision_model = JanusVisionModel._from_config(config.vision_con...

[View in documentation](modular_janus.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...onfig.text_config.hidden_size, config.text_config.vocab_size, bias=False)          # Initialize weights and ap...

[View in documentation](modular_janus.py_docs.md)

### `vq_config`

Occurrences: 19

Context: ...ect or dictionary of the vision backbone.         vq_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](modular_janus.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](modular_janus.py_docs.md)

