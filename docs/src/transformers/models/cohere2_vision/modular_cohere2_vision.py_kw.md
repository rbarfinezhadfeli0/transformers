# Keywords: modular_cohere2_vision.py

**File**: `src/transformers/models/cohere2_vision/modular_cohere2_vision.py`
**Keywords extracted**: 134

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, Cohere2VisionForConditionalGeneration         >>...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `AyaVision`

Occurrences: 1

Context: ...s and # limitations under the License. """PyTorch AyaVision model."""  from functools import lru_cache from t...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `AyaVisionForConditionalGeneration`

Occurrences: 2

Context: ...import (     AyaVisionCausalLMOutputWithPast,     AyaVisionForConditionalGeneration,     AyaVisionModel,     AyaVisionModelOutputWith...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `AyaVisionModel`

Occurrences: 2

Context: ...hPast,     AyaVisionForConditionalGeneration,     AyaVisionModel,     AyaVisionModelOutputWithPast,     AyaVisionP...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `AyaVisionModelOutputWithPast`

Occurrences: 2

Context: ...ForConditionalGeneration,     AyaVisionModel,     AyaVisionModelOutputWithPast,     AyaVisionPreTrainedModel, ) from transformer...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `AyaVisionPreTrainedModel`

Occurrences: 2

Context: ...isionModel,     AyaVisionModelOutputWithPast,     AyaVisionPreTrainedModel, ) from transformers.models.got_ocr2.image_proces...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...mport Cache from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...mod...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...cr2ImageProcessorFast  from ...cache_utils import Cache from ...image_processing_utils import BatchFeatur...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionCausalLMOutputWithPast`

Occurrences: 3

Context: ...t(AyaVisionModelOutputWithPast):     pass   class Cohere2VisionCausalLMOutputWithPast(AyaVisionCausalLMOutputWithPast):     pass   clas...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionConfig`

Occurrences: 2

Context: ..._inputs from .configuration_cohere2_vision import Cohere2VisionConfig   logger = logging.get_logger(__name__)   class C...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionFastImageProcessorKwargs`

Occurrences: 4

Context: ...min(required_scale)]     return best_grid   class Cohere2VisionFastImageProcessorKwargs(ImagesKwargs, total=False):     """     crop_to_p...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionForConditionalGeneration`

Occurrences: 4

Context: ...l_values is not None else None,         )   class Cohere2VisionForConditionalGeneration(AyaVisionForConditionalGeneration):     _checkpoi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionImageProcessorFast`

Occurrences: 2

Context: ... int     max_patches: int   @auto_docstring class Cohere2VisionImageProcessorFast(GotOcr2ImageProcessorFast):     size = {"height":...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionModel`

Occurrences: 2

