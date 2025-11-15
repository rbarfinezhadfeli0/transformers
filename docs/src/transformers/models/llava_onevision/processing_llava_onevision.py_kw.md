# Keywords: processing_llava_onevision.py

**File**: `src/transformers/models/llava_onevision/processing_llava_onevision.py`
**Keywords extracted**: 133

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_utils import select_best...

[View in documentation](processing_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_llava_onevision.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...select_best_resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processin...

[View in documentation](processing_llava_onevision.py_docs.md)

### `Iterable`

Occurrences: 3

Context: ...ion. """  import math from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LLaVA`

Occurrences: 2

Context: ... of features for a given image with height/width. LLaVA-NeXT is different from LLaVA         because it d...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...ocessor`], [`LlavaOnevisionImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~LlavaOnevisionVideoProcessor.__...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 2

Context: ...ds the `images` and `kwargs` arguments to         LlavaNextImageProcessor's [`~LlavaNextImageProcessor.__call__`] if `image...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlavaNextProcessor`

Occurrences: 4

Context: ...a LLaMa tokenizer into a single processor.      [`LlavaNextProcessor`] offers all the functionalities of [`LlavaOnevis...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessor`

Occurrences: 2

Context: ...ionalities of [`LlavaOnevisionVideoProcessor`], [`LlavaOnevisionImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~Llav...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlavaOnevisionProcessor`

Occurrences: 2

Context: ...     },         "image_kwargs": {},     }   class LlavaOnevisionProcessor(ProcessorMixin):     r"""     Constructs a LLaVa-...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlavaOnevisionProcessorKwargs`

Occurrences: 4

Context: ...t   logger = logging.get_logger(__name__)   class LlavaOnevisionProcessorKwargs(ProcessingKwargs, total=False):     # see process...

[View in documentation](processing_llava_onevision.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 3

Context: ...xtProcessor`] offers all the functionalities of [`LlavaOnevisionVideoProcessor`], [`LlavaOnevisionImageProcessor`] and [`LlamaTo...

[View in documentation](processing_llava_onevision.py_docs.md)

### `MultiModalData`

Occurrences: 2

Context: ...e, to_numpy_array from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_llava_onevision.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_llava_onevision.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_llava_onevision.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...v...

[View in documentation](processing_llava_onevision.py_docs.md)

### `ProcessingKwargs`

Occurrences: 3

Context: ...y from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_llava_onevision.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_llava_onevision.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_llava_onevision.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...video_utils ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: .....utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(__name__)   class L...

[View in documentation](processing_llava_onevision.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...st`]. See the     [`~LlavaOnevisionVideoProcessor.__call__`], [`~LlavaNextProcessor.__call__`] and [`~LlavaN...

[View in documentation](processing_llava_onevision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...default value is "anyres_max_9".     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `_expand_image_tokens`

Occurrences: 2

Context: ...      )             text, num_image_tokens = self._expand_image_tokens(                 text, image_sizes, height, width...

[View in documentation](processing_llava_onevision.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...rn (unpadded_features, newline_features)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwarg...

[View in documentation](processing_llava_onevision.py_docs.md)

### `_get_number_of_features`

Occurrences: 3

Context: ..._size                     num_image_tokens = self._get_number_of_features(orig_height, orig_width, height, width)          ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `_get_unpadded_features`

Occurrences: 3

Context: ...       unpadded_features, newline_features = self._get_unpadded_features(             orig_height, orig_width, patches_hei...

[View in documentation](processing_llava_onevision.py_docs.md)

### `anyres_max_`

Occurrences: 1

Context: ...num_patches = int(self.vision_aspect_ratio.strip("anyres_max_"))         ratio = math.sqrt(current_height * cur...

[View in documentation](processing_llava_onevision.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_llava_onevision.py_docs.md)

### `audio_lengths`

Occurrences: 1

Context: ...rames, height, width) per each video.             audio_lengths (list[int], *optional*):                 The inpu...

[View in documentation](processing_llava_onevision.py_docs.md)

### `base_features`

Occurrences: 2

Context: ...vers the entire image (no CLS for SigLIP)         base_features = self.num_image_tokens         num_image_tokens ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `batch_num_image_tokens`

Occurrences: 3

Context: ...essed_height, processed_width = size              batch_num_image_tokens = []             num_image_patches = [1] * len(im...

[View in documentation](processing_llava_onevision.py_docs.md)

### `batch_num_images`

Occurrences: 5

Context: ...s, **output_kwargs["images_kwargs"])              batch_num_images = iter(image_inputs["batch_num_images"])         ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...ge_inputs["pixel_values"][0][0]),                 channel_dim=output_kwargs["images_kwargs"].get("data_format")...

[View in documentation](processing_llava_onevision.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...      Should be same as in model's config         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... class for LLaVa-Onevision. """  import math from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](processing_llava_onevision.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...image_token_id", None)             else tokenizer.convert_tokens_to_ids(self.image_token)         )         self.video_to...

[View in documentation](processing_llava_onevision.py_docs.md)

### `current_aspect_ratio`

Occurrences: 2

Context: ...   original_aspect_ratio = width / height         current_aspect_ratio = current_width / current_height         if origi...

[View in documentation](processing_llava_onevision.py_docs.md)

### `current_height`

Occurrences: 10

Context: ...number of features from that.         """         current_height = patches_height * scale_height         current_w...

[View in documentation](processing_llava_onevision.py_docs.md)

### `current_width`

Occurrences: 8

Context: ...nt_height = patches_height * scale_height         current_width = patches_width * scale_width          original_a...

[View in documentation](processing_llava_onevision.py_docs.md)

### `data_format`

Occurrences: 2

Context: ...  channel_dim=output_kwargs["images_kwargs"].get("data_format"),             )             text, num_image_toke...

[View in documentation](processing_llava_onevision.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_util...

[View in documentation](processing_llava_onevision.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import M...

[View in documentation](processing_llava_onevision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....video_utils import VideoInput   logger = logging.get_logger(__name__)   class LlavaOnevisionProcessorKwargs(P...

[View in documentation](processing_llava_onevision.py_docs.md)

### `height_best_resolution`

Occurrences: 2

Context: ...elf.image_processor.image_grid_pinpoints          height_best_resolution, width_best_resolution = select_best_resolution( ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 3

Context: ...th: int, height: int, width: int) -> int:         image_grid_pinpoints = self.image_processor.image_grid_pinpoints      ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_inputs`

Occurrences: 6

Context: ...provide a string, or a list of strings")          image_inputs = video_inputs = {}          if images is not Non...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_kwargs`

Occurrences: 1

Context: ...rn_mm_token_type_ids": False,         },         "image_kwargs": {},     }   class LlavaOnevisionProcessor(Proce...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_newline`

Occurrences: 1

Context: ...age_tokens = self.num_image_tokens + 1  # one for image_newline                 else:                     if not ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_processing_utils import select_best_resolution from ...image_utils...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor ([`LlavaOnevisionImageProcessor`], *optional*):  ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...ixels as Idefics, thus `1` patch`             for image_size in image_sizes:                 orig_height, orig...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_sizes`

Occurrences: 11

Context: ...rned when `videos` is not `None`.             - **image_sizes** -- Size of each image that will be used to unpa...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_token`

Occurrences: 8

Context: ...     in a chat into a tokenizable string.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...zer, "video_token") else video_token         self.image_token_id = (             tokenizer.image_token_id         ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssing_utils import select_best_resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array...

[View in documentation](processing_llava_onevision.py_docs.md)

### `images_kwargs`

Occurrences: 7

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])              batch_num_images = iter(image_inp...

[View in documentation](processing_llava_onevision.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_llava_onevision.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_llava_onevision.py_docs.md)

### `is_multi_image`

Occurrences: 3

Context: ...mages)  # should consume iterable                 is_multi_image = num_images != 1             else:              ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...ge_tokens      # Adapted from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_unp...

[View in documentation](processing_llava_onevision.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `math`

Occurrences: 5

Context: ... Processor class for LLaVa-Onevision. """  import math from collections.abc import Iterable from typing ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `max_num_patches`

Occurrences: 2

Context: ...       newline_features = current_height          max_num_patches = int(self.vision_aspect_ratio.strip("anyres_max_...

[View in documentation](processing_llava_onevision.py_docs.md)

### `max_num_vision_tokens`

Occurrences: 4

Context: ...[int],     ):         prompt_strings = []         max_num_vision_tokens = 0         for sample in text:             if sp...

[View in documentation](processing_llava_onevision.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `new_height`

Occurrences: 2

Context: ..._aspect_ratio > current_aspect_ratio:             new_height = int(round(height * (current_width / width), 7))...

[View in documentation](processing_llava_onevision.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...t_height -= padding * 2         else:             new_width = int(round(width * (current_height / height), 7)...

[View in documentation](processing_llava_onevision.py_docs.md)

### `newline_features`

Occurrences: 5

Context: ...elf.num_image_tokens))         unpadded_features, newline_features = self._get_unpadded_features(             orig_h...

[View in documentation](processing_llava_onevision.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...["images_kwargs"].get("data_format"))             num_frames = one_video.shape[0]  # frame dim is always after...

[View in documentation](processing_llava_onevision.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...          batch_num_image_tokens = []             num_image_patches = [1] * len(image_sizes)  # llava-ov doesn't batc...

[View in documentation](processing_llava_onevision.py_docs.md)

### `num_image_tokens`

Occurrences: 20

Context: ... The video processor is a required input.         num_image_tokens (`int`, *optional*):             Number of image ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...      if special_token in sample:                 num_images = next(batch_num_images)  # should consume iterab...

[View in documentation](processing_llava_onevision.py_docs.md)

### `num_video_tokens`

Occurrences: 2

Context: ...= math.ceil(patches_height_width / 2)             num_video_tokens = (num_frames * pooled_height_width * pooled_heig...

[View in documentation](processing_llava_onevision.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...erable from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_llava_onevision.py_docs.md)

### `one_video`

Occurrences: 7

Context: ...s, **output_kwargs["videos_kwargs"])              one_video = video_inputs.get("pixel_values_videos")[0]     ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `orig_height`

Occurrences: 7

Context: ...size = original_size.tolist()                     orig_height, orig_width = original_size                     n...

[View in documentation](processing_llava_onevision.py_docs.md)

### `orig_width`

Occurrences: 7

Context: ...al_size.tolist()                     orig_height, orig_width = original_size                     num_image_tok...

[View in documentation](processing_llava_onevision.py_docs.md)

### `original_aspect_ratio`

Occurrences: 2

Context: ...rent_width = patches_width * scale_width          original_aspect_ratio = width / height         current_aspect_ratio = c...

[View in documentation](processing_llava_onevision.py_docs.md)

### `original_size`

Occurrences: 5

Context: ...   while special_token in sample:                 original_size = next(image_sizes)  # should consume iterable   ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `output_kwargs`

Occurrences: 8

Context: ...when `images` is not `None`.         """          output_kwargs = self._merge_kwargs(             LlavaOnevisionP...

[View in documentation](processing_llava_onevision.py_docs.md)

### `patches_height`

Occurrences: 5

Context: .../ height, width_best_resolution // width          patches_height = patches_width = int(math.sqrt(self.num_image_to...

[View in documentation](processing_llava_onevision.py_docs.md)

### `patches_height_width`

Occurrences: 2

Context: ...# frame dim is always after batch dim             patches_height_width = int(math.sqrt(self.num_image_tokens))          ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `patches_width`

Occurrences: 4

Context: ...est_resolution // width          patches_height = patches_width = int(math.sqrt(self.num_image_tokens))         u...

[View in documentation](processing_llava_onevision.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `pixel_values_videos`

Occurrences: 3

Context: ...rned when `images` is not `None`.             - **pixel_values_videos** -- Pixel values of a video input to be fed to a...

[View in documentation](processing_llava_onevision.py_docs.md)

### `pooled_height_width`

Occurrences: 3

Context: ...int(math.sqrt(self.num_image_tokens))             pooled_height_width = math.ceil(patches_height_width / 2)            ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `processed_height`

Occurrences: 2

Context: ...ight"], size["width"]))             )             processed_height, processed_width = size              batch_num_im...

[View in documentation](processing_llava_onevision.py_docs.md)

### `processed_width`

Occurrences: 2

Context: ...h"]))             )             processed_height, processed_width = size              batch_num_image_tokens = []  ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `processing_llava_next`

Occurrences: 1

Context: ...    # Adapted from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_unpadded_features     def...

[View in documentation](processing_llava_onevision.py_docs.md)

### `processing_utils`

Occurrences: 2

Context: ...mageInput, get_image_size, to_numpy_array from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_llava_onevision.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...  batch_num_images: Iterable[int],     ):         prompt_strings = []         max_num_vision_tokens = 0         fo...

[View in documentation](processing_llava_onevision.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_llava_onevision.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "image_kwargs": {},  ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... * num_video_tokens) for sample in text]          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_llava_onevision.py_docs.md)

### `scale_height`

Occurrences: 4

Context: ...ig_width], image_grid_pinpoints         )         scale_height, scale_width = height_best_resolution // height, ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `scale_width`

Occurrences: 4

Context: ...ge_grid_pinpoints         )         scale_height, scale_width = height_best_resolution // height, width_best_re...

[View in documentation](processing_llava_onevision.py_docs.md)

### `select_best_resolution`

Occurrences: 2

Context: ...atchFeature from ...image_processing_utils import select_best_resolution from ...image_utils import ImageInput, get_image_...

[View in documentation](processing_llava_onevision.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ....size             size = (                 (size["shortest_edge"], size["shortest_edge"])                 if "sho...

[View in documentation](processing_llava_onevision.py_docs.md)

### `special_token`

Occurrences: 5

Context: ...         height: int,         width: int,         special_token: str,         batch_num_images: Iterable[int],   ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...={**text_inputs, **image_inputs, **video_inputs}, tensor_type=return_tensors)      def _expand_image_tokens(   ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...s"].pop("return_mm_token_type_ids", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_llava_onevision.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...cumentation for usage.     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_llava_onevision.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ......image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import MultiModalData, P...

[View in documentation](processing_llava_onevision.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_llava_onevision.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...       LlavaOnevisionProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_unpadded_features`

Occurrences: 1

Context: ...      return num_image_tokens      # Adapted from transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_unpadded_features     def _get_unpadded_features(self, height, widt...

[View in documentation](processing_llava_onevision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `unpadded_features`

Occurrences: 5

Context: ...h = int(math.sqrt(self.num_image_tokens))         unpadded_features, newline_features = self._get_unpadded_features( ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `video_inputs`

Occurrences: 5

Context: ...g, or a list of strings")          image_inputs = video_inputs = {}          if images is not None:             ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...       The tokenizer is a required input.         video_processor ([`LlavaOnevisionVideoProcessor`], *optional*):  ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `video_sizes`

Occurrences: 2

Context: ...get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_llava_onevision.py_docs.md)

### `video_token`

Occurrences: 9

Context: ...cial token used to denote image location.         video_token (`str`, *optional*, defaults to `"<video>"`):    ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `video_token_id`

Occurrences: 3

Context: ...s_to_ids(self.image_token)         )         self.video_token_id = (             tokenizer.video_token_id         ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...t, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(_...

[View in documentation](processing_llava_onevision.py_docs.md)

### `videos_kwargs`

Occurrences: 1

Context: ...s = self.video_processor(videos, **output_kwargs["videos_kwargs"])              one_video = video_inputs.get("pix...

[View in documentation](processing_llava_onevision.py_docs.md)

### `vision_aspect_ratio`

Occurrences: 5

Context: ...cial token used to denote video location.         vision_aspect_ratio (`str`, *optional*, defaults to `"anyres_max_9"`)...

[View in documentation](processing_llava_onevision.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...alue is set to an empty list.         """         vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_llava_onevision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 6

Context: ...agethat will be returned by vision tower.         vision_feature_select_strategy (`str`, *optional*):             The feature sele...

[View in documentation](processing_llava_onevision.py_docs.md)

### `width_best_resolution`

Occurrences: 2

Context: ...e_grid_pinpoints          height_best_resolution, width_best_resolution = select_best_resolution(             [orig_heigh...

[View in documentation](processing_llava_onevision.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_llava_onevision.py_docs.md)

