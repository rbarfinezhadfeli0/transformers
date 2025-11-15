# Keywords: modular_aria.py

**File**: `src/transformers/models/aria/modular_aria.py`
**Keywords extracted**: 392

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...configur...

[View in documentation](modular_aria.py_docs.md)

### `AriaCausalLMOutputWithPast`

Occurrences: 3

Context: ...    super().forward(self, **super_kwargs)   class AriaCausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class Ar...

[View in documentation](modular_aria.py_docs.md)

### `AriaConfig`

Occurrences: 8

Context: ...ad_token_id=pad_token_id, **super_kwargs)   class AriaConfig(PreTrainedConfig):     r"""     This class handle...

[View in documentation](modular_aria.py_docs.md)

### `AriaCrossAttention`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class AriaCrossAttention(nn.Module):     """     Aria Cross-Attention modu...

[View in documentation](modular_aria.py_docs.md)

### `AriaExperts`

Occurrences: 2

Context: ...       tokens_per_expert.cpu(),         )   class AriaExperts(nn.Module):     def __init__(self, config: AriaTe...

[View in documentation](modular_aria.py_docs.md)

### `AriaForConditionalGeneration`

Occurrences: 3

Context: ...volve both image and text inputs.     """ ) class AriaForConditionalGeneration(LlavaForConditionalGeneration):     _tied_weights...

[View in documentation](modular_aria.py_docs.md)

### `AriaGroupedExpertsGemm`

Occurrences: 5

Context: ...iate_size * config.moe_num_shared_experts   class AriaGroupedExpertsGemm(nn.Module):     """     Grouped GEMM (General Mat...

[View in documentation](modular_aria.py_docs.md)

### `AriaImageProcessor`

Occurrences: 5

Context: ..._norm(attention_out))          return out   class AriaImageProcessor(BaseImageProcessor):     """     A vision process...

[View in documentation](modular_aria.py_docs.md)

### `AriaImagesKwargs`

Occurrences: 2

Context: ...max_image_size         return num_patches   class AriaImagesKwargs(ImagesKwargs, total=False):     split_image: bool...

[View in documentation](modular_aria.py_docs.md)

### `AriaModel`

Occurrences: 2

Context: ...hPast(LlavaModelOutputWithPast):     pass   class AriaModel(LlavaModel):     def __init__(self, config: AriaC...

[View in documentation](modular_aria.py_docs.md)

### `AriaModelOutputWithPast`

Occurrences: 3

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class AriaModelOutputWithPast(LlavaModelOutputWithPast):     pass   class AriaM...

[View in documentation](modular_aria.py_docs.md)

### `AriaPreTrainedModel`

Occurrences: 2

Context: ...n=0.0, std=self.config.initializer_range)   class AriaPreTrainedModel(LlamaPreTrainedModel):     config: AriaConfig    ...

[View in documentation](modular_aria.py_docs.md)

### `AriaProcessor`

Occurrences: 3

Context: ...eturn_tensors": TensorType.PYTORCH,     }   class AriaProcessor(ProcessorMixin):     """     AriaProcessor is a p...

[View in documentation](modular_aria.py_docs.md)

### `AriaProcessorKwargs`

Occurrences: 4

Context: ...x_image_size: int     min_image_size: int   class AriaProcessorKwargs(ProcessingKwargs, total=False):     images_kwargs...

[View in documentation](modular_aria.py_docs.md)

### `AriaProjector`

Occurrences: 3

Context: ...attn_output))          return attn_output   class AriaProjector(nn.Module):     """     Aria Projector module.   ...

[View in documentation](modular_aria.py_docs.md)

### `AriaProjectorMLP`

Occurrences: 2

Context: ...s AriaTextRMSNorm(LlamaRMSNorm):     pass   class AriaProjectorMLP(nn.Module):     """     Feed-Forward Network modu...

[View in documentation](modular_aria.py_docs.md)

### `AriaSharedExpertsMLP`

Occurrences: 2

Context: ...put_names + image_processor_input_names))   class AriaSharedExpertsMLP(LlamaMLP):     """     Shared Expert MLP for shar...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextAttention`

Occurrences: 2

Context: ...turn expert_output + shared_expert_output   class AriaTextAttention(LlamaAttention):     """Multi-headed attention fr...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextConfig`

Occurrences: 17

Context: ...output[start:end] = out     return output   class AriaTextConfig(LlamaConfig):     r"""     This class handles the...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextDecoderLayer`

Occurrences: 4

Context: ...from 'Attention Is All You Need' paper"""   class AriaTextDecoderLayer(LlamaDecoderLayer):     """     Aria Text Decoder...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextForCausalLM`

Occurrences: 2

Context: ...pointing = False         self.post_init()   class AriaTextForCausalLM(AriaTextPreTrainedModel, LlamaForCausalLM):     _...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextMoELayer`

Occurrences: 2

