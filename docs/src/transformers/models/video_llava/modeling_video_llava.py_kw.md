# Keywords: modeling_video_llava.py

**File**: `src/transformers/models/video_llava/modeling_video_llava.py`
**Keywords extracted**: 178

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_video_llava.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ... Pixel values can be obtained using             [`AutoImageProcessor`]. See [`VideoLlavaImageProcessor.__call__`] for ...

[View in documentation](modeling_video_llava.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from .configuration_video_llava import VideoLlava...

[View in documentation](modeling_video_llava.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_video_llava.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...xin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_video_llava.py_docs.md)

### `FloatTensor`

Occurrences: 37

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_video_llava.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_video_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_video_llava.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_video_llava.py_docs.md)

### `InputContainer`

Occurrences: 1

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modeling_video_llava.py_docs.md)

### `LanguageBind`

Occurrences: 2

Context: ...deoLlavaForConditionalGeneration.from_pretrained("LanguageBind/Video-LLaVA-7B-hf")         >>> processor = Video...

[View in documentation](modeling_video_llava.py_docs.md)

### `LlavaMultiModalProjector`

Occurrences: 1

Context: ...ied from transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->VideoLlava class VideoLlavaMultiModal...

[View in documentation](modeling_video_llava.py_docs.md)

### `LlavaProcessor`

Occurrences: 2

Context: ...deoLlavaImageProcessor.__call__`] for details ([]`LlavaProcessor`] uses             [`VideoLlavaImageProcessor`] f...

[View in documentation](modeling_video_llava.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...lder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,       ...

[View in documentation](modeling_video_llava.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_video_llava.py_docs.md)

### `Optional`

Occurrences: 50

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_video_llava.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_video_llava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch VideoLlava model."""  from dataclasses import dat...

[View in documentation](modeling_video_llava.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_video_llava.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_video_llava.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_video_llava.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...egy not in ["default", "full"]:             raise ValueError(f"Unexpected select feature strategy: {self.confi...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlava`

Occurrences: 6

Context: ...s and # limitations under the License. """PyTorch VideoLlava model."""  from dataclasses import dataclass from...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class VideoLlavaCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaConfig`

Occurrences: 5

Context: ... AutoModel from .configuration_video_llava import VideoLlavaConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class VideoLlavaForConditionalGeneration(VideoLlavaPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaImageProcessor`

Occurrences: 4

Context: ...d using             [`AutoImageProcessor`]. See [`VideoLlavaImageProcessor.__call__`] for details ([]`LlavaProcessor`] uses ...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaModel`

Occurrences: 3

Context: ... without language modeling head.     """, ) class VideoLlavaModel(VideoLlavaPreTrainedModel):     _checkpoint_conve...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaModelOutputWithPast`

Occurrences: 3

Context: ...or VideoLlava base model outputs.     """ ) class VideoLlavaModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaMultiModalProjector`

Occurrences: 2

Context: ...aMultiModalProjector with Llava->VideoLlava class VideoLlavaMultiModalProjector(nn.Module):     def __init__(self, config: VideoL...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class VideoLlavaPreTrainedModel(PreTrainedModel):     config: VideoLlavaConfig   ...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaProcessor`

Occurrences: 2

Context: ...hub_download         >>> from transformers import VideoLlavaProcessor, VideoLlavaForConditionalGeneration           >>>...

[View in documentation](modeling_video_llava.py_docs.md)

### `VideoLlavaVisionAttention`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["VideoLlavaVisionAttention"]     _skip_keys_device_placement = "past_key_val...

