# Keywords: modeling_llava_next_video.py

**File**: `src/transformers/models/llava_next_video/modeling_llava_next_video.py`
**Keywords extracted**: 226

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from .configuration_llava_next_video import Llava...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...>> import av         >>> from transformers import AutoProcessor, LlavaNextVideoForConditionalGeneration          ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_llava_next_video.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ion from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `FloatTensor`

Occurrences: 33

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...image_processing_utils import select_best...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `Image`

Occurrences: 4

Context: ...    logger.warning_once(                         "Image feature shape does not line up with the provided ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `InputContainer`

Occurrences: 1

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["LlamaDecoderLayer"]     _skip_keys_device_placement = "past_key_val...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideo`

Occurrences: 1

Context: ...ocstring(     custom_intro="""     Base class for LlavaNextVideo causal language model (or autoregressive) outputs...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class LlavaNextVideoCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoConfig`

Occurrences: 5

Context: ...Model from .configuration_llava_next_video import LlavaNextVideoConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class LlavaNextVideoForConditionalGeneration(LlavaNextVideoPreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoModel`

Occurrences: 4

Context: ...ros_(module.bias)         elif isinstance(module, LlavaNextVideoModel):             embed_std = 1 / math.sqrt(self.conf...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class LlavaNextVideoModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoMultiModalProjector`

Occurrences: 2

Context: ...l.flatten(2).transpose(1, 2).contiguous()   class LlavaNextVideoMultiModalProjector(nn.Module):     def __init__(self, config: LlavaN...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoPooler`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class LlavaNextVideoPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class LlavaNextVideoPreTrainedModel(PreTrainedModel):     config: LlavaNextVideoConfi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...resolution.      Args:         image_size (`torch.LongTensor` or `np.ndarray` or `tuple[int, int]`):          ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `Optional`

Occurrences: 51

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...mage(tensor, original_size):     """     Unpads a PyTorch tensor of a padded and resized image.      Args: ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_llava_next_video.py_docs.md)

### `TypeError`

Occurrences: 5

Context: ...t isinstance(grid_pinpoints, list):         raise TypeError("grid_pinpoints should be a list of tuples or lis...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...de,             )         else:             raise ValueError(f"Unknown pooling mode: {mode}. Has to be one of ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...   class LlavaNextVideoPooler(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         std = getattr(self.config,...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ...   return model_inputs      @staticmethod     def _prepare_4d_causal_attention_mask_with_cache_position(         attention_mask: torch.Tensor,         se...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `all_feat_len`

Occurrences: 1

Context: ...        image_features (`torch.Tensor` of shape `(all_feat_len, embed_dim)`)             feature_lens (`list[int...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...sizes: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `base_image_feature`

Occurrences: 2

Context: ...   if image_feature.shape[0] > 1:                 base_image_feature = image_feature[0]                 image_feature ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...ainedModel):     config: LlavaNextVideoConfig     base_model_prefix = ""     input_modalities = ["image", "video", "t...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...nputs_video, max_length=50)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `best_resolution`

Occurrences: 2

Context: ...}")         image_size = image_size.tolist()      best_resolution = select_best_resolution(image_size, grid_pinpoin...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `causal_mask`

Occurrences: 14

Context: ...and requires no inversion or slicing.             causal_mask = attention_mask         else:             min_dt...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "USER:\nWhy is this video funny...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `configuration_llava_next_video`

Occurrences: 1

Context: ...tuple, logging from ..auto import AutoModel from .configuration_llava_next_video import LlavaNextVideoConfig   logger = logging.ge...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `current_aspect_ratio`

Occurrences: 2

Context: ...pect_ratio = original_width / original_height     current_aspect_ratio = current_width / current_height      if original...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `current_height`

Occurrences: 5

Context: ...iginal_height, original_width = original_size     current_height, current_width = tensor.shape[1:]      original_a...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `current_width`

Occurrences: 5

Context: ...riginal_width = original_size     current_height, current_width = tensor.shape[1:]      original_aspect_ratio = o...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava outputs, with hidden...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...the License.  import math from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... limitations under the License.  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...rom_pretrained("llava-hf/LLaVA-NeXT-Video-7B-hf", device_map="auto")         >>> processor = AutoProcessor.fro...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...mages, each of shape `(num_patches, image_length, embed_dim)`)                 List of image feature tensor, ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `embed_std`

Occurrences: 4

Context: ...nstance(module, LlavaNextVideoModel):             embed_std = 1 / math.sqrt(self.config.text_config.hidden_si...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: LlavaNex...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `end_index`

Occurrences: 2

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `feature_lens`

Occurrences: 7

Context: ...of shape `(all_feat_len, embed_dim)`)             feature_lens (`list[int]`)                 token length of eac...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `forward`

Occurrences: 4

Context: ...o be one of [`average`, `max`, `conv`]")      def forward(self, image_features):         ori_width = int(ma...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `from`

Occurrences: 35

Context: ...#           This file was automatically generated from src/transformers/models/llava_next_video/modular_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...>> model = LlavaNextVideoForConditionalGeneration.from_pretrained("llava-hf/LLaVA-NeXT-Video-7B-hf", device_map="au...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...e)          >>> # Generate from video         >>> generate_ids = model.generate(**inputs_video, max_length=50)  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_anyres_image_grid_shape`

Occurrences: 2

Context: ...ule.image_newline, mean=0.0, std=embed_std)   def get_anyres_image_grid_shape(image_size, grid_pinpoints, patch_size):     """ ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ... return new_image_features, feature_lens      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...oPooler(config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eo import LlavaNextVideoConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...         )         return image_features      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...ttr(self.config, "initializer_range", self.config.get_text_config().initializer_range)          if isinstance(modul...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `get_video_features`

Occurrences: 4

Context: ...os is not None:             video_features = self.get_video_features(                 pixel_values_videos,            ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `grid_pinpoints`

Occurrences: 11

Context: ...td)   def get_anyres_image_grid_shape(image_size, grid_pinpoints, patch_size):     """     Calculate the shape of ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `hf_hub_download`

Occurrences: 1

Context: ...video funny? ASSISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/videos-test", filenam...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `hidden_states`

Occurrences: 17

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `hs_pool`

Occurrences: 4

Context: ...s[vision_feature_layer]         else:             hs_pool = [image_features.hidden_states[layer_idx] for la...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image`

Occurrences: 30

Context: ...  base_model_prefix = ""     input_modalities = ["image", "video", "text"]     supports_gradient_checkpoi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_feature`

Occurrences: 31

Context: ...    """         Reshape, unpad and then pack each image_feature into a single image_features tensor containing al...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_features`

Occurrences: 37

Context: ...average`, `max`, `conv`]")      def forward(self, image_features):         ori_width = int(math.sqrt(image_feature...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_features_spatial`

Occurrences: 2

Context: ...batch_size, _, dim = image_features.shape         image_features_spatial = image_features.view(batch_size, ori_height, ori...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_features_spatial_pool`

Occurrences: 2

Context: ...ght, ori_height, dim).permute(0, 3, 1, 2)         image_features_spatial_pool = self.pool(image_features_spatial)          retu...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 2

Context: ...sizes[image_idx],                     self.config.image_grid_pinpoints,                     self.config.vision_config.im...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_idx`

Occurrences: 3

Context: ...atures = []         feature_lens = []         for image_idx, image_feature in enumerate(image_features):     ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_length`

Occurrences: 2

Context: ...f length num_images, each of shape `(num_patches, image_length, embed_dim)`)                 List of image featu...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_newline`

Occurrences: 15

Context: ...nfig.hidden_size)             init.normal_(module.image_newline, mean=0.0, std=embed_std)   def get_anyres_image_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_num_patches`

Occurrences: 4

Context: ...ture_select_strategy         )          # ! infer image_num_patches from image_sizes         image_num_patches = [   ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...image_processing_utils import select_best_resolution from ...modeling_fl...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_size`

Occurrences: 32

Context: ...", config.vision_config.hidden_size)         self.image_size = (config.vision_config.image_size // config.visi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_size_to_num_patches`

Occurrences: 2

Context: ...n height // patch_size, width // patch_size   def image_size_to_num_patches(image_size, grid_pinpoints, patch_size: int):    ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_sizes`

Occurrences: 23

Context: ...    def pack_image_features(self, image_features, image_sizes, vision_feature_select_strategy, image_newline=No...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...           self.pool = nn.Conv2d(                 in_channels=config.vision_config.hidden_size,                ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_llava_next_video.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...elf, module):         std = getattr(self.config, "initializer_range", self.config.get_text_config().initializer_range...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...  def get_placeholder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.F...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...avaNextVideoConfig     base_model_prefix = ""     input_modalities = ["image", "video", "text"]     supports_gradien...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ...elf,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,         image_features: Optio...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `inputs_image`

Occurrences: 2

Context: ...n(requests.get(url, stream=True).raw)         >>> inputs_image = processor(text=prompt, images=image, return_ten...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `inputs_video`

Occurrences: 2

Context: ...= read_video_pyav(container, indices)         >>> inputs_video = processor(text=prompt, videos=clip, return_tens...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...= "average":             self.pool = nn.AvgPool2d(kernel_size=stride, stride=stride)         elif mode == "max"...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `language_model`

Occurrences: 14

Context: ...    _checkpoint_conversion_mapping = {         r"^language_model.model": "language_model",     }     base_model_pr...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...rn LlavaNextVideoModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...          hs_pool = [image_features.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `list`

Occurrences: 29

Context: ...).         grid_pinpoints (`List`):             A list containing possible resolutions. Each item in the...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `llava_next_video`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/llava_next_video/modular_llava_next_video.py. #               Do N...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ... "model.image_newline",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          if p...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...>>> generate_ids = model.generate(**inputs_video, max_length=50)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `min_dtype`

Occurrences: 3

Context: ...l_mask = attention_mask         else:             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...# Overwritten -- extra custom processing          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ssing_utils import select_best_resolution from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `modular_llava_next_video`

Occurrences: 2

Context: ...ted from src/transformers/models/llava_next_video/modular_llava_next_video.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `multi_modal_projector`

Occurrences: 7

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = LlavaNextVideoMultiModalProjector(config)      ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 2

Context: ....text_config.hidden_size,             bias=config.multimodal_projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...e_factor = current_width / original_width         new_height = int(round(original_height * scale_factor, 7))  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `new_image_features`

Occurrences: 3

Context: ... each image in image_features         """         new_image_features = []         feature_lens = []         for image_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...factor = current_height / original_height         new_width = int(round(original_width * scale_factor, 7))   ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...        The image tensor, assumed to be of shape (num_channels, height, width).         original_size (`tuple`):...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ize * the number of vision feature layers         num_feature_layers = 1 if isinstance(config.vision_feature_layer, in...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...    A `torch.FloatTensor`  of size `(batch_size * num_frames, num_videos, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_images`

Occurrences: 5

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_patch`

Occurrences: 2

Context: ...width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_values, imag...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_patch_height`

Occurrences: 3

Context: ....config.vision_config.patch_size                  num_patch_height, num_patch_width = get_anyres_image_grid_shape(  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_patch_width`

Occurrences: 3

Context: ...fig.patch_size                  num_patch_height, num_patch_width = get_anyres_image_grid_shape(                   ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_patches`

Occurrences: 10

Context: ...      A `torch.FloatTensor` of size (batch_size * num_patches, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `num_videos`

Occurrences: 3

Context: ....FloatTensor`  of size `(batch_size * num_frames, num_videos, sequence_length, hidden_size)`.         video_hi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_llava_next_video.py_docs.md)

### `ori_height`

Occurrences: 3

Context: ...1] * self.image_size // self.image_size))         ori_height = int(ori_width * self.image_size // self.image_s...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `ori_width`

Occurrences: 2

Context: ...)      def forward(self, image_features):         ori_width = int(math.sqrt(image_features.shape[1] * self.im...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `original_aspect_ratio`

Occurrences: 2

Context: ...ent_height, current_width = tensor.shape[1:]      original_aspect_ratio = original_width / original_height     current_as...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `original_height`

Occurrences: 4

Context: ...       original_size = original_size.tolist()     original_height, original_width = original_size     current_heigh...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `original_size`

Occurrences: 8

Context: ...     return num_patches   def unpad_image(tensor, original_size):     """     Unpads a PyTorch tensor of a padded...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `original_width`

Occurrences: 4

Context: ...ize = original_size.tolist()     original_height, original_width = original_size     current_height, current_width...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ...      stride = config.spatial_pool_stride         out_channels = getattr(config, "spatial_pool_out_channels", co...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ... image_features = self.vision_tower(pixel_values, output_hidden_states=True)         # If we have one vision feature lay...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `pack_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def pack_image_features(self, image_features, image_sizes, vision_feature...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...odel.from_config(config.text_config)         self.pad_token_id = self.config.pad_token_id if self.config.pad_tok...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ....vision_config.image_size // config.vision_config.patch_size) ** 2          if mode == "average":             ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `pix_val`

Occurrences: 2

Context: ... height, width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_v...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `pixel_values`

Occurrences: 31

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         image_sizes: torch.Te...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `pixel_values_videos`

Occurrences: 10

Context: ...lues: Optional[torch.FloatTensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         imag...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...mpler = LlavaNextVideoPooler(config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ...extVideoForConditionalGeneration          >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/videos-test", filename="sampl...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ng-hf/videos-test", filename="sample_demo_1.mp4", repo_type="dataset")         >>> container = av.open(video_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> import av         >>> from transforme...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nputs_video = processor(text=prompt, videos=clip, return_tensors="pt").to(model.device)          >>> # load an ima...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...inal_aspect_ratio > current_aspect_ratio:         scale_factor = current_width / original_width         new_heig...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `select_best_resolution`

Occurrences: 3

Context: ...rationMixin from ...image_processing_utils import select_best_resolution from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_features.hidden_states[vision_feature_lay...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `selected_video_features`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_video_features = video_features.hidden_states[vision_feature_lay...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `spatial_pool_mode`

Occurrences: 1

Context: ...        super().__init__()          mode = config.spatial_pool_mode         stride = config.spatial_pool_stride      ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `spatial_pool_out_channels`

Occurrences: 1

Context: ...ol_stride         out_channels = getattr(config, "spatial_pool_out_channels", config.vision_config.hidden_size)         self....

[View in documentation](modeling_llava_next_video.py_docs.md)

### `spatial_pool_stride`

Occurrences: 1

Context: ... config.spatial_pool_mode         stride = config.spatial_pool_stride         out_channels = getattr(config, "spatial_p...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `special_video_mask`

Occurrences: 11

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...input_modalities = ["image", "video", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["LlamaDecoderLaye...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...rch.Tensor,         sequence_length: int,         target_length: int,         dtype: torch.dtype,         cache_p...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...den_size * num_feature_layers,             config.text_config.hidden_size,             bias=config.multimodal_p...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])          >>> mo...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `torch`

Occurrences: 95

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `total_frames`

Occurrences: 3

Context: ...s per video, but this video is short)         >>> total_frames = container.streams.video[0].frames         >>> i...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/llava_next_video/modular_llava_next_video....

[View in documentation](modeling_llava_next_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `unpad_image`

Occurrences: 2

Context: ...    num_patches += 1     return num_patches   def unpad_image(tensor, original_size):     """     Unpads a PyTo...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `unpadded_tensor`

Occurrences: 3

Context: ...ding = (current_height - new_height) // 2         unpadded_tensor = tensor[:, padding : current_height - padding, :...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         self.vision_feature_layer = (            ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video`

Occurrences: 16

Context: ...del_prefix = ""     input_modalities = ["image", "video", "text"]     supports_gradient_checkpointing = T...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video_feature_lens`

Occurrences: 3

Context: ...(0, 1) for feature in video_features]             video_feature_lens = [feature.size(0) for feature in video_features]...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video_features`

Occurrences: 27

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video_hidden_states`

Occurrences: 9

Context: ...r and after projecting the last hidden state.     video_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video_length`

Occurrences: 1

Context: ...atches             and are of shape `(num_videos, video_length, embed_dim)`).         """         vision_feature...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video_path`

Occurrences: 2

Context: ...nWhy is this video funny? ASSISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/vid...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.video_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...tattr(config, "spatial_pool_out_channels", config.vision_config.hidden_size)         self.image_size = (config.vi...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `vision_feature_layer`

Occurrences: 42

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layer, int) else len(config.vision_feature_layer)      ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 45

Context: ...image_features(self, image_features, image_sizes, vision_feature_select_strategy, image_newline=None):         """         Reshape...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `vision_resampler`

Occurrences: 2

Context: ...fig.pad_token_id is not None else -1         self.vision_resampler = LlavaNextVideoPooler(config)         self.post_...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `vision_tower`

Occurrences: 7

Context: ... ):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_llava_next_video.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...lt"                 ):                     logger.warning_once(                         "Image feature shape doe...

[View in documentation](modeling_llava_next_video.py_docs.md)