Context: ...eze(-1)).sum(dim=1)         return output   class AriaTextMoELayer(nn.Module):     def __init__(self, config: AriaTe...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextModel`

Occurrences: 3

Context: ...query, std=self.config.initializer_range)   class AriaTextModel(LlamaModel):     def __init__(self, config: AriaT...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextPreTrainedModel`

Occurrences: 3

Context: ... AriaTextMoELayer(config)   @auto_docstring class AriaTextPreTrainedModel(PreTrainedModel):     config: AriaTextConfig     ...

[View in documentation](modular_aria.py_docs.md)

### `AriaTextRMSNorm`

Occurrences: 1

Context: ...onfig          super().__init__(**kwargs)   class AriaTextRMSNorm(LlamaRMSNorm):     pass   class AriaProjectorMLP(...

[View in documentation](modular_aria.py_docs.md)

### `AriaVisionConfig`

Occurrences: 2

Context: ...e information.      Args:         vision_config (`AriaVisionConfig` or `dict`, *optional*):             Configuratio...

[View in documentation](modular_aria.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...tuple, logging from ..auto import CONFIG_MAPPING, AutoConfig, AutoTokenizer from ..llama.configuration_llama i...

[View in documentation](modular_aria.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModel         >>> from transformers.image_utils import ...

[View in documentation](modular_aria.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort BytesIO          >>> from transformers import AutoProcessor, AutoModel         >>> from transformers.image_ut...

[View in documentation](modular_aria.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ng from ..auto import CONFIG_MAPPING, AutoConfig, AutoTokenizer from ..llama.configuration_llama import LlamaConf...

[View in documentation](modular_aria.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...ainedConfig from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_patch_output_size, select_best...

[View in documentation](modular_aria.py_docs.md)

### `BatchFeature`

Occurrences: 8

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_patch_output_size, select_best_resolution fr...

[View in documentation](modular_aria.py_docs.md)

### `BytesIO`

Occurrences: 1

Context: ... from PIL import Image         >>> from io import BytesIO          >>> from transformers import AutoProcess...

[View in documentation](modular_aria.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...ing, can_return_tuple, logging from ..auto import CONFIG_MAPPING, AutoConfig, AutoTokenizer from ..llama.configura...

[View in documentation](modular_aria.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_aria.py_docs.md)

### `ChannelDimension`

Occurrences: 25

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](modular_aria.py_docs.md)

### `CodeLlama`

Occurrences: 1

Context: ...p to 2048 tokens,             Llama 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, ...

[View in documentation](modular_aria.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ..., ) from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_aria.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...atures(         self,         pixel_values: torch.FloatTensor,         pixel_mask: Optional[torch.FloatTensor] ...

[View in documentation](modular_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2024 The Rhymes-AI Teams Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_aria.py_docs.md)

### `Image`

Occurrences: 4

Context: ...lueError("Invalid image type. Must be of type PIL.Image.Image, numpy.ndarray, or torch.Tensor")          ...

[View in documentation](modular_aria.py_docs.md)

### `ImageInput`

Occurrences: 7

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](modular_aria.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin...

[View in documentation](modular_aria.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...ns under the License. from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](modular_aria.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...ot in self.patch_to_query_dict:             raise KeyError(                 f"Number of patches {num_patches...

[View in documentation](modular_aria.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...opout(dropout_rate)          self.layer_norm = nn.LayerNorm(hidden_size)         self.layer_norm_kv = nn.Laye...

[View in documentation](modular_aria.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...maConfig from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_aria.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...Tokenizer from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_aria.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaMLP,     LlamaMod...

[View in documentation](modular_aria.py_docs.md)

### `LlamaModel`

Occurrences: 3

Context: ...derLayer,     LlamaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm, ) fr...

[View in documentation](modular_aria.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...amaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm, ) from ..llava.modeling_llava ...

[View in documentation](modular_aria.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast, ) ...

[View in documentation](modular_aria.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast, ) from ..llava_nex...

[View in documentation](modular_aria.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast, ) from ..llava_next.image_processing_llava_next ...

[View in documentation](modular_aria.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_aria.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [AriaTextDecoderLayer(config, layer_...

[View in documentation](modular_aria.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...del from ...processing_utils import ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](modular_aria.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...projector.py#L48         self.multihead_attn = nn.MultiheadAttention(hidden_size, num_heads, batch_first=True)        ...

[View in documentation](modular_aria.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...eturns:             `list[np.ndarray]`: A list of NumPy arrays containing the processed image patches.   ...

[View in documentation](modular_aria.py_docs.md)

### `Optional`

Occurrences: 48

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modular_aria.py_docs.md)

### `PaddingMode`

Occurrences: 8

Context: ...t_best_resolution from ...image_transforms import PaddingMode, convert_to_rgb, pad, resize, to_channel_dimensio...

[View in documentation](modular_aria.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...orMixin, Unpack from ...tokenization_utils import PreTokenizedInput, TextInput from ...utils import TensorType, Trans...

[View in documentation](modular_aria.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...image_processing_utils import BaseImagePr...

[View in documentation](modular_aria.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...lashAttentionKwargs from ...modeling_utils import PreTrainedModel from ...processing_utils import ImagesKwargs, Mul...

[View in documentation](modular_aria.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ... use for image preprocessing.         tokenizer (`PreTrainedTokenizerBase`, *optional*):             An instance of [`PreTr...

[View in documentation](modular_aria.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...essing_utils import ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](modular_aria.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils import PreToke...

[View in documentation](modular_aria.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](modular_aria.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ...o tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dictionary containing ...

[View in documentation](modular_aria.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...PreTokenizedInput, TextInput from ...utils import TensorType, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modular_aria.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...m ...tokenization_utils import PreTokenizedInput, TextInput from ...utils import TensorType, TransformersKwar...

[View in documentation](modular_aria.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...Input, TextInput from ...utils import TensorType, TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_aria.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...instance(grid_pinpoints, list):             raise TypeError("grid_pinpoints must be a list of possible resolu...

[View in documentation](modular_aria.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...x_image_size not in [490, 980]:             raise ValueError("max_image_size must be either 490 or 980")      ...

[View in documentation](modular_aria.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... tokenizer, chat_template=chat_template)      def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](modular_aria.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...red_experts.down_proj": "rowwise",     }      def __init__(         self,         intermediate_size: int = 4...

[View in documentation](modular_aria.py_docs.md)

### `_create_patch_attention_mask`

Occurrences: 2

Context: ..._modal_projector = AriaProjector(config)      def _create_patch_attention_mask(self, pixel_mask):         if pixel_mask is None:...

[View in documentation](modular_aria.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](modular_aria.py_docs.md)

### `_get_padding_size`

Occurrences: 2

Context: ...ta_format)          return resized_image      def _get_padding_size(self, original_resolution: tuple, target_resoluti...

[View in documentation](modular_aria.py_docs.md)

### `_init_weights`

Occurrences: 4

Context: ...extAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_aria.py_docs.md)

### `_pad_for_patching`

Occurrences: 2

Context: ...paste_y + r_y), (paste_x, paste_x + r_x)      def _pad_for_patching(         self, image: np.ndarray, target_resoluti...

[View in documentation](modular_aria.py_docs.md)

### `_resize_for_patching`

Occurrences: 2

Context: ...   tensor_type=return_tensors,         )      def _resize_for_patching(         self, image: np.ndarray, target_resoluti...

[View in documentation](modular_aria.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ompts = [processor.apply_chat_template([message], add_generation_prompt=True) for message in messages]         >>> images...

[View in documentation](modular_aria.py_docs.md)

### `after_height`

Occurrences: 1

Context: ...hree formats:                 - `((before_height, after_height), (before_width, after_width))` unique pad widths...

[View in documentation](modular_aria.py_docs.md)

### `after_width`

Occurrences: 1

Context: ...- `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis.              ...

[View in documentation](modular_aria.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...}         ... ]          >>> prompts = [processor.apply_chat_template([message], add_generation_prompt=True) for messag...

[View in documentation](modular_aria.py_docs.md)

### `aria_text`

Occurrences: 1

Context: ...ber of shared experts.     """      model_type = "aria_text"     base_config_key = "text_config"     base_mod...

[View in documentation](modular_aria.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](modular_aria.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_aria.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_aria.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](modular_aria.py_docs.md)

### `attention_out`

Occurrences: 2

Context: ...ueeze(1).expand(-1, queries.size(1), -1)          attention_out = self.cross_attn(key_value_states, queries, attn...

[View in documentation](modular_aria.py_docs.md)

### `attn_mask`

Occurrences: 14

Context: ...ef forward(self, key_value_states, hidden_states, attn_mask=None):         """         Forward pass of the Ar...

[View in documentation](modular_aria.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...   value = self.v_proj(key_value_states)          attn_output, _ = self.multihead_attn(query, key, value, attn_...

[View in documentation](modular_aria.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...t component.     """      model_type = "aria"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](modular_aria.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...m ...utils import TensorType, TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import CON...

[View in documentation](modular_aria.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...xperts.     """      model_type = "aria_text"     base_config_key = "text_config"     base_model_tp_plan = {       ...

[View in documentation](modular_aria.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...(PreTrainedModel):     config: AriaTextConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modular_aria.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...ria_text"     base_config_key = "text_config"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_aria.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...kens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](modular_aria.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...n = nn.MultiheadAttention(hidden_size, num_heads, batch_first=True)         self.linear = nn.Linear(hidden_size...

[View in documentation](modular_aria.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ....Tensor`):                 Input tensor of shape (batch_size, num_patches, kv_dim).             attn_mask (`to...

[View in documentation](modular_aria.py_docs.md)

### `before_height`

Occurrences: 1

Context: ...Can be one of three formats:                 - `((before_height, after_height), (before_width, after_width))` uni...

[View in documentation](modular_aria.py_docs.md)

### `before_width`

Occurrences: 1

Context: ...              - `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis. ...

[View in documentation](modular_aria.py_docs.md)

### `best_resolution`

Occurrences: 3

Context: ...ize(image, channel_dim=input_data_format)         best_resolution = select_best_resolution(image_size, possible_res...

[View in documentation](modular_aria.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ults to 2):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](modular_aria.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_aria.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_aria.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...t TensorType, TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import CONFIG_MAPPING, AutoC...

[View in documentation](modular_aria.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...oints          image_size = get_image_size(image, channel_dim=input_data_format)         best_resolution = sele...

[View in documentation](modular_aria.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...put image. Can be one of:                     - `"channels_first"` or `ChannelDimension.FIRST`:                   ...

[View in documentation](modular_aria.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...s, height, width) format.                     - `"channels_last"` or `ChannelDimension.LAST`:                    ...

[View in documentation](modular_aria.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...model. The tokenizer is a required input.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](modular_aria.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](modular_aria.py_docs.md)

### `configuration_llama`

Occurrences: 1

Context: ...G_MAPPING, AutoConfig, AutoTokenizer from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama im...

[View in documentation](modular_aria.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...image_processing_...

[View in documentation](modular_aria.py_docs.md)

### `constant_values`

Occurrences: 5

Context: ...mode: PaddingMode = PaddingMode.CONSTANT,         constant_values: Union[float, Iterable[float]] = 0.0,         dat...

[View in documentation](modular_aria.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...tion from ...image_transforms import PaddingMode, convert_to_rgb, pad, resize, to_channel_dimension_format from .....

[View in documentation](modular_aria.py_docs.md)

### `crop_image`

Occurrences: 3

Context: ...    num_crops = len(crop_images)              for crop_image in crop_images:                 # At this point t...

[View in documentation](modular_aria.py_docs.md)

### `crop_image_padded`

Occurrences: 9

Context: ...[0], max_image_size - new_size[1]                 crop_image_padded = pad(                     crop_image_resized,   ...

[View in documentation](modular_aria.py_docs.md)

### `crop_image_resized`

Occurrences: 2

Context: ...scale), min_image_size))  # h, w                  crop_image_resized = resize(                     crop_image,        ...

[View in documentation](modular_aria.py_docs.md)

### `crop_images`

Occurrences: 5

Context: ...ages:             if split_image:                 crop_images = self.get_image_patches(                     ima...

[View in documentation](modular_aria.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...h_to_query_dict, self.in_features))          self.cross_attn = AriaCrossAttention(config)          self.layer_...

[View in documentation](modular_aria.py_docs.md)

### `cumsum_num_tokens`

Occurrences: 6

Context: ...en_states.dtype, device=token_states.device)      cumsum_num_tokens = torch.cumsum(tokens_per_expert, dim=0)     # In...

[View in documentation](modular_aria.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ... None else None,         )   @auto_docstring(     custom_intro="""     Aria model for conditional generation tas...

[View in documentation](modular_aria.py_docs.md)

### `data_format`

Occurrences: 16

Context: ... Optional[Union[str, TensorType]] = "pt",         data_format: Optional[ChannelDimension] = ChannelDimension.FI...

[View in documentation](modular_aria.py_docs.md)

### `defines`

Occurrences: 1

Context: ... """     Aria Text Decoder Layer.      This class defines a single decoder layer in the language model, inc...

[View in documentation](modular_aria.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...retrained("Rhymes-AI/Aria", dtype=torch.bfloat16, device_map="auto")          >>> # Create inputs         >>> ...

[View in documentation](modular_aria.py_docs.md)

### `divide_to_patches`

Occurrences: 2

Context: ...m ..llava_next.image_processing_llava_next import divide_to_patches   logger = logging.get_logger(__name__)   def seq...

[View in documentation](modular_aria.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...:             Whether to split the image.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_aria.py_docs.md)

### `do_normalize`

Occurrences: 14

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_aria.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...     Whether to convert the image to RGB.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_aria.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         h...

[View in documentation](modular_aria.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...  """      def __init__(self, config: AriaConfig, dropout_rate: float = 0):         super().__init__()         h...

[View in documentation](modular_aria.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modular_aria.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...   _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __init__(self, config: AriaText...

[View in documentation](modular_aria.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](modular_aria.py_docs.md)

### `expert_num`

Occurrences: 4

Context: ...ch.cat((zero_tensor, cumsum_num_tokens))      for expert_num in range(expert_weights.shape[0]):         start ...

[View in documentation](modular_aria.py_docs.md)

### `expert_output`

Occurrences: 8

Context: ...t = nn.functional.silu(projection) * gate         expert_output = self.fc2(fc1_output, tokens_per_expert)        ...

[View in documentation](modular_aria.py_docs.md)

### `expert_weights`

Occurrences: 5

Context: ...me__)   def sequential_experts_gemm(token_states, expert_weights, tokens_per_expert):     """     Compute the matr...

[View in documentation](modular_aria.py_docs.md)

### `extends`

Occurrences: 1

Context: ...e.co/rhymes-ai/Aria) architecture.     This class extends the LlamaConfig to include additional parameters ...

[View in documentation](modular_aria.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...orm = nn.LayerNorm(self.in_features)         self.feed_forward = AriaProjectorMLP(self.in_features, self.hidden_...

[View in documentation](modular_aria.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...ust be either 490 or 980")          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](modular_aria.py_docs.md)

### `flatten_indices`

Occurrences: 2

Context: ...nal_dtype)         indices = top_k_index          flatten_indices = indices.view(-1)         sorted_indices = torch...

[View in documentation](modular_aria.py_docs.md)

### `flattened_mask`

Occurrences: 2

Context: ... if patch_attention_mask is not None:             flattened_mask = patch_attention_mask.flatten(1)             ima...

[View in documentation](modular_aria.py_docs.md)

### `forward`

Occurrences: 12

Context: ...(`int`):             Hidden dimension of the feed-forward network.         output_dim (`int`):             ...

[View in documentation](modular_aria.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...isco.jpg")          >>> processor = AutoProcessor.from_pretrained("Rhymes-AI/Aria")         >>> model = AutoModel.f...

[View in documentation](modular_aria.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         head_dim (`int`...

[View in documentation](modular_aria.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...utput_dim, bias=False)         self.act = ACT2FN["gelu_new"]      def forward(self, hidden_states):         ...

[View in documentation](modular_aria.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...model.device)          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=256)   ...

[View in documentation](modular_aria.py_docs.md)

### `generated_texts`

Occurrences: 3

Context: ...enerate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modular_aria.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...es_subgrid.sum(dim=(-1, -2)) > 0).bool()      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_aria.py_docs.md)

### `get_image_patches`

Occurrences: 2

Context: ...f split_image:                 crop_images = self.get_image_patches(                     image,                     s...

[View in documentation](modular_aria.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](modular_aria.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          # 2. Merge text and images ...

[View in documentation](modular_aria.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._next import divide_to_patches   logger = logging.get_logger(__name__)   def sequential_experts_gemm(token_sta...

[View in documentation](modular_aria.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 2

Context: ...patches         ]         return patches      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](modular_aria.py_docs.md)

### `get_patch_output_size`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_patch_output_size, select_best_resolution from ...image_transforms ...

[View in documentation](modular_aria.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_aria.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config.num_hidden_layers)]         )         self.gradient_checkpointing = False         self.post_init()   class AriaText...

[View in documentation](modular_aria.py_docs.md)

### `grid_pinpoints`

Occurrences: 5

Context: ...         self,         image: np.ndarray,         grid_pinpoints: list[tuple[int, int]],         patch_size: int, ...

[View in documentation](modular_aria.py_docs.md)

### `grouped_gemm`

Occurrences: 3

Context: ... expert computation.     This module utilizes the grouped_gemm library (https://github.com/fanshiqing/grouped_ge...

[View in documentation](modular_aria.py_docs.md)

### `handles`

Occurrences: 3

Context: ...aTextConfig(LlamaConfig):     r"""     This class handles the configuration for the text component of the A...

[View in documentation](modular_aria.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...j and gate_proj layers in the MLP layers.         head_dim (`int`, *optional*):             The attention he...

[View in documentation](modular_aria.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_aria.py_docs.md)

### `hidden_features`

Occurrences: 6

Context: ...):             Input embedding dimension.         hidden_features (`int`):             Hidden dimension of the feed...

[View in documentation](modular_aria.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...s_ids` passed when calling [`LlamaModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_aria.py_docs.md)

### `hidden_states`

Occurrences: 27

Context: ...f.act = ACT2FN["gelu_new"]      def forward(self, hidden_states):         hidden_states = self.act(self.linear_in...

[View in documentation](modular_aria.py_docs.md)

### `image_attn_mask`

Occurrences: 3

Context: ...mask, output_hidden_states=True         )         image_attn_mask = None         if patch_attention_mask is not Non...

[View in documentation](modular_aria.py_docs.md)

### `image_features`

Occurrences: 10

Context: ...    vision features.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modular_aria.py_docs.md)

### `image_hidden_states`

Occurrences: 1

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_aria.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...ngs")          if images is not None:             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](modular_aria.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modular_aria.py_docs.md)

### `image_mean`

Occurrences: 15

Context: ...ialize the AriaImageProcessor.      Args:         image_mean (`list`, *optional*, defaults to [0.5, 0.5, 0.5])...

[View in documentation](modular_aria.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ...._create_patch_attention_mask(pixel_mask)         image_outputs = self.vision_tower(             pixel_values, pa...

[View in documentation](modular_aria.py_docs.md)

### `image_processing_llava_next`

Occurrences: 1

Context: ...    LlavaModelOutputWithPast, ) from ..llava_next.image_processing_llava_next import divide_to_patches   logger = logging.get_l...

[View in documentation](modular_aria.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_patc...

[View in documentation](modular_aria.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ... and the LLama slow tokenizer.      Args:         image_processor (`AriaImageProcessor`, *optional*):             T...

[View in documentation](modular_aria.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](modular_aria.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...   possible_resolutions = grid_pinpoints          image_size = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](modular_aria.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](modular_aria.py_docs.md)

### `image_std`

Occurrences: 15

Context: ...           Mean values for normalization.         image_std (`list`, *optional*, defaults to [0.5, 0.5, 0.5])...

[View in documentation](modular_aria.py_docs.md)

### `image_token`

Occurrences: 5

Context: ...or k, v in size_conversion.items()}          self.image_token = tokenizer.image_token         self.image_token_...

[View in documentation](modular_aria.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...odel_type = "aria"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](modular_aria.py_docs.md)

### `image_token_index`

Occurrences: 6

Context: ...pping of patch sizes to query dimensions.         image_token_index (`int`, *optional*, defaults to 9):             I...

[View in documentation](modular_aria.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...patch_output_size, select_best_resolution from ...image_transforms import PaddingMode, convert_to_rgb, pad, resize, ...

[View in documentation](modular_aria.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](modular_aria.py_docs.md)

### `images_kwargs`

Occurrences: 12

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](modular_aria.py_docs.md)

### `in_features`

Occurrences: 15

Context: ...torch.Tensor): Input tensor of shape (num_tokens, in_features).         expert_weights (torch.Tensor): Weight t...

[View in documentation](modular_aria.py_docs.md)

### `index_copy_`

Occurrences: 1

Context: ...utput.device,         )         unpermuted_tokens.index_copy_(0, sorted_indices, expert_output)         unpermu...

[View in documentation](modular_aria.py_docs.md)

### `index_select`

Occurrences: 1

Context: ..._indices)         permuted_tokens = hidden_states.index_select(0, sorted_indices // self.config.moe_topk)       ...

[View in documentation](modular_aria.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](modular_aria.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](modular_aria.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_aria.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...lama 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_aria.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ..._dimension_format(patch, channel_dim=data_format, input_channel_dim=input_data_format)             for patch in patch...

[View in documentation](modular_aria.py_docs.md)

### `input_data_format`

Occurrences: 42

Context: ...annelDimension] = ChannelDimension.FIRST,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](modular_aria.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...ture`] with the following fields:             - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](modular_aria.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...riaTextConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     _no_split_modules = ["Ari...

[View in documentation](modular_aria.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_aria.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`LlamaModel`]         hidde...

[View in documentation](modular_aria.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_aria.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_aria.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](modular_aria.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_aria.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_aria.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_aria.py_docs.md)

### `key_value_states`

Occurrences: 11

Context: ... nn.LayerNorm(hidden_size)      def forward(self, key_value_states, hidden_states, attn_mask=None):         """     ...

[View in documentation](modular_aria.py_docs.md)

### `kv_dim`

Occurrences: 2

Context: ...ig.vision_config.num_attention_heads         self.kv_dim = config.vision_config.hidden_size         self.h...

[View in documentation](modular_aria.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_aria.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return AriaModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_aria.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...ject for the text component of the model.         layer_idx (`int`):             Index of the layer.     """ ...

[View in documentation](modular_aria.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ....dropout = nn.Dropout(dropout_rate)          self.layer_norm = nn.LayerNorm(hidden_size)         self.layer_no...

[View in documentation](modular_aria.py_docs.md)

### `layer_norm_kv`

Occurrences: 2

Context: ...yer_norm = nn.LayerNorm(hidden_size)         self.layer_norm_kv = nn.LayerNorm(hidden_size)      def forward(self...

[View in documentation](modular_aria.py_docs.md)

### `linear_in`

Occurrences: 2

Context: ...put_dim):         super().__init__()         self.linear_in = nn.Linear(in_features, hidden_features, bias=Fa...

[View in documentation](modular_aria.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...atures, hidden_features, bias=False)         self.linear_out = nn.Linear(hidden_features, output_dim, bias=Fal...

[View in documentation](modular_aria.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...lavaModel,     LlavaModelOutputWithPast, ) from ..llava_next.image_processing_llava_next import divide_to_patc...

[View in documentation](modular_aria.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...el, LlamaForCausalLM):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_aria.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> # Note that passing the image urls (...

[View in documentation](modular_aria.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...sk.flatten(1)             image_attn_mask = torch.logical_not(flattened_mask)          selected_image_feature =...

[View in documentation](modular_aria.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         cache_posi...

[View in documentation](modular_aria.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_aria.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](modular_aria.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_aria.py_docs.md)

### `max_image_size`

Occurrences: 32

Context: ...ndard deviation values for normalization.         max_image_size (`int`, *optional*, defaults to 980):            ...

[View in documentation](modular_aria.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batc...

[View in documentation](modular_aria.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_aria.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...he rescaling factor that would bring the image to max_size in its larger dimension                 h, w = ge...

[View in documentation](modular_aria.py_docs.md)

### `max_value_projector_patch_to_query_dict`

Occurrences: 2

Context: ...ojector_patch_to_query_dict.items()}         self.max_value_projector_patch_to_query_dict = max(self.projector_patch_to_query_dict.values()...

[View in documentation](modular_aria.py_docs.md)

### `min_image_size`

Occurrences: 14

Context: ... to 980):             Maximum image size.         min_image_size (`int`, *optional*, defaults to 336):            ...

[View in documentation](modular_aria.py_docs.md)

### `mlp_bias`

Occurrences: 1

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_aria.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](modular_aria.py_docs.md)

### `model_input_names`

Occurrences: 6

Context: ...filter to use if resizing the image.     """      model_input_names = ["pixel_values", "pixel_mask", "num_crops"]    ...

[View in documentation](modular_aria.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ts_to_keep=None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_aria.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...       The number of shared experts.     """      model_type = "aria_text"     base_config_key = "text_config"...

[View in documentation](modular_aria.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_util...

[View in documentation](modular_aria.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...nfiguration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_aria.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...PreTrainedModel,     LlamaRMSNorm, ) from ..llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_aria.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_aria.py_docs.md)

### `moe_num_experts`

Occurrences: 9

Context: ... will default to hidden_size // num_heads         moe_num_experts (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_aria.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 5

Context: ...f top experts to route to for each token.         moe_num_shared_experts (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_aria.py_docs.md)

### `moe_topk`

Occurrences: 8

Context: ...  The number of experts in the MoE layer.         moe_topk (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_aria.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.multi_modal_projector = AriaProjector(config)      def _create_patch_at...

[View in documentation](modular_aria.py_docs.md)

### `multihead_attn`

Occurrences: 2

Context: ...e0244fe1/aria/model/projector.py#L48         self.multihead_attn = nn.MultiheadAttention(hidden_size, num_heads, b...

[View in documentation](modular_aria.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...The resized and padded image.         """         new_height, new_width = get_patch_output_size(image, target_...

[View in documentation](modular_aria.py_docs.md)

### `new_resolution`

Occurrences: 2

Context: ...ile maintaining aspect ratio.         """         new_resolution = get_patch_output_size(image, target_resolution,...

[View in documentation](modular_aria.py_docs.md)

### `new_size`

Occurrences: 7

Context: ...w)                 if w >= h:                     new_size = (max(int(h * scale), min_image_size), max_image...

[View in documentation](modular_aria.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...and padded image.         """         new_height, new_width = get_patch_output_size(image, target_resolution,...

[View in documentation](modular_aria.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...attentions": AriaTextAttention,     }      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_aria.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_aria.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...mension.FIRST`:                         image in (num_channels, height, width) format.                     - `"c...

[View in documentation](modular_aria.py_docs.md)

### `num_crops`

Occurrences: 14

Context: ...del_input_names = ["pixel_values", "pixel_mask", "num_crops"]      def __init__(         self,         image_...

[View in documentation](modular_aria.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...t_weights (torch.Tensor): Weight tensor of shape (num_experts, in_features, out_features).         tokens_per_e...

[View in documentation](modular_aria.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...nsion. If None, it will default to hidden_size // num_heads         moe_num_experts (`int`, *optional*, defau...

[View in documentation](modular_aria.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...     The size of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_aria.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...r self.image_processor.max_image_size             num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](modular_aria.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...age_size in image_sizes             ]             num_image_tokens = [self.size_conversion[max_size] * num_patches f...

[View in documentation](modular_aria.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_aria.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_aria.py_docs.md)

### `num_patched`

Occurrences: 1

Context: ...if padding on `height/width`, otherwise it's the `num_patched` dim         if isinstance(padding, int) or len(p...

[View in documentation](modular_aria.py_docs.md)

### `num_patches`

Occurrences: 10

Context: ...               Input tensor of shape (batch_size, num_patches, kv_dim).             attn_mask (`torch.Tensor`, ...

[View in documentation](modular_aria.py_docs.md)

### `num_tokens`

Occurrences: 6

Context: ...ken_states (torch.Tensor): Input tensor of shape (num_tokens, in_features).         expert_weights (torch.Tens...

[View in documentation](modular_aria.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modular_aria.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.shared_experts...

[View in documentation](modular_aria.py_docs.md)

### `original_dtype`

Occurrences: 2

Context: ...lf.route_tokens_to_experts(router_logits)         original_dtype = top_k_index.dtype         tokens_per_expert = t...

[View in documentation](modular_aria.py_docs.md)

### `original_height`

Occurrences: 2

Context: ...lution: tuple, target_resolution: tuple):         original_height, original_width = original_resolution         tar...

[View in documentation](modular_aria.py_docs.md)

### `original_resolution`

Occurrences: 2

Context: ...rn resized_image      def _get_padding_size(self, original_resolution: tuple, target_resolution: tuple):         origin...

[View in documentation](modular_aria.py_docs.md)

### `original_shape`

Occurrences: 3

Context: ...en_states: torch.Tensor) -> torch.Tensor:         original_shape = hidden_states.shape         hidden_states = hid...

[View in documentation](modular_aria.py_docs.md)

### `original_width`

Occurrences: 2

Context: ...rget_resolution: tuple):         original_height, original_width = original_resolution         target_height, targ...

[View in documentation](modular_aria.py_docs.md)

### `out_features`

Occurrences: 10

Context: ...Weight tensor of shape (num_experts, in_features, out_features).         tokens_per_expert (torch.Tensor): Numbe...

[View in documentation](modular_aria.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...en dimension of the feed-forward network.         output_dim (`int`):             Output dimension.     """   ...

[View in documentation](modular_aria.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...alues, patch_attention_mask=patch_attention_mask, output_hidden_states=True         )         image_attn_mask = None    ...

[View in documentation](modular_aria.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             AriaProcessorKw...

[View in documentation](modular_aria.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...id         if tokenizer is not None and tokenizer.pad_token is None:             tokenizer.pad_token = tokeni...

[View in documentation](modular_aria.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 2):             P...

[View in documentation](modular_aria.py_docs.md)

### `padded_image`

Occurrences: 4

Context: ..._size(new_resolution, target_resolution)          padded_image = self.pad(image, padding=padding)          retur...

[View in documentation](modular_aria.py_docs.md)

### `padding_bottom`

Occurrences: 2

Context: ...t_data_format,                 )                  padding_bottom, padding_right = max_image_size - new_size[0], ma...

[View in documentation](modular_aria.py_docs.md)

### `padding_mode_mapping`

Occurrences: 2

Context: ... = infer_channel_dimension_format(image)          padding_mode_mapping = {             PaddingMode.CONSTANT: "constant",...

[View in documentation](modular_aria.py_docs.md)

### `padding_right`

Occurrences: 2

Context: ...               )                  padding_bottom, padding_right = max_image_size - new_size[0], max_image_size - ...

[View in documentation](modular_aria.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modular_aria.py_docs.md)

### `paste_x`

Occurrences: 3

Context: ..._height, target_width = target_resolution         paste_x, r_x = divmod(target_width - original_width, 2)  ...

[View in documentation](modular_aria.py_docs.md)

### `paste_y`

Occurrences: 3

Context: ... divmod(target_width - original_width, 2)         paste_y, r_y = divmod(target_height - original_height, 2)...

[View in documentation](modular_aria.py_docs.md)

### `patch_attention_mask`

Occurrences: 5

Context: ...elf.config.vision_feature_layer         )         patch_attention_mask = self._create_patch_attention_mask(pixel_mask)  ...

[View in documentation](modular_aria.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...   grid_pinpoints: list[tuple[int, int]],         patch_size: int,         resample: PILImageResampling,      ...

[View in documentation](modular_aria.py_docs.md)

### `patch_to_query_dict`

Occurrences: 5

Context: ...,     ):         super().__init__()          self.patch_to_query_dict = config.projector_patch_to_query_dict         se...

[View in documentation](modular_aria.py_docs.md)

### `patches_subgrid`

Occurrences: 4

Context: ...el_mask is None:             return None          patches_subgrid = pixel_mask.unfold(             dimension=1,    ...

[View in documentation](modular_aria.py_docs.md)

### `perf_train_gpu_many`

Occurrences: 1

Context: ...nt](https://huggingface.co/docs/transformers/main/perf_train_gpu_many#tensor-parallelism) to             understand mor...

[View in documentation](modular_aria.py_docs.md)

### `permuted_tokens`

Occurrences: 2

Context: ..._indices = torch.argsort(flatten_indices)         permuted_tokens = hidden_states.index_select(0, sorted_indices //...

[View in documentation](modular_aria.py_docs.md)

### `pixel_mask`

Occurrences: 25

Context: ...   """      model_input_names = ["pixel_values", "pixel_mask", "num_crops"]      def __init__(         self,  ...

[View in documentation](modular_aria.py_docs.md)

### `pixel_masks`

Occurrences: 3

Context: ...mat(images[0])          pixel_values = []         pixel_masks = []         num_crops = None          for image ...

[View in documentation](modular_aria.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...ing the image.     """      model_input_names = ["pixel_values", "pixel_mask", "num_crops"]      def __init__(  ...

[View in documentation](modular_aria.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_aria.py_docs.md)

### `possible_resolutions`

Occurrences: 2

Context: ...ust be a list of possible resolutions.")          possible_resolutions = grid_pinpoints          image_size = get_image_...

[View in documentation](modular_aria.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.post_init()   class AriaTextForCausalLM(AriaTextPreTrainedM...

[View in documentation](modular_aria.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_aria.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...be overridden by `do_rescale` in             the `preprocess` method.         rescale_factor (`int` or `float`...

[View in documentation](modular_aria.py_docs.md)

### `pretraining_tp`

Occurrences: 1

Context: ...o 2):             End of stream token id.         pretraining_tp (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_aria.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import ImagesKwargs, MultiModalData, ProcessingKw...

[View in documentation](modular_aria.py_docs.md)

### `projector_patch_to_query_dict`

Occurrences: 10

Context: ...    Configuration for the text component.         projector_patch_to_query_dict (`dict`, *optional*):             Mapping of patc...

[View in documentation](modular_aria.py_docs.md)

### `prompt_strings`

Occurrences: 5

Context: ...n[image_inputs.pixel_values.shape[2]]             prompt_strings = []             num_crops = image_inputs.pop("nu...

[View in documentation](modular_aria.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_aria.py_docs.md)

### `query_num`

Occurrences: 2

Context: ...tch_to_query_dict.keys()}."             )         query_num = self.patch_to_query_dict[num_patches]          ...

[View in documentation](modular_aria.py_docs.md)

### `query_number`

Occurrences: 1

Context: ...orch.Tensor`: Output tensor of shape (batch_size, query_number, output_dim).         """         batch_size, num...

[View in documentation](modular_aria.py_docs.md)

### `reconfigures`

Occurrences: 1

Context: ...rocess all tokens without routing.     This class reconfigures the intermediate size in comparison to the LlamaM...

[View in documentation](modular_aria.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...sk is not None:             attn_mask = attn_mask.repeat_interleave(self.num_heads, 0)             attn_mask = attn_m...

[View in documentation](modular_aria.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modular_aria.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](modular_aria.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ...t("max_image_size", self.max_image_size)          resized_height, resized_width = select_best_resolution((height, ...

[View in documentation](modular_aria.py_docs.md)

### `resized_image`

Occurrences: 4

Context: ..._data_format)          # Resize the image         resized_image = resize(image, (new_height, new_width), resample...

[View in documentation](modular_aria.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ...e", self.max_image_size)          resized_height, resized_width = select_best_resolution((height, width), self.sp...

[View in documentation](modular_aria.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ld be attended to by the model (when             `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_aria.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](modular_aria.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...ple: Optional[PILImageResampling] = None,         return_tensors: Optional[Union[str, TensorType]] = "pt",        ...

[View in documentation](modular_aria.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_aria.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_aria.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_aria.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...fig.hidden_size, config.moe_num_experts)      def route_tokens_to_experts(self, router_logits):         top_logits, top_ind...

[View in documentation](modular_aria.py_docs.md)

### `router_logits`

Occurrences: 6

Context: ...m_experts)      def route_tokens_to_experts(self, router_logits):         top_logits, top_indices = torch.topk(ro...

[View in documentation](modular_aria.py_docs.md)

### `select_best_resolution`

Occurrences: 3

Context: ...geProcessor, BatchFeature, get_patch_output_size, select_best_resolution from ...image_transforms import PaddingMode, conv...

[View in documentation](modular_aria.py_docs.md)

### `selected_image_feature`

Occurrences: 2

Context: ...mask = torch.logical_not(flattened_mask)          selected_image_feature = image_outputs.hidden_states[vision_feature_laye...

[View in documentation](modular_aria.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...fig"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_aria.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_aria.py_docs.md)

### `sequential_experts_gemm`

Occurrences: 2

Context: ...hes   logger = logging.get_logger(__name__)   def sequential_experts_gemm(token_states, expert_weights, tokens_per_expert):...

[View in documentation](modular_aria.py_docs.md)

### `shared_expert_output`

Occurrences: 2

Context: ...ates, router_logits).view(original_shape)         shared_expert_output = self.shared_experts(hidden_states.view(original...

[View in documentation](modular_aria.py_docs.md)

### `shared_experts`

Occurrences: 5

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.shared_experts.gate_proj": "colwise",         "layers.*.mlp.shar...

[View in documentation](modular_aria.py_docs.md)

### `size_conversion`

Occurrences: 8

Context: ...ages in a chat into a tokenizable string.         size_conversion (`Dict`, *optional*):             A dictionary in...

[View in documentation](modular_aria.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ted_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)          >>> print(generated_texts[0])     ...

[View in documentation](modular_aria.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_aria.py_docs.md)

### `sorted_indices`

Occurrences: 3

Context: ...       flatten_indices = indices.view(-1)         sorted_indices = torch.argsort(flatten_indices)         permuted...

[View in documentation](modular_aria.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_aria.py_docs.md)

### `split_image`

Occurrences: 18

Context: ...imal resolutions for splitting the image.         split_image (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_aria.py_docs.md)

### `split_resolutions`

Occurrences: 10

Context: ... to 336):             Minimum image size.         split_resolutions (`list`, *optional*, defaults to a list of optima...

[View in documentation](modular_aria.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AriaTextConfig, "vision_config"...

[View in documentation](modular_aria.py_docs.md)

### `super_kwargs`

Occurrences: 4

Context: ...perts: int = 2,         pad_token_id=2,         **super_kwargs,     ):         self.intermediate_size = intermed...

[View in documentation](modular_aria.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...aTextDecoderLayer", "AriaGroupedExpertsGemm"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modular_aria.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...ght, original_width = original_resolution         target_height, target_width = target_resolution         paste_x...

[View in documentation](modular_aria.py_docs.md)

### `target_resolution`

Occurrences: 8

Context: ...ze_for_patching(         self, image: np.ndarray, target_resolution: tuple, resample, input_data_format: ChannelDimen...

[View in documentation](modular_aria.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...idth = original_resolution         target_height, target_width = target_resolution         paste_x, r_x = divmod...

[View in documentation](modular_aria.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...num_crops": num_crops,             },             tensor_type=return_tensors,         )      def _resize_for_pa...

[View in documentation](modular_aria.py_docs.md)

### `text_config`

Occurrences: 16

Context: ...  model_type = "aria_text"     base_config_key = "text_config"     base_model_tp_plan = {         "layers.*.sel...

[View in documentation](modular_aria.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](modular_aria.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...rgs: AriaImagesKwargs      _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](modular_aria.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...github.com/pytorch/pytorch/issues/76232).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_aria.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ... import PaddingMode, convert_to_rgb, pad, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](modular_aria.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](modular_aria.py_docs.md)

### `token_states`

Occurrences: 6

Context: ...et_logger(__name__)   def sequential_experts_gemm(token_states, expert_weights, tokens_per_expert):     """     ...

[View in documentation](modular_aria.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_aria.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             AriaProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_aria.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](modular_aria.py_docs.md)

### `tokens_per_expert`

Occurrences: 9

Context: ...ential_experts_gemm(token_states, expert_weights, tokens_per_expert):     """     Compute the matrix multiplication (...

[View in documentation](modular_aria.py_docs.md)

### `tokens_per_image`

Occurrences: 2

Context: ...to the num_crops and tokens per image             tokens_per_image = self.size_conversion[image_inputs.pixel_values....

[View in documentation](modular_aria.py_docs.md)

### `top_indices`

Occurrences: 2

Context: ...experts(self, router_logits):         top_logits, top_indices = torch.topk(router_logits, k=self.config.moe_top...

[View in documentation](modular_aria.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...n_states, router_logits) -> torch.Tensor:         top_k_index, top_k_weights = self.route_tokens_to_experts(rou...

[View in documentation](modular_aria.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ter_logits) -> torch.Tensor:         top_k_index, top_k_weights = self.route_tokens_to_experts(router_logits)    ...

[View in documentation](modular_aria.py_docs.md)

### `top_logits`

Occurrences: 2

Context: ...e_tokens_to_experts(self, router_logits):         top_logits, top_indices = torch.topk(router_logits, k=self.c...

[View in documentation](modular_aria.py_docs.md)

### `torch`

Occurrences: 66

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modular_aria.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...            document](https://huggingface.co/docs/transformers/main/perf_train_gpu_many#tensor-parallelism) to  ...

[View in documentation](modular_aria.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... import AutoProcessor, AutoModel         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modular_aria.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...instance(module, AriaProjector):             init.trunc_normal_(module.query, std=self.config.initializer_range) ...

[View in documentation](modular_aria.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_aria.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Iterable from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_aria.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...None:             tokenizer.pad_token = tokenizer.unk_token          super().__init__(image_processor, tokeni...

[View in documentation](modular_aria.py_docs.md)

### `unpermuted_tokens`

Occurrences: 5

Context: ... self.fc2(fc1_output, tokens_per_expert)          unpermuted_tokens = torch.zeros(             (top_k_weights.shape[0...

[View in documentation](modular_aria.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](modular_aria.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_aria.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_aria.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...mod...

[View in documentation](modular_aria.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...modeling_flash_attention_utils import ...

[View in documentation](modular_aria.py_docs.md)

### `vision_config`

Occurrences: 18

Context: ...Config`] for more information.      Args:         vision_config (`AriaVisionConfig` or `dict`, *optional*):      ...

[View in documentation](modular_aria.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](modular_aria.py_docs.md)

### `vision_feature_layer`

Occurrences: 16

Context: ...  Configuration for the vision component.         vision_feature_layer (`int`, *optional*, defaults to -1):             ...

[View in documentation](modular_aria.py_docs.md)

### `vision_tower`

Occurrences: 5

Context: ...d(             dimension=1,             size=self.vision_tower.config.patch_size,             step=self.vision_t...

[View in documentation](modular_aria.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...of Experts (MoE) architecture.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_aria.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](modular_aria.py_docs.md)

### `zero_tensor`

Occurrences: 2

Context: ... the beginning for offset index's convenience     zero_tensor = torch.zeros(1, dtype=torch.long, device=cumsum_...

[View in documentation](modular_aria.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](modular_aria.py_docs.md)