[View in documentation](modeling_video_llava.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...VideoLlavaMultiModalProjector(nn.Module):     def __init__(self, config: VideoLlavaConfig):         super()....

[View in documentation](modeling_video_llava.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_video_llava.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ... transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_video_llava.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...deos: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_video_llava.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_video_llava.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: VideoLlavaConfig     base_model_prefix = ""     input_modalities = ["image", "video", "t...

[View in documentation](modeling_video_llava.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...te(**inputs, max_length=80)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_video_llava.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...ptional*):         A `torch.FloatTensor` of size (batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_video_llava.py_docs.md)

### `batch_size_vid`

Occurrences: 2

Context: ...lf.config.vision_feature_layer         )          batch_size_vid, num_frames, channels, height, width = pixel_valu...

[View in documentation](modeling_video_llava.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_video_llava.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_video_llava.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_video_llava.py_docs.md)

### `causal_mask`

Occurrences: 14

Context: ...and requires no inversion or slicing.             causal_mask = attention_mask         else:             min_dt...

[View in documentation](modeling_video_llava.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...lizer_range         )         if hasattr(module, "class_embedding"):             init.normal_(module.class_embeddin...

[View in documentation](modeling_video_llava.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "USER:  Why is this video funny...

[View in documentation](modeling_video_llava.py_docs.md)

### `configuration_video_llava`

Occurrences: 1

Context: ...tuple, logging from ..auto import AutoModel from .configuration_video_llava import VideoLlavaConfig   logger = logging.get_lo...

[View in documentation](modeling_video_llava.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for VideoLlava base model outp...

[View in documentation](modeling_video_llava.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...rch VideoLlava model."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_video_llava.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...he License. """PyTorch VideoLlava model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_video_llava.py_docs.md)

### `each`

Occurrences: 4

Context: ... scores of the language modeling head (scores for each vocabulary token before SoftMax).     past_key_va...

[View in documentation](modeling_video_llava.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modeling_video_llava.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: VideoLla...

[View in documentation](modeling_video_llava.py_docs.md)

### `end_index`

Occurrences: 2

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modeling_video_llava.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_video_llava.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_video_llava.py_docs.md)

### `forward`

Occurrences: 4

Context: ...nfig.multimodal_projector_bias         )      def forward(self, image_features):         hidden_states = se...

[View in documentation](modeling_video_llava.py_docs.md)

### `from`

Occurrences: 27

Context: ...der the License. """PyTorch VideoLlava model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_video_llava.py_docs.md)

### `from_config`

Occurrences: 3

Context: ...it__(config)         self.video_tower = AutoModel.from_config(config.vision_config)         self.image_tower = ...

[View in documentation](modeling_video_llava.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   >>> model = VideoLlavaForConditionalGeneration.from_pretrained("LanguageBind/Video-LLaVA-7B-hf")         >>> pro...

[View in documentation](modeling_video_llava.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_length=80)        ...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values_images: torch...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...ot None else -1         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._llava import VideoLlavaConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...       return video_features, num_frames      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_video_llava.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ..._outputs)          return image_features      def get_video_features(         self,         pixel_values_videos: torch...

[View in documentation](modeling_video_llava.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...import av         >>> from huggingface_hub import hf_hub_download         >>> from transformers import VideoLlavaPr...

[View in documentation](modeling_video_llava.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...of size (batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_video_llava.py_docs.md)

### `hidden_states`

Occurrences: 18

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_video_llava.py_docs.md)

### `hs_pool`

Occurrences: 6

Context: ... = image_outputs[:, 1:]         else:             hs_pool = [image_outputs.hidden_states[layer_idx] for lay...

[View in documentation](modeling_video_llava.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...umpy as np         >>> import av         >>> from huggingface_hub import hf_hub_download         >>> from transform...

[View in documentation](modeling_video_llava.py_docs.md)

### `image`

Occurrences: 11

Context: ...  base_model_prefix = ""     input_modalities = ["image", "video", "text"]     supports_gradient_checkpoi...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_features`

Occurrences: 17

Context: ...l_projector_bias         )      def forward(self, image_features):         hidden_states = self.linear_1(image_fea...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_length`

Occurrences: 2

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_outputs`

Occurrences: 8

Context: ...config.vision_feature_select_strategy}")          image_outputs = self.image_tower(pixel_values_images, output_hi...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)):             The tensors correspond...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_video_llava.py_docs.md)

### `image_tower`

Occurrences: 6

Context: ...el.from_config(config.vision_config)         self.image_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_video_llava.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_video_llava.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...s(module)         std = (             self.config.initializer_range             if hasattr(self.config, "initializer_...

[View in documentation](modeling_video_llava.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...  def get_placeholder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.F...

[View in documentation](modeling_video_llava.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...: VideoLlavaConfig     base_model_prefix = ""     input_modalities = ["image", "video", "text"]     supports_gradien...

[View in documentation](modeling_video_llava.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ...elf,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,         image_features: Optio...

[View in documentation](modeling_video_llava.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_video_llava.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_video_llava.py_docs.md)

### `language_model`

Occurrences: 14

Context: ...nedModel):     _checkpoint_conversion_mapping = {"language_model.model": "language_model"}      def __init__(self,...

[View in documentation](modeling_video_llava.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...er projecting the last hidden state.     """      last_hidden_state: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_video_llava.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...           hs_pool = [image_outputs.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modeling_video_llava.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ....multi_modal_projector",         "^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_video_llava.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_video_llava.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_video_llava.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_video_llava.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_video_llava.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          if p...

[View in documentation](modeling_video_llava.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...      >>> generate_ids = model.generate(**inputs, max_length=80)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_video_llava.py_docs.md)

### `min_dtype`

Occurrences: 3

Context: ...l_mask = attention_mask         else:             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_video_llava.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_video_llava.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_video_llava.py_docs.md)

### `modeling_gptj`

Occurrences: 1

Context: ...method     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_...

[View in documentation](modeling_video_llava.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ... = None   # Copied from transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->VideoLlava c...

[View in documentation](modeling_video_llava.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_video_llava.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_video_llava.py_docs.md)

### `multi_modal_projector`

Occurrences: 7

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = VideoLlavaMultiModalProjector(config)         s...

[View in documentation](modeling_video_llava.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 2

Context: ....text_config.hidden_size,             bias=config.multimodal_projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modeling_video_llava.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_video_llava.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ... image_features.shape[1]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_video_llava.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_video_llava.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...mages (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)):             The tensor...

[View in documentation](modeling_video_llava.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ize * the number of vision feature layers         num_feature_layers = 1 if isinstance(config.vision_feature_layer, in...

[View in documentation](modeling_video_llava.py_docs.md)

### `num_frames`

Occurrences: 9

Context: ...    A `torch.FloatTensor`  of size `(batch_size * num_frames, num_videos, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_video_llava.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...       A `torch.FloatTensor` of size (batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_video_llava.py_docs.md)

### `num_videos`

Occurrences: 3

Context: ....FloatTensor`  of size `(batch_size * num_frames, num_videos, sequence_length, hidden_size)`.         video_hi...

[View in documentation](modeling_video_llava.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ge         >>> import requests         >>> import numpy as np         >>> import av         >>> from hugg...

[View in documentation](modeling_video_llava.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_video_llava.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...e_outputs = self.image_tower(pixel_values_images, output_hidden_states=True)          # If we have one vision feature la...

[View in documentation](modeling_video_llava.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...odel.from_config(config.text_config)         self.pad_token_id = self.config.pad_token_id if self.config.pad_tok...

[View in documentation](modeling_video_llava.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_video_llava.py_docs.md)

### `past_key_values`

Occurrences: 20

Context: ...avaModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_video_llava.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...eight, width = pixel_values_videos.shape          pixel_values = pixel_values_videos.reshape(batch_size_vid * nu...

[View in documentation](modeling_video_llava.py_docs.md)

### `pixel_values_images`

Occurrences: 18

Context: ...    def get_image_features(         self,         pixel_values_images: torch.FloatTensor,         vision_feature_layer:...

[View in documentation](modeling_video_llava.py_docs.md)

### `pixel_values_videos`

Occurrences: 15

Context: ...    def get_video_features(         self,         pixel_values_videos: torch.FloatTensor,         vision_feature_layer:...

[View in documentation](modeling_video_llava.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_video_llava.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...fig.pad_token_id is not None else -1         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_video_llava.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_video_llava.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_video_llava.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modeling_video_llava.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_video_llava.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ...eoLlavaForConditionalGeneration           >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modeling_video_llava.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/videos-test", filename="sampl...

[View in documentation](modeling_video_llava.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ng-hf/videos-test", filename="sample_demo_1.mp4", repo_type="dataset")         >>> container = av.open(video_...

[View in documentation](modeling_video_llava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> import numpy as np         >>> import...

[View in documentation](modeling_video_llava.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_video_llava.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... >>> inputs = processor(text=prompt, videos=clip, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_video_llava.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...rch.FloatTensor` of size (batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_video_llava.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_video_llava.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_video_llava.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_video_llava.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_video_llava.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_video_llava.py_docs.md)

### `special_video_mask`

Occurrences: 11

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_video_llava.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modeling_video_llava.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...input_modalities = ["image", "video", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["VideoLlavaVision...

[View in documentation](modeling_video_llava.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...rch.Tensor,         sequence_length: int,         target_length: int,         dtype: torch.dtype,         cache_p...

[View in documentation](modeling_video_llava.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...den_size * num_feature_layers,             config.text_config.hidden_size,             bias=config.multimodal_p...

[View in documentation](modeling_video_llava.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])          >>> mo...

[View in documentation](modeling_video_llava.py_docs.md)

### `torch`

Occurrences: 71

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_video_llava.py_docs.md)

### `total_frames`

Occurrences: 3

Context: ...ple uniformly 8 frames from the video         >>> total_frames = container.streams.video[0].frames         >>> i...

[View in documentation](modeling_video_llava.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_video_llava.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ...model_inputs      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_video_llava.py_docs.md)

### `transformers.models.llava.modeling_llava.LlavaMultiModalProjector`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->VideoLlava class VideoLlavaMultiModal...

[View in documentation](modeling_video_llava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_video_llava.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_video_llava.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         vision_feature_layer = (             visi...

[View in documentation](modeling_video_llava.py_docs.md)

### `video_features`

Occurrences: 18

Context: ...    vision features.         Returns:             video_features (`torch.Tensor`): Video feature tensor of shape `...

[View in documentation](modeling_video_llava.py_docs.md)

### `video_hidden_states`

Occurrences: 9

Context: ...r and after projecting the last hidden state.     video_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_video_llava.py_docs.md)

### `video_outputs`

Occurrences: 3

Context: ...id * num_frames, channels, height, width)         video_outputs = self.video_tower(pixel_values, output_hidden_st...

[View in documentation](modeling_video_llava.py_docs.md)

### `video_path`

Occurrences: 2

Context: ...nWhy is this video funny? ASSISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/vid...

[View in documentation](modeling_video_llava.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.video_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_video_llava.py_docs.md)

### `video_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.video_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_video_llava.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...    self.linear_1 = nn.Linear(             config.vision_config.hidden_size * num_feature_layers,             con...

[View in documentation](modeling_video_llava.py_docs.md)

### `vision_feature_layer`

Occurrences: 39

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layer, int) else len(config.vision_feature_layer)      ...

[View in documentation](modeling_video_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 27

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,     ):         """        ...

[View in documentation](modeling_video_llava.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_video_llava.py_docs.md)

