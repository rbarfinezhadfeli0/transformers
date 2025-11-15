# Keywords: processing_llava_next_video.py

**File**: `src/transformers/models/llava_next_video/processing_llava_next_video.py`
**Keywords extracted**: 113

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_utils import select_best...

[View in documentation](processing_llava_next_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_llava_next_video.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...select_best_resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processin...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LLaVA`

Occurrences: 2

Context: ... of features for a given image with height/width. LLaVA-NeXT is different from LLaVA         because it d...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...sor`], [`LlavaNextVideoVideoProcessor`] and     [`LlamaTokenizerFast`]. See the [`~LlavaNextVideoProcessor.__call__`] ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 4

Context: ...eoProcessor`] offers all the functionalities of [`LlavaNextImageProcessor`], [`LlavaNextVideoVideoProcessor`] and     [`Lla...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LlavaNextProcessor`

Occurrences: 2

Context: ...nsformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_number_of_features     def _get_number_of_fe...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LlavaNextVideoProcessor`

Occurrences: 5

Context: ... "return_tensors": "pt",         },     }   class LlavaNextVideoProcessor(ProcessorMixin):     r"""     Constructs a LLaVa-...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LlavaNextVideoProcessorKwargs`

Occurrences: 4

Context: ...t   logger = logging.get_logger(__name__)   class LlavaNextVideoProcessorKwargs(ProcessingKwargs, total=False):     # see process...

[View in documentation](processing_llava_next_video.py_docs.md)

### `LlavaNextVideoVideoProcessor`

Occurrences: 4

Context: ...functionalities of [`LlavaNextImageProcessor`], [`LlavaNextVideoVideoProcessor`] and     [`LlamaTokenizerFast`]. See the [`~Llav...

[View in documentation](processing_llava_next_video.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...e, to_numpy_array from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_llava_next_video.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_llava_next_video.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ass for LLaVa-NeXT-Video. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_llava_next_video.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...v...

[View in documentation](processing_llava_next_video.py_docs.md)

### `ProcessingKwargs`

Occurrences: 3

Context: ...y from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_llava_next_video.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_llava_next_video.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_llava_next_video.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_llava_next_video.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...video_utils ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: .....utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(__name__)   class L...

[View in documentation](processing_llava_next_video.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...kenizerFast`]. See the [`~LlavaNextVideoProcessor.__call__`] and [`~LlavaNextVideoProcessor.decode`] for mor...

[View in documentation](processing_llava_next_video.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mage processor config is saved in the hub     def __init__(         self,         video_processor=None,     ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...rn (unpadded_features, newline_features)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `_get_number_of_features`

Occurrences: 4

Context: ..._size                     num_image_tokens = self._get_number_of_features(orig_height, orig_width, height, width)          ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `_get_unpadded_features`

Occurrences: 3

Context: ...       unpadded_features, newline_features = self._get_unpadded_features(             orig_height, orig_width, patches_hei...

[View in documentation](processing_llava_next_video.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...a chat template that will be used in tokenizer's `apply_chat_template`         patch_size (`int`, *optional*):         ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_llava_next_video.py_docs.md)

### `base_features`

Occurrences: 2

Context: ... covers the entire image (+1 for the CLS)         base_features = patches_height * patches_width + self.num_addit...

[View in documentation](processing_llava_next_video.py_docs.md)

### `batch_num_image_tokens`

Occurrences: 3

Context: ...essed_height, processed_width = size              batch_num_image_tokens = []             num_image_patches = [1] * len(im...

[View in documentation](processing_llava_next_video.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*):             Jinja chat templ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...            "padding": False,         },         "common_kwargs": {             "return_tensors": "pt",         }...

[View in documentation](processing_llava_next_video.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...image_token_id", None)             else tokenizer.convert_tokens_to_ids(self.image_token)         )         self.video_to...

[View in documentation](processing_llava_next_video.py_docs.md)

### `current_aspect_ratio`

Occurrences: 2

Context: ...   original_aspect_ratio = width / height         current_aspect_ratio = current_width / current_height         if origi...

[View in documentation](processing_llava_next_video.py_docs.md)

### `current_height`

Occurrences: 7

Context: ...number of features from that.         """         current_height = patches_height * scale_height         current_w...

[View in documentation](processing_llava_next_video.py_docs.md)

### `current_width`

Occurrences: 6

Context: ...nt_height = patches_height * scale_height         current_width = patches_width * scale_width          original_a...

