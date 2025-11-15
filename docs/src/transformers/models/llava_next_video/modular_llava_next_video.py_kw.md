# Keywords: modular_llava_next_video.py

**File**: `src/transformers/models/llava_next_video/modular_llava_next_video.py`
**Keywords extracted**: 178

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](modular_llava_next_video.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...>> import av         >>> from transformers import AutoProcessor, LlavaNextVideoForConditionalGeneration          ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...k from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ize_to_num_patches, )  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_llava_next_video.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...fig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_llava_next_video.py_docs.md)

### `FloatTensor`

Occurrences: 26

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modular_llava_next_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_llava_next_video.py_docs.md)

### `Image`

Occurrences: 3

Context: ...:             raise ValueError(                 f"Image features and image tokens do not match: tokens: {...

[View in documentation](modular_llava_next_video.py_docs.md)

### `InputContainer`

Occurrences: 1

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextForConditionalGeneration`

Occurrences: 2

Context: ...import (     LlavaNextCausalLMOutputWithPast,     LlavaNextForConditionalGeneration,     LlavaNextModel,     LlavaNextModelOutputWith...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextModel`

Occurrences: 2

Context: ...hPast,     LlavaNextForConditionalGeneration,     LlavaNextModel,     LlavaNextModelOutputWithPast,     LlavaNextM...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextModelOutputWithPast`

Occurrences: 2

Context: ...ForConditionalGeneration,     LlavaNextModel,     LlavaNextModelOutputWithPast,     LlavaNextMultiModalProjector,     LlavaNextP...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextMultiModalProjector`

Occurrences: 2

Context: ...aNextModel,     LlavaNextModelOutputWithPast,     LlavaNextMultiModalProjector,     LlavaNextPreTrainedModel,     TransformersKw...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextPreTrainedModel`

Occurrences: 2

Context: ...utWithPast,     LlavaNextMultiModalProjector,     LlavaNextPreTrainedModel,     TransformersKwargs,     image_size_to_num_pa...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoCausalLMOutputWithPast`

Occurrences: 3

Context: ...tates: Optional[torch.FloatTensor] = None   class LlavaNextVideoCausalLMOutputWithPast(LlavaNextCausalLMOutputWithPast):     r"""     lo...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class LlavaNextVideoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoForConditionalGeneration`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`LlavaNextVideoForConditionalGeneration`]. It is used to instantiate an     Llava-NeXT mo...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoModel`

Occurrences: 2

Context: ...t_modalities = ["image", "video", "text"]   class LlavaNextVideoModel(LlavaNextModel):     def __init__(self, config: L...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoModelOutputWithPast`

Occurrences: 3

Context: ...embeddings=tie_word_embeddings, **kwargs)   class LlavaNextVideoModelOutputWithPast(LlavaNextModelOutputWithPast):     r"""     past_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoMultiModalProjector`

Occurrences: 1

Context: ...l.flatten(2).transpose(1, 2).contiguous()   class LlavaNextVideoMultiModalProjector(LlavaNextMultiModalProjector):     pass   class L...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoPooler`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class LlavaNextVideoPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LlavaNextVideoPreTrainedModel`

Occurrences: 2

Context: ...r(LlavaNextMultiModalProjector):     pass   class LlavaNextVideoPreTrainedModel(LlavaNextPreTrainedModel):     input_modalities =...

[View in documentation](modular_llava_next_video.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...lder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,       ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...nder the License.  import math from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modular_llava_next_video.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_llava_next_video.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modular_llava_next_video.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ModalProjector,     LlavaNextPreTrainedModel,     TransformersKwargs,     image_size_to_num_patches, )  from ...cache_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...shAttentionKwargs from ...processing_utils import Unpack from ...utils import logging from ..auto import C...

[View in documentation](modular_llava_next_video.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...egy not in ["default", "full"]:             raise ValueError(                 "vision_feature_select_strategy ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...sizes: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...  ```"""      model_type = "llava_next_video"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](modular_llava_next_video.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...nputs_video, max_length=50)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_llava_next_video.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...Kwargs,     image_size_to_num_patches, )  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_llava_next_video.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "USER:\nWhy is this video funny...

[View in documentation](modular_llava_next_video.py_docs.md)

### `clip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "clip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](modular_llava_next_video.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ches, )  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...modeling_flash_at...

[View in documentation](modular_llava_next_video.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...rom_pretrained("llava-hf/LLaVA-NeXT-Video-7B-hf", device_map="auto")         >>> processor = AutoProcessor.fro...

[View in documentation](modular_llava_next_video.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...    and are of shape `(num_patches, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `end_index`

Occurrences: 2

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modular_llava_next_video.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modular_llava_next_video.py_docs.md)

### `feature_lens`

Occurrences: 1

Context: ...mage_num_patches, dim=0)          image_features, feature_lens = self.pack_image_features(             image_fea...

[View in documentation](modular_llava_next_video.py_docs.md)

### `forward`

Occurrences: 3

Context: ...o be one of [`average`, `max`, `conv`]")      def forward(self, image_features):         ori_width = int(ma...

[View in documentation](modular_llava_next_video.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...>> model = LlavaNextVideoForConditionalGeneration.from_pretrained("llava-hf/LLaVA-NeXT-Video-7B-hf", device_map="au...

[View in documentation](modular_llava_next_video.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...e)          >>> # Generate from video         >>> generate_ids = model.generate(**inputs_video, max_length=50)  ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...oPooler(config)         self.post_init()      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_llava_next_video.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...       special_image_mask = inputs_embeds == self.get_input_embeddings()(                 torch.tensor(self.config.image...

[View in documentation](modular_llava_next_video.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class LlavaNextVideoConfig(PreTrained...

[View in documentation](modular_llava_next_video.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...es, dim=0)         return video_features      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modular_llava_next_video.py_docs.md)

### `get_video_features`

Occurrences: 4

Context: ...         )         return image_features      def get_video_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_llava_next_video.py_docs.md)

### `grid_pinpoints`

Occurrences: 1

Context: ...               image_size=imsize,                 grid_pinpoints=self.config.image_grid_pinpoints,                ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `hf_hub_download`

Occurrences: 1

Context: ...video funny? ASSISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/videos-test", filenam...

[View in documentation](modular_llava_next_video.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...          intermediate_size=4096,                 hidden_size=1024,                 patch_size=14,             ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...          selected_image_feature = image_features.hidden_states[vision_feature_layer]         else:             h...

[View in documentation](modular_llava_next_video.py_docs.md)

### `hs_pool`

Occurrences: 4

Context: ...s[vision_feature_layer]         else:             hs_pool = [image_features.hidden_states[layer_idx] for la...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image`

Occurrences: 21

Context: ..., *optional*, defaults to 32001):             The image token index to encode the image prompt.         p...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_features`

Occurrences: 25

Context: ...average`, `max`, `conv`]")      def forward(self, image_features):         ori_width = int(math.sqrt(image_feature...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_features_spatial`

Occurrences: 2

Context: ...batch_size, _, dim = image_features.shape         image_features_spatial = image_features.view(batch_size, ori_height, ori...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_features_spatial_pool`

Occurrences: 2

Context: ...ght, ori_height, dim).permute(0, 3, 1, 2)         image_features_spatial_pool = self.pool(image_features_spatial)          retu...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 8

Context: ... to form the             vision features.         image_grid_pinpoints (`List`, *optional*, defaults to `[[336, 672], [6...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_hidden_states`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...tches             and are of shape `(num_patches, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_newline`

Occurrences: 2

Context: ...      vision_feature_select_strategy,             image_newline=self.image_newline,         )         return imag...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_num_patches`

Occurrences: 4

Context: ...ture_select_strategy         )          # ! infer image_num_patches from image_sizes         image_num_patches = [   ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...ide used in the pooling layer for videos.         image_seq_length (`int`, *optional*, defaults to 576):            ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...4,                 patch_size=14,                 image_size=336,                 num_hidden_layers=24,       ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_size_to_num_patches`

Occurrences: 2

Context: ...aNextPreTrainedModel,     TransformersKwargs,     image_size_to_num_patches, )  from ...cache_utils import Cache from ...conf...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_sizes`

Occurrences: 13

Context: ...         pixel_values: torch.FloatTensor,         image_sizes: torch.Tensor,         vision_feature_layer: Opti...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ..."llava_next_video"     attribute_map = {         "image_token_id": "image_token_index",         "video_token_id": ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 32001):          ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...           self.pool = nn.Conv2d(                 in_channels=config.vision_config.hidden_size,                ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...  def get_placeholder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.F...

[View in documentation](modular_llava_next_video.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...deoPreTrainedModel(LlavaNextPreTrainedModel):     input_modalities = ["image", "video", "text"]   class LlavaNextVid...

[View in documentation](modular_llava_next_video.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ...elf,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,         image_features: Optio...

[View in documentation](modular_llava_next_video.py_docs.md)

### `inputs_image`

Occurrences: 2

Context: ...n(requests.get(url, stream=True).raw)         >>> inputs_image = processor(text=prompt, images=image, return_ten...

[View in documentation](modular_llava_next_video.py_docs.md)

### `inputs_video`

Occurrences: 2

Context: ...= read_video_pyav(container, indices)         >>> inputs_video = processor(text=prompt, videos=clip, return_tens...

[View in documentation](modular_llava_next_video.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...FIG_MAPPING["clip_vision_model"](                 intermediate_size=4096,                 hidden_size=1024,          ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...= "average":             self.pool = nn.AvgPool2d(kernel_size=stride, stride=stride)         elif mode == "max"...

[View in documentation](modular_llava_next_video.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modular_llava_next_video.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...deo_mask, video_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...rn LlavaNextVideoModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_llava_next_video.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...          hs_pool = [image_features.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `list`

Occurrences: 15

Context: ...e used.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to -2):             ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...ch from torch import nn  from transformers.models.llava_next.modeling_llava_next import (     LlavaNextCausalL...

[View in documentation](modular_llava_next_video.py_docs.md)

### `llava_next_video`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "llava_next_video"     attribute_map = {         "image_token_id": ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_llava_next_video.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](modular_llava_next_video.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_llava_next_video.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          if p...

[View in documentation](modular_llava_next_video.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from typing import Optional, Union  import torch ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...>>> generate_ids = model.generate(**inputs_video, max_length=50)         >>> processor.batch_decode(generate_i...

[View in documentation](modular_llava_next_video.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...# Overwritten -- extra custom processing          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "llava_next_video"     attribute_map = {       ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_ut...

[View in documentation](modular_llava_next_video.py_docs.md)

### `modeling_llava_next`

Occurrences: 1

Context: ...ch import nn  from transformers.models.llava_next.modeling_llava_next import (     LlavaNextCausalLMOutputWithPast,    ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...mage_feature[:, 1:]         image_features = self.multi_modal_projector(selected_image_feature)         image_features = ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 4

Context: ...unction used by the multimodal projector.         multimodal_projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=24,                 num_attention_heads=16,                 vocab_size=32000,            ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...  # stacked if input is (batch_size, num_patches, num_channels, height, width)             _pixel_values_list = ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...    A `torch.FloatTensor`  of size `(batch_size * num_frames, num_videos, sequence_length, hidden_size)`.     ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=336,                 num_hidden_layers=24,                 num_attention_heads=16,      ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_patch`

Occurrences: 2

Context: ...width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_values, imag...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...      A `torch.FloatTensor` of size (batch_size * num_patches, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `num_videos`

Occurrences: 3

Context: ....FloatTensor`  of size `(batch_size * num_frames, num_videos, sequence_length, hidden_size)`.         video_hi...

[View in documentation](modular_llava_next_video.py_docs.md)

### `ori_height`

Occurrences: 3

Context: ...1] * self.image_size // self.image_size))         ori_height = int(ori_width * self.image_size // self.image_s...

[View in documentation](modular_llava_next_video.py_docs.md)

### `ori_width`

Occurrences: 2

Context: ...)      def forward(self, image_features):         ori_width = int(math.sqrt(image_features.shape[1] * self.im...

[View in documentation](modular_llava_next_video.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ...      stride = config.spatial_pool_stride         out_channels = getattr(config, "spatial_pool_out_channels", co...

[View in documentation](modular_llava_next_video.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_llava_next_video.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ... image_features = self.vision_tower(pixel_values, output_hidden_states=True)         # If we have one vision feature lay...

[View in documentation](modular_llava_next_video.py_docs.md)

### `pack_image_features`

Occurrences: 1

Context: ...m=0)          image_features, feature_lens = self.pack_image_features(             image_features,             image_si...

[View in documentation](modular_llava_next_video.py_docs.md)

### `past_key_values`

Occurrences: 17

Context: ...hPast(LlavaNextModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modular_llava_next_video.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...                hidden_size=1024,                 patch_size=14,                 image_size=336,              ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `pix_val`

Occurrences: 2

Context: ... height, width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_v...

[View in documentation](modular_llava_next_video.py_docs.md)

### `pixel_values`

Occurrences: 28

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         image_sizes: torch.Te...

[View in documentation](modular_llava_next_video.py_docs.md)

### `pixel_values_videos`

Occurrences: 10

Context: ...lues: Optional[torch.FloatTensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         imag...

[View in documentation](modular_llava_next_video.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...mpler = LlavaNextVideoPooler(config)         self.post_init()      def get_image_features(         self,     ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_llava_next_video.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_llava_next_video.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...                vocab_size=32000,                 projection_dim=768,             )          self.vision_config = ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ...extVideoForConditionalGeneration          >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/videos-test", filename="sampl...

[View in documentation](modular_llava_next_video.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ng-hf/videos-test", filename="sample_demo_1.mp4", repo_type="dataset")         >>> container = av.open(video_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> import av         >>> from transforme...

[View in documentation](modular_llava_next_video.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_llava_next_video.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nputs_video = processor(text=prompt, videos=clip, return_tensors="pt").to(model.device)          >>> # load an ima...

[View in documentation](modular_llava_next_video.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_features.hidden_states[vision_feature_lay...

[View in documentation](modular_llava_next_video.py_docs.md)

### `selected_video_features`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_video_features = video_features.hidden_states[vision_feature_lay...

[View in documentation](modular_llava_next_video.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modular_llava_next_video.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_llava_next_video.py_docs.md)

### `spatial_pool_mode`

Occurrences: 5

Context: ...o token index to encode the image prompt.         spatial_pool_mode (`str`, *optional*, defaults to `"average"`):    ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `spatial_pool_out_channels`

Occurrences: 1

Context: ...ol_stride         out_channels = getattr(config, "spatial_pool_out_channels", config.vision_config.hidden_size)         self....

[View in documentation](modular_llava_next_video.py_docs.md)

### `spatial_pool_stride`

Occurrences: 5

Context: ...ideos. Can be "average", "max" or "conv".         spatial_pool_stride (`int`, *optional*, defaults to 2):             S...

[View in documentation](modular_llava_next_video.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `special_video_mask`

Occurrences: 11

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modular_llava_next_video.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "video_token_id": "video_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](modular_llava_next_video.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...ef __init__(self, config: LlavaNextVideoConfig, **super_kwargs):         super().__init__(config, **super_kwargs...

[View in documentation](modular_llava_next_video.py_docs.md)

### `text_config`

Occurrences: 16

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...           of the form `(height, width)`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])          >>> mo...

[View in documentation](modular_llava_next_video.py_docs.md)

### `torch`

Occurrences: 59

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from transformers.models.ll...

[View in documentation](modular_llava_next_video.py_docs.md)

### `total_frames`

Occurrences: 3

Context: ...s per video, but this video is short)         >>> total_frames = container.streams.video[0].frames         >>> i...

[View in documentation](modular_llava_next_video.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...l, Union  import torch from torch import nn  from transformers.models.llava_next.modeling_llava_next import (   ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `transformers.models.llava_next.modeling_llava_next`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.models.llava_next.modeling_llava_next import (     LlavaNextCausalLMOutputWithPast,    ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ... limitations under the License.  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_llava_next_video.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modular_llava_next_video.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         self.vision_feature_layer = (            ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video`

Occurrences: 18

Context: ..., *optional*, defaults to 32000):             The video token index to encode the image prompt.         s...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_feature_lens`

Occurrences: 3

Context: ...(0, 1) for feature in video_features]             video_feature_lens = [feature.size(0) for feature in video_features]...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_features`

Occurrences: 27

Context: ...efault"` or `"full"`         Returns:             video_features (list[`torch.Tensor`]): List of video feature ten...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_hidden_states`

Occurrences: 9

Context: ...r and after projecting the last hidden state.     video_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_length`

Occurrences: 1

Context: ...atches             and are of shape `(num_videos, video_length, embed_dim)`).         """         vision_feature...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_path`

Occurrences: 2

Context: ...nWhy is this video funny? ASSISTANT:"         >>> video_path = hf_hub_download(repo_id="raushan-testing-hf/vid...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_seq_length`

Occurrences: 4

Context: ...  Sequence length of one image embedding.         video_seq_length (`int`, *optional*, defaults to 288):            ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_token_id`

Occurrences: 3

Context: ...  "image_token_id": "image_token_index",         "video_token_id": "video_token_index",     }     sub_configs = {"...

[View in documentation](modular_llava_next_video.py_docs.md)

### `video_token_index`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         video_token_index (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `vision_config`

Occurrences: 20

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](modular_llava_next_video.py_docs.md)

### `vision_feature_layer`

Occurrences: 41

Context: ...ull"`, the full vision features are used.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](modular_llava_next_video.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 41

Context: ... to use bias in the multimodal projector.         vision_feature_select_strategy (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `vision_resampler`

Occurrences: 2

Context: ...r().__init__(config, **super_kwargs)         self.vision_resampler = LlavaNextVideoPooler(config)         self.post_...

[View in documentation](modular_llava_next_video.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ... or 5 dimensions")          image_features = self.vision_tower(pixel_values, output_hidden_states=True)         ...

[View in documentation](modular_llava_next_video.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...          num_attention_heads=16,                 vocab_size=32000,                 projection_dim=768,       ...

[View in documentation](modular_llava_next_video.py_docs.md)