Context: ...edModel):     base_model_prefix = "model"   class Cohere2VisionModel(AyaVisionModel):     _checkpoint_conversion_mappi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionModelOutputWithPast`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class Cohere2VisionModelOutputWithPast(AyaVisionModelOutputWithPast):     pass   class C...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionMultiModalProjector`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class Cohere2VisionMultiModalProjector(nn.Module):     def __init__(self, config: Cohere...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Cohere2VisionPreTrainedModel`

Occurrences: 2

Context: ...yaVisionCausalLMOutputWithPast):     pass   class Cohere2VisionPreTrainedModel(AyaVisionPreTrainedModel):     base_model_prefix ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `CohereLabs`

Occurrences: 2

Context: ...   >>> processor = AutoProcessor.from_pretrained("CohereLabs/command-a-vision-07-2025", use_fast=True)        ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...put from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_utils import ImagesKwargs, Unp...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ... def get_image_features(self, pixel_values: torch.FloatTensor):         """         Obtains image last hidden s...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `GotOcr2ImageProcessorFast`

Occurrences: 2

Context: ...ls.got_ocr2.image_processing_got_ocr2_fast import GotOcr2ImageProcessorFast  from ...cache_utils import Cache from ...image_p...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...shAttentionKwargs from ...processing_utils import ImagesKwargs, Unpack from ...utils import TransformersKwargs, ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch AyaVision model."""  from functools import lru_ca...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ... import ImagesKwargs, Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...ere2VisionMultiModalProjector(nn.Module):     def __init__(self, config: Cohere2VisionConfig):         super...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...template(         ...     messages, padding=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `alignment_intermediate_size`

Occurrences: 1

Context: ...le_factor         self.intermediate_size = config.alignment_intermediate_size         self.linear_1 = nn.Linear(             co...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages, padding=True, add_gene...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `aspect_ratios`

Occurrences: 3

Context: ... 4), (2, 1), (2, 2), (3, 1), (4, 1)]      """     aspect_ratios = []     for width in range(1, max_image_tiles + ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ..., Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import check_model...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `aya_vision`

Occurrences: 1

Context: ...ch from torch import nn  from transformers.models.aya_vision.modeling_aya_vision import (     AyaVisionCausalL...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ionPreTrainedModel(AyaVisionPreTrainedModel):     base_model_prefix = "model"   class Cohere2VisionModel(AyaVisionMod...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...shuffle(self, image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape  ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `best_grid`

Occurrences: 3

Context: ...try to minimize the amount of downscaling         best_grid = possible_resolutions[np.argmax(required_scale)]...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...r2_fast import GotOcr2ImageProcessorFast  from ...cache_utils import Cache from ...image_processing_utils impor...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `candidate_resolutions`

Occurrences: 2

Context: ...idth = target_tile_size  # (height == width)      candidate_resolutions = np.array(possible_resolutions) * patch_size_hei...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...o_docstring, logging from ...utils.generic import check_model_inputs from .configuration_cohere2_vision import Cohere2...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `crop_to_patches`

Occurrences: 6

Context: ...sorKwargs(ImagesKwargs, total=False):     """     crop_to_patches (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...pretrained("CohereLabs/command-a-vision-07-2025", device_map="auto")          >>> messages = [         ...    ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ns = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>> processor.toke...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `downsample_factor`

Occurrences: 7

Context: ...nit__()         self.config = config         self.downsample_factor = config.downsample_factor         self.intermedi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...    and are of shape `(num_patches, image_length, embed_dim)`).         """          image_features = self.vi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `feature_dim`

Occurrences: 1

Context: ...ures):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         height = width = i...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `forward`

Occurrences: 3

Context: ..., 2, 1, 3)         return image_features      def forward(self, image_features):         image_features = s...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> processor = AutoProcessor.from_pretrained("CohereLabs/command-a-vision-07-2025", use_fast=T...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `functools`

Occurrences: 1

Context: ...the License. """PyTorch AyaVision model."""  from functools import lru_cache from typing import Optional, Uni...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `gen_tokens`

Occurrences: 2

Context: ..."pt",         ... ).to(model.device)          >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `get_all_supported_aspect_ratios`

Occurrences: 3

Context: ...en_states,         )   @lru_cache(maxsize=10) def get_all_supported_aspect_ratios(max_image_tiles: int) -> list[tuple[int, int]]:  ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...     _checkpoint_conversion_mapping = {}      def get_image_features(self, pixel_values: torch.FloatTensor):         "...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion import Cohere2VisionConfig   logger = logging.get_logger(__name__)   class Cohere2VisionMultiModalProjecto...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `get_optimal_tiled_canvas`

Occurrences: 1

Context: ...d((width, height))     return aspect_ratios   def get_optimal_tiled_canvas(     original_image_size: tuple[int, int],     ta...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...r_1 = nn.Linear(             config.vision_config.hidden_size * (config.downsample_factor**2), self.intermediat...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `hidden_states`

Occurrences: 12

Context: ...ures = self.pixel_shuffle(image_features)         hidden_states = self.linear_1(image_features)          # Split ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_features`

Occurrences: 31

Context: ...den_size, bias=True)      def pixel_shuffle(self, image_features):  # B, S, D         batch_size, seq_length, feat...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...sible_resolutions, key=lambda x: x[0] * x[1])     image_height, image_width = original_image_size     patch_size...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...tches             and are of shape `(num_patches, image_length, embed_dim)`).         """          image_feature...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...sorFast  from ...cache_utils import Cache from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         image_sizes: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...modeling_flash_attentio...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...ons, key=lambda x: x[0] * x[1])     image_height, image_width = original_image_size     patch_size_height, patc...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...le_factor = config.downsample_factor         self.intermediate_size = config.alignment_intermediate_size         self...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...)         selected_image_feature = image_features.last_hidden_state         image_features = self.multi_modal_project...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...yTorch AyaVision model."""  from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `max_image_tiles`

Occurrences: 7

