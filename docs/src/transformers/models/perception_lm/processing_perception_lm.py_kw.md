# Keywords: processing_perception_lm.py

**File**: `src/transformers/models/perception_lm/processing_perception_lm.py`
**Keywords extracted**: 89

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, get_image_...

[View in documentation](processing_perception_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2025 Meta Platforms, Inc. and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](processing_perception_lm.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processin...

[View in documentation](processing_perception_lm.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...or PerceptionLM. """  from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](processing_perception_lm.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...tionLMVideoProcessor`], and the tokenizer (e.g. [`LlamaTokenizerFast`]). See the     [`~PerceptionLMProcessor.__call__...

[View in documentation](processing_perception_lm.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...e, to_numpy_array from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_perception_lm.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...s to be processed. Each image can be a PIL image, NumPy array, or PyTorch tensor.                 Both ch...

[View in documentation](processing_perception_lm.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_perception_lm.py_docs.md)

### `PerceptionLMProcessor`

Occurrences: 5

Context: ..._token_type_ids": False,         },     }   class PerceptionLMProcessor(ProcessorMixin):     r"""     Constructs a Percep...

[View in documentation](processing_perception_lm.py_docs.md)

### `PerceptionLMProcessorKwargs`

Occurrences: 4

Context: ...t   logger = logging.get_logger(__name__)   class PerceptionLMProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_perception_lm.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...v...

[View in documentation](processing_perception_lm.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...y from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_perception_lm.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_perception_lm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...d. Each image can be a PIL image, NumPy array, or PyTorch tensor.                 Both channels-first and c...

[View in documentation](processing_perception_lm.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_perception_lm.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...video_utils ...

[View in documentation](processing_perception_lm.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_perception_lm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   """         if text is None:             raise ValueError(                 "You have to specify at least `t...

[View in documentation](processing_perception_lm.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: .....utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(__name__)   class P...

[View in documentation](processing_perception_lm.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...izerFast`]). See the     [`~PerceptionLMProcessor.__call__`] and [`~PerceptionLMProcessor.decode`] for more ...

[View in documentation](processing_perception_lm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ed over projected vision tokens.     """      def __init__(         self,         video_processor=None,     ...

[View in documentation](processing_perception_lm.py_docs.md)

### `_expand_media_tokens`

Occurrences: 3

Context: ...ed media token sequence             sample = self._expand_media_tokens(sample, self.tokenizer.image_token, pixel_values)...

[View in documentation](processing_perception_lm.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ... sample_splits[-1]         return sample      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_perception_lm.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_perception_lm.py_docs.md)

### `aspect_ratio`

Occurrences: 5

Context: ...n_input_type == "thumb+tile":                     aspect_ratio = self.image_processor._fit_image_to_canvas(     ...

[View in documentation](processing_perception_lm.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...Returned when `text` is provided.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_perception_lm.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...        Patch size from the vision tower.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](processing_perception_lm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: .... """ Processor class for PerceptionLM. """  from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](processing_perception_lm.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_perception_lm.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import M...

[View in documentation](processing_perception_lm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....video_utils import VideoInput   logger = logging.get_logger(__name__)   class PerceptionLMProcessorKwargs(Pro...

[View in documentation](processing_perception_lm.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...     )         if images is not None:             image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](processing_perception_lm.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ... video processor to process video inputs.         image_processor ([`PerceptionLMImageProcessorFast`], *optional*):...

[View in documentation](processing_perception_lm.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ... sample      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_perception_lm.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...  self.pooling_ratio = pooling_ratio         self.image_token = tokenizer.image_token         self.video_token ...

[View in documentation](processing_perception_lm.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ....video_token = tokenizer.video_token         self.image_token_id = tokenizer.image_token_id         self.video_tok...

[View in documentation](processing_perception_lm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array...

[View in documentation](processing_perception_lm.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])         else:             image_inputs = {}   ...

[View in documentation](processing_perception_lm.py_docs.md)

### `img_height`

Occurrences: 2

Context: ..._canvas(                         img_width=width, img_height=height, tile_size=tile_size                     )...

[View in documentation](processing_perception_lm.py_docs.md)

### `img_width`

Occurrences: 2

Context: ...sor._fit_image_to_canvas(                         img_width=width, img_height=height, tile_size=tile_size    ...

[View in documentation](processing_perception_lm.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if image...

[View in documentation](processing_perception_lm.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_perception_lm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = ...

[View in documentation](processing_perception_lm.py_docs.md)

### `media_count`

Occurrences: 3

Context: ... media_token: str, media_iter: Iterable):         media_count = sample.count(media_token)         if media_coun...

[View in documentation](processing_perception_lm.py_docs.md)

### `media_iter`

Occurrences: 2

Context: ...pand_media_tokens(self, sample, media_token: str, media_iter: Iterable):         media_count = sample.count(me...

[View in documentation](processing_perception_lm.py_docs.md)

### `media_list`

Occurrences: 2

Context: ...ia_token)         if media_count > 0:             media_list = [next(media_iter) for _ in range(media_count)] ...

[View in documentation](processing_perception_lm.py_docs.md)

### `media_token`

Occurrences: 4

Context: ...sors)      def _expand_media_tokens(self, sample, media_token: str, media_iter: Iterable):         media_count ...

[View in documentation](processing_perception_lm.py_docs.md)

### `media_token_list`

Occurrences: 3

Context: ...le_splits = sample.split(media_token)             media_token_list = []             for media in media_list:        ...

[View in documentation](processing_perception_lm.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_perception_lm.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is provided).             - **pixe...

[View in documentation](processing_perception_lm.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...pe              num_image_tokens = []             num_image_patches = []             for height, width in image_sizes...

[View in documentation](processing_perception_lm.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...lf.image_processor.vision_input_type              num_image_tokens = []             num_image_patches = []          ...

[View in documentation](processing_perception_lm.py_docs.md)

### `num_media_tokens`

Occurrences: 4

Context: ...       num_tiles = media.shape[0]                 num_media_tokens = (                     (height // self.patch_siz...

[View in documentation](processing_perception_lm.py_docs.md)

### `num_tiles`

Occurrences: 6

Context: ...image_size(to_numpy_array(media))                 num_tiles = media.shape[0]                 num_media_tokens...

[View in documentation](processing_perception_lm.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...erable from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_perception_lm.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...ify `images` or `videos`."             )          output_kwargs = self._merge_kwargs(             PerceptionLMPro...

[View in documentation](processing_perception_lm.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...    The tokenizer to process text inputs.         patch_size (`int`, *optional*):             Patch size from ...

[View in documentation](processing_perception_lm.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ames` and if `text` is provided).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_perception_lm.py_docs.md)

### `pixel_values_videos`

Occurrences: 4

Context: ...turned when `images` is provided.             - **pixel_values_videos** -- Video pixel values to be fed to a model. Ret...

[View in documentation](processing_perception_lm.py_docs.md)

### `pooling_ratio`

Occurrences: 8

Context: ...ages in a chat into a tokenizable string.         pooling_ratio (`int`, *optional*, defaults to 2):             P...

[View in documentation](processing_perception_lm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mageInput, get_image_size, to_numpy_array from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_perception_lm.py_docs.md)

### `prompt_strings`

Occurrences: 4

Context: ...processing if we have the necessary parts         prompt_strings = []          pixel_values = iter(image_inputs.ge...

[View in documentation](processing_perception_lm.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_perception_lm.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },     }   class PerceptionLMPro...

[View in documentation](processing_perception_lm.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...o or batch of videos to be processed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_perception_lm.py_docs.md)

### `sample_splits`

Occurrences: 3

Context: ...ia_iter) for _ in range(media_count)]             sample_splits = sample.split(media_token)             media_tok...

[View in documentation](processing_perception_lm.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)      def _expand_media_tokens(sel...

[View in documentation](processing_perception_lm.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_perception_lm.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_perception_lm.py_docs.md)

### `tile_size`

Occurrences: 9

Context: ...         images_kwargs.update(kwargs)             tile_size = images_kwargs.get("tile_size", None) or self.im...

[View in documentation](processing_perception_lm.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ......image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import MultiModalData, P...

[View in documentation](processing_perception_lm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_perception_lm.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...         PerceptionLMProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_perception_lm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...M. """  from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_perception_lm.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         video_processor ([`PerceptionLMVideoProcessor`], *optional*):    ...

[View in documentation](processing_perception_lm.py_docs.md)

### `video_token`

Occurrences: 3

Context: ....image_token = tokenizer.image_token         self.video_token = tokenizer.video_token         self.image_token_...

[View in documentation](processing_perception_lm.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ..._token_id = tokenizer.image_token_id         self.video_token_id = tokenizer.video_token_id         super().__init...

[View in documentation](processing_perception_lm.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...t, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(_...

[View in documentation](processing_perception_lm.py_docs.md)

### `videos_inputs`

Occurrences: 4

Context: ... = {}          if videos is not None:             videos_inputs = self.video_processor(videos, **output_kwargs["v...

[View in documentation](processing_perception_lm.py_docs.md)

### `videos_kwargs`

Occurrences: 1

Context: ...s = self.video_processor(videos, **output_kwargs["videos_kwargs"])         else:             videos_inputs = {}  ...

[View in documentation](processing_perception_lm.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_perception_lm.py_docs.md)

### `vision_input_type`

Occurrences: 4

Context: ...ne) or self.image_processor.tile_size             vision_input_type = images_kwargs.get("vision_input_type", None) or...

[View in documentation](processing_perception_lm.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_perception_lm.py_docs.md)