[View in documentation](processing_llava_next_video.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_util...

[View in documentation](processing_llava_next_video.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import M...

[View in documentation](processing_llava_next_video.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....video_utils import VideoInput   logger = logging.get_logger(__name__)   class LlavaNextVideoProcessorKwargs(P...

[View in documentation](processing_llava_next_video.py_docs.md)

### `height_best_resolution`

Occurrences: 2

Context: ...elf.image_processor.image_grid_pinpoints          height_best_resolution, width_best_resolution = select_best_resolution( ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 3

Context: ...th: int, height: int, width: int) -> int:         image_grid_pinpoints = self.image_processor.image_grid_pinpoints      ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_inputs`

Occurrences: 6

Context: ...     )         if images is not None:             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_processing_utils import select_best_resolution from ...image_utils...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ... The video processor is a required input.         image_processor ([`LlavaNextImageProcessor`], *optional*):       ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...e self.image_token in sample:                     image_size = next(image_sizes)                     if not is...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_sizes`

Occurrences: 8

Context: ...f strings")          if image_inputs:             image_sizes = iter(image_inputs["image_sizes"])             h...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_token`

Occurrences: 10

Context: ...cial token used to denote video location.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...zer, "video_token") else video_token         self.image_token_id = (             tokenizer.image_token_id         ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssing_utils import select_best_resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array...

[View in documentation](processing_llava_next_video.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])         else:             image_inputs = {}   ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if image...

[View in documentation](processing_llava_next_video.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_llava_next_video.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `llava_next`

Occurrences: 2

Context: ...n_tensors)      # Copied from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_num...

[View in documentation](processing_llava_next_video.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `new_height`

Occurrences: 2

Context: ..._aspect_ratio > current_aspect_ratio:             new_height = int(round(height * (current_width / width), 7))...

[View in documentation](processing_llava_next_video.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...t_height -= padding * 2         else:             new_width = int(round(width * (current_height / height), 7)...

[View in documentation](processing_llava_next_video.py_docs.md)

### `newline_features`

Occurrences: 4

Context: ...dth // self.patch_size         unpadded_features, newline_features = self._get_unpadded_features(             orig_h...

[View in documentation](processing_llava_next_video.py_docs.md)

### `num_additional_image_tokens`

Occurrences: 6

Context: ...cial token used to denote image location.         num_additional_image_tokens (`int`, *optional*, defaults to 0):             N...

[View in documentation](processing_llava_next_video.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ... width = get_image_size(one_video[0])             num_frames = one_video.shape[0]  # frame dim is always after...

[View in documentation](processing_llava_next_video.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...          batch_num_image_tokens = []             num_image_patches = [1] * len(image_sizes)  # llava-next doesn't ba...

[View in documentation](processing_llava_next_video.py_docs.md)

### `num_image_tokens`

Occurrences: 11

Context: ...ight, orig_width = image_size                     num_image_tokens = self._get_number_of_features(orig_height, orig_...

[View in documentation](processing_llava_next_video.py_docs.md)

### `num_video_tokens`

Occurrences: 2

Context: ...ch_size) * (width // self.patch_size)             num_video_tokens = num_image_tokens // 4 * num_frames  # divide by...

[View in documentation](processing_llava_next_video.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_llava_next_video.py_docs.md)

### `one_video`

Occurrences: 8

Context: ...nd multiply         if videos_inputs:             one_video = videos_inputs.get("pixel_values_videos")[0]    ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `orig_height`

Occurrences: 7

Context: ...ge_size = image_size.tolist()                     orig_height, orig_width = image_size                     num_...

[View in documentation](processing_llava_next_video.py_docs.md)

### `orig_width`

Occurrences: 7

Context: ...ge_size.tolist()                     orig_height, orig_width = image_size                     num_image_tokens...

[View in documentation](processing_llava_next_video.py_docs.md)

### `original_aspect_ratio`

Occurrences: 2

Context: ...rent_width = patches_width * scale_width          original_aspect_ratio = width / height         current_aspect_ratio = c...

[View in documentation](processing_llava_next_video.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...when `images` is not `None`.         """          output_kwargs = self._merge_kwargs(             LlavaNextVideoP...

[View in documentation](processing_llava_next_video.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...used in tokenizer's `apply_chat_template`         patch_size (`int`, *optional*):             Patch size from ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `patches_height`

Occurrences: 5

Context: .../ height, width_best_resolution // width          patches_height = height // self.patch_size         patches_width...

[View in documentation](processing_llava_next_video.py_docs.md)

### `patches_width`

Occurrences: 5

Context: ...atches_height = height // self.patch_size         patches_width = width // self.patch_size         unpadded_featu...

[View in documentation](processing_llava_next_video.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...nputs:             one_video = videos_inputs.get("pixel_values_videos")[0]             if isinstance(one_video, (list, ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `processed_height`

Occurrences: 2

Context: ...ight"], size["width"]))             )             processed_height, processed_width = size              batch_num_im...

[View in documentation](processing_llava_next_video.py_docs.md)

### `processed_width`

Occurrences: 2

Context: ...h"]))             )             processed_height, processed_width = size              batch_num_image_tokens = []  ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `processing_llava_next`

Occurrences: 2

Context: ...     # Copied from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_number_of_features     de...

[View in documentation](processing_llava_next_video.py_docs.md)

### `processing_utils`

Occurrences: 2

Context: ...mageInput, get_image_size, to_numpy_array from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_llava_next_video.py_docs.md)

### `prompt_strings`

Occurrences: 6

Context: ...(image_inputs["pixel_values"][0][0]))             prompt_strings = []             for sample in text:             ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_llava_next_video.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...       },         "common_kwargs": {             "return_tensors": "pt",         },     }   class LlavaNextVideoPr...

[View in documentation](processing_llava_next_video.py_docs.md)

### `scale_height`

Occurrences: 4

Context: ...ig_width], image_grid_pinpoints         )         scale_height, scale_width = height_best_resolution // height, ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `scale_width`

Occurrences: 4

Context: ...ge_grid_pinpoints         )         scale_height, scale_width = height_best_resolution // height, width_best_re...

[View in documentation](processing_llava_next_video.py_docs.md)

### `select_best_resolution`

Occurrences: 2

Context: ...atchFeature from ...image_processing_utils import select_best_resolution from ...image_utils import ImageInput, get_image_...

[View in documentation](processing_llava_next_video.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ....size             size = (                 (size["shortest_edge"], size["shortest_edge"])                 if "sho...

[View in documentation](processing_llava_next_video.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](processing_llava_next_video.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ...text_kwargs"].pop("return_tensors", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_llava_next_video.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...cumentation for usage.     _defaults = {         "text_kwargs": {             "padding": False,         },     ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ......image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import MultiModalData, P...

[View in documentation](processing_llava_next_video.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_llava_next_video.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...       LlavaNextVideoProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_llava_next_video.py_docs.md)

### `transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_number_of_features`

Occurrences: 1

Context: ...}, tensor_type=return_tensors)      # Copied from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_number_of_features     def _get_number_of_features(self, orig_height...

[View in documentation](processing_llava_next_video.py_docs.md)

### `transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_unpadded_features`

Occurrences: 1

Context: ...       return num_image_tokens      # Copied from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_unpadded_features     def _get_unpadded_features(self, height, widt...

[View in documentation](processing_llava_next_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ..." Processor class for LLaVa-NeXT-Video. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `unpadded_features`

Occurrences: 4

Context: ... patches_width = width // self.patch_size         unpadded_features, newline_features = self._get_unpadded_features( ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         video_processor ([`LlavaNextVideoVideoProcessor`], *optional*):  ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `video_token`

Occurrences: 9

Context: ...      Should be same as in model's config         video_token (`str`, *optional*, defaults to `"<video>"`):    ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `video_token_id`

Occurrences: 3

Context: ...s_to_ids(self.image_token)         )         self.video_token_id = (             tokenizer.video_token_id         ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...t, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(_...

[View in documentation](processing_llava_next_video.py_docs.md)

### `videos_inputs`

Occurrences: 5

Context: ... = {}          if videos is not None:             videos_inputs = self.video_processor(videos, **output_kwargs["v...

[View in documentation](processing_llava_next_video.py_docs.md)

### `videos_kwargs`

Occurrences: 1

Context: ...s = self.video_processor(videos, **output_kwargs["videos_kwargs"])         else:             videos_inputs = {}  ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...along with other useful data.         """         vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_llava_next_video.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 6

Context: ...        Patch size from the vision tower.         vision_feature_select_strategy (`str`, *optional*):             The feature sele...

[View in documentation](processing_llava_next_video.py_docs.md)

### `width_best_resolution`

Occurrences: 2

Context: ...e_grid_pinpoints          height_best_resolution, width_best_resolution = select_best_resolution(             [orig_heigh...

[View in documentation](processing_llava_next_video.py_docs.md)