Context: ...e(maxsize=10) def get_all_supported_aspect_ratios(max_image_tiles: int) -> list[tuple[int, int]]:     """     Compu...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>>...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `max_patches`

Occurrences: 4

Context: ...atches` parameter in the `preprocess` method.     max_patches (`int`, *optional*, defaults to 12):         The ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `min_image_tiles`

Occurrences: 1

Context: ... int],     target_tile_size: tuple[int, int],     min_image_tiles: int,     max_image_tiles: int, ) -> tuple[int, i...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `min_patches`

Occurrences: 4

Context: ...parameter in the         `preprocess` method.     min_patches (`int`, *optional*, defaults to 1):         The m...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `modeling_aya_vision`

Occurrences: 1

Context: ...ch import nn  from transformers.models.aya_vision.modeling_aya_vision import (     AyaVisionCausalLMOutputWithPast,    ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_ut...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...s.last_hidden_state         image_features = self.multi_modal_projector(selected_image_feature)         return image_feat...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `n_resolutions`

Occurrences: 1

Context: ....min(required_scales, axis=-1, keepdims=True)  # [n_resolutions, 1]     if np.all(required_scale < 1):         # ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...lues (`torch.FloatTensor]` of shape `(batch_size, num_patches, channels, height, width)`)                The te...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `numpy`

Occurrences: 1

Context: ..._cache from typing import Optional, Union  import numpy as np import torch from torch import nn  from tra...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `original_image_size`

Occurrences: 2

Context: ...aspect_ratios   def get_optimal_tiled_canvas(     original_image_size: tuple[int, int],     target_tile_size: tuple[int...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `original_size`

Occurrences: 2

Context: ...ray(possible_resolutions) * patch_size_height     original_size = np.stack([image_height, image_width])     requi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ... image_features = self.vision_tower(pixel_values, output_hidden_states=True)         selected_image_feature = image_feat...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...  max_patches = 12     crop_to_patches = True     patch_size = 16     valid_kwargs = Cohere2VisionFastImagePro...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `patch_size_height`

Occurrences: 2

Context: ...age_height, image_width = original_image_size     patch_size_height, patch_size_width = target_tile_size  # (height =...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `patch_size_width`

Occurrences: 1

Context: ...idth = original_image_size     patch_size_height, patch_size_width = target_tile_size  # (height == width)      cand...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...nfig.text_config.hidden_size, bias=True)      def pixel_shuffle(self, image_features):  # B, S, D         batch_s...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...on_mapping = {}      def get_image_features(self, pixel_values: torch.FloatTensor):         """         Obtains ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `possible_resolutions`

Occurrences: 6

Context: ...  max_image_tiles: int, ) -> tuple[int, int]:     possible_resolutions = get_all_supported_aspect_ratios(max_image_tiles...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `preprocess`

Occurrences: 5

Context: ...y the `crop_to_patches` parameter in the         `preprocess` method.     min_patches (`int`, *optional*, defa...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `required_scale`

Occurrences: 7

Context: ...cales = candidate_resolutions / original_size     required_scale = np.min(required_scales, axis=-1, keepdims=True)...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `required_scales`

Occurrences: 2

Context: ..._size = np.stack([image_height, image_width])     required_scales = candidate_resolutions / original_size     requi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",         ... ).to(model...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",         ... ).to(model.device)          >>>...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `selected_image_feature`

Occurrences: 2

Context: ...(pixel_values, output_hidden_states=True)         selected_image_feature = image_features.last_hidden_state         image_...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ..., image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         heigh...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decode(gen_tokens[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)         ```"""         outputs = self.model...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `target_tile_size`

Occurrences: 2

Context: ...as(     original_image_size: tuple[int, int],     target_tile_size: tuple[int, int],     min_image_tiles: int,     m...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...2 = nn.Linear(self.intermediate_size // 2, config.text_config.hidden_size, bias=True)      def pixel_shuffle(se...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `torch`

Occurrences: 23

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from transformers.models.ay...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mpy as np import torch from torch import nn  from transformers.models.aya_vision.modeling_aya_vision import (   ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `transformers.models.aya_vision.modeling_aya_vision`

Occurrences: 1

Context: ...mpy as np import torch from torch import nn  from transformers.models.aya_vision.modeling_aya_vision import (     AyaVisionCausalLMOutputWithPast,    ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `transformers.models.got_ocr2.image_processing_got_ocr2_fast`

Occurrences: 1

Context: ...putWithPast,     AyaVisionPreTrainedModel, ) from transformers.models.got_ocr2.image_processing_got_ocr2_fast import GotOcr2ImageProcessorFast  from ...cache_u...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...n model."""  from functools import lru_cache from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...pretrained("CohereLabs/command-a-vision-07-2025", use_fast=True)         >>> model = Cohere2VisionForConditi...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...   crop_to_patches = True     patch_size = 16     valid_kwargs = Cohere2VisionFastImageProcessorKwargs      def ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...    self.linear_1 = nn.Linear(             config.vision_config.hidden_size * (config.downsample_factor**2), self...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...im)`).         """          image_features = self.vision_tower(pixel_values, output_hidden_states=True)         ...

[View in documentation](modular_cohere2_vision.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_cohere2_vision.py_docs.md)

