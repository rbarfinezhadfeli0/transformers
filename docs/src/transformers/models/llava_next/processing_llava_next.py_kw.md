# Keywords: processing_llava_next.py

**File**: `src/transformers/models/llava_next/processing_llava_next.py`
**Keywords extracted**: 98

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_utils import select_best...

[View in documentation](processing_llava_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_llava_next.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...select_best_resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processin...

[View in documentation](processing_llava_next.py_docs.md)

### `LLaVA`

Occurrences: 2

Context: ... of features for a given image with height/width. LLaVA-NeXT is different from LLaVA         because it d...

[View in documentation](processing_llava_next.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...ctionalities of [`LlavaNextImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~LlavaNextProcessor.__call__`] a...

[View in documentation](processing_llava_next.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 4

Context: ...xtProcessor`] offers all the functionalities of [`LlavaNextImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~Llav...

[View in documentation](processing_llava_next.py_docs.md)

### `LlavaNextProcessor`

Occurrences: 5

Context: ...         "do_pad": True,         },     }   class LlavaNextProcessor(ProcessorMixin):     r"""     Constructs a LLaVa-...

[View in documentation](processing_llava_next.py_docs.md)

### `LlavaNextProcessorKwargs`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LlavaNextProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_llava_next.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...numpy_array from ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Un...

[View in documentation](processing_llava_next.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_llava_next.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...sor class for LLaVa-NeXT. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_llava_next.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_llava_next.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokeni...

[View in documentation](processing_llava_next.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_llava_next.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_llava_next.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_llava_next.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_llava_next.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You have to specify at least images or text.")  ...

[View in documentation](processing_llava_next.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...okenizerFast`]. See the     [`~LlavaNextProcessor.__call__`] and [`~LlavaNextProcessor.decode`] for more inf...

[View in documentation](processing_llava_next.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pended, no need to set this arg.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_llava_next.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...rn (unpadded_features, newline_features)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_llava_next.py_docs.md)

### `_get_number_of_features`

Occurrences: 3

Context: ..._size                     num_image_tokens = self._get_number_of_features(orig_height, orig_width, height, width)          ...

[View in documentation](processing_llava_next.py_docs.md)

### `_get_unpadded_features`

Occurrences: 2

Context: ...       unpadded_features, newline_features = self._get_unpadded_features(             orig_height, orig_width, patches_hei...

[View in documentation](processing_llava_next.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_llava_next.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_llava_next.py_docs.md)

### `base_features`

Occurrences: 2

Context: ... covers the entire image (+1 for the CLS)         base_features = patches_height * patches_width + self.num_addit...

[View in documentation](processing_llava_next.py_docs.md)

### `batch_num_image_tokens`

Occurrences: 3

Context: ...essed_height, processed_width = size              batch_num_image_tokens = []             num_image_patches = [1] * len(im...

[View in documentation](processing_llava_next.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...      Should be same as in model's config         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_llava_next.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...image_token_id", None)             else tokenizer.convert_tokens_to_ids(self.image_token)         )         super().__ini...

[View in documentation](processing_llava_next.py_docs.md)

### `current_aspect_ratio`

Occurrences: 2

Context: ...   original_aspect_ratio = width / height         current_aspect_ratio = current_width / current_height         if origi...

[View in documentation](processing_llava_next.py_docs.md)

### `current_height`

Occurrences: 7

Context: ...number of features from that.         """         current_height = patches_height * scale_height         current_w...

[View in documentation](processing_llava_next.py_docs.md)

### `current_width`

Occurrences: 6

Context: ...nt_height = patches_height * scale_height         current_width = patches_width * scale_width          original_a...

[View in documentation](processing_llava_next.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "do_pad": True,         },     }   class LlavaNextProcess...

[View in documentation](processing_llava_next.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_util...

[View in documentation](processing_llava_next.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import (...

[View in documentation](processing_llava_next.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class LlavaNextProcessorKwargs(Proces...

[View in documentation](processing_llava_next.py_docs.md)

### `height_best_resolution`

Occurrences: 2

Context: ...elf.image_processor.image_grid_pinpoints          height_best_resolution, width_best_resolution = select_best_resolution( ...

[View in documentation](processing_llava_next.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 3

Context: ...th: int, height: int, width: int) -> int:         image_grid_pinpoints = self.image_processor.image_grid_pinpoints      ...

[View in documentation](processing_llava_next.py_docs.md)

### `image_inputs`

Occurrences: 6

Context: ...     )         if images is not None:             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_llava_next.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_processing_utils import select_best_resolution from ...image_utils...

[View in documentation](processing_llava_next.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor ([`LlavaNextImageProcessor`], *optional*):       ...

[View in documentation](processing_llava_next.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...e self.image_token in sample:                     image_size = next(image_sizes)                     if not is...

[View in documentation](processing_llava_next.py_docs.md)

### `image_sizes`

Occurrences: 8

Context: ...rings = text         if image_inputs:             image_sizes = iter(image_inputs["image_sizes"])             h...

[View in documentation](processing_llava_next.py_docs.md)

### `image_token`

Occurrences: 10

Context: ...     in a chat into a tokenizable string.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_llava_next.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...zer, "image_token") else image_token         self.image_token_id = (             tokenizer.image_token_id         ...

[View in documentation](processing_llava_next.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssing_utils import select_best_resolution from ...image_utils import ImageInput, get_image_size, to_numpy_array...

[View in documentation](processing_llava_next.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "images_kwargs": {             "do_pad": True,         },     } ...

[View in documentation](processing_llava_next.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if image...

[View in documentation](processing_llava_next.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_llava_next.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_llava_next.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](processing_llava_next.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_llava_next.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_llava_next.py_docs.md)

### `new_height`

Occurrences: 2

Context: ..._aspect_ratio > current_aspect_ratio:             new_height = int(round(height * (current_width / width), 7))...

[View in documentation](processing_llava_next.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...t_height -= padding * 2         else:             new_width = int(round(width * (current_height / height), 7)...

[View in documentation](processing_llava_next.py_docs.md)

### `newline_features`

Occurrences: 4

Context: ...dth // self.patch_size         unpadded_features, newline_features = self._get_unpadded_features(             orig_h...

[View in documentation](processing_llava_next.py_docs.md)

### `num_additional_image_tokens`

Occurrences: 5

Context: ...cial token used to denote image location.         num_additional_image_tokens (`int`, *optional*, defaults to 0):             N...

[View in documentation](processing_llava_next.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...          batch_num_image_tokens = []             num_image_patches = [1] * len(image_sizes)  # llava-next doesn't ba...

[View in documentation](processing_llava_next.py_docs.md)

### `num_image_tokens`

Occurrences: 9

Context: ...ight, orig_width = image_size                     num_image_tokens = self._get_number_of_features(orig_height, orig_...

[View in documentation](processing_llava_next.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_llava_next.py_docs.md)

### `orig_height`

Occurrences: 7

Context: ...ge_size = image_size.tolist()                     orig_height, orig_width = image_size                     num_...

[View in documentation](processing_llava_next.py_docs.md)

### `orig_width`

Occurrences: 7

Context: ...ge_size.tolist()                     orig_height, orig_width = image_size                     num_image_tokens...

[View in documentation](processing_llava_next.py_docs.md)

### `original_aspect_ratio`

Occurrences: 2

Context: ...rent_width = patches_width * scale_width          original_aspect_ratio = width / height         current_aspect_ratio = c...

[View in documentation](processing_llava_next.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...ve to specify at least images or text.")          output_kwargs = self._merge_kwargs(             LlavaNextProces...

[View in documentation](processing_llava_next.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...       The tokenizer is a required input.         patch_size (`int`, *optional*):             Patch size from ...

[View in documentation](processing_llava_next.py_docs.md)

### `patches_height`

Occurrences: 5

Context: .../ height, width_best_resolution // width          patches_height = height // self.patch_size         patches_width...

[View in documentation](processing_llava_next.py_docs.md)

### `patches_width`

Occurrences: 5

Context: ...atches_height = height // self.patch_size         patches_width = width // self.patch_size         unpadded_featu...

[View in documentation](processing_llava_next.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_llava_next.py_docs.md)

### `processed_height`

Occurrences: 2

Context: ...ight"], size["width"]))             )             processed_height, processed_width = size              batch_num_im...

[View in documentation](processing_llava_next.py_docs.md)

### `processed_width`

Occurrences: 2

Context: ...h"]))             )             processed_height, processed_width = size              batch_num_image_tokens = []  ...

[View in documentation](processing_llava_next.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mageInput, get_image_size, to_numpy_array from ...processing_utils import (     MultiModalData,     ProcessingKwargs...

[View in documentation](processing_llava_next.py_docs.md)

### `prompt_strings`

Occurrences: 7

Context: ...provide a string, or a list of strings")          prompt_strings = text         if image_inputs:             image...

[View in documentation](processing_llava_next.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_llava_next.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_llava_next.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...age_token) for sample in prompt_strings]          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_llava_next.py_docs.md)

### `scale_height`

Occurrences: 4

Context: ...ig_width], image_grid_pinpoints         )         scale_height, scale_width = height_best_resolution // height, ...

[View in documentation](processing_llava_next.py_docs.md)

### `scale_width`

Occurrences: 4

Context: ...ge_grid_pinpoints         )         scale_height, scale_width = height_best_resolution // height, width_best_re...

[View in documentation](processing_llava_next.py_docs.md)

### `select_best_resolution`

Occurrences: 2

Context: ...atchFeature from ...image_processing_utils import select_best_resolution from ...image_utils import ImageInput, get_image_...

[View in documentation](processing_llava_next.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ....size             size = (                 (size["shortest_edge"], size["shortest_edge"])                 if "sho...

[View in documentation](processing_llava_next.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_number_of_features(...

[View in documentation](processing_llava_next.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...s"].pop("return_mm_token_type_ids", None)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_llava_next.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_llava_next.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ......image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import (     MultiModalD...

[View in documentation](processing_llava_next.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Kwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_llava_next.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            LlavaNextProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_llava_next.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """ Processor class for LLaVa-NeXT. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_llava_next.py_docs.md)

### `unpadded_features`

Occurrences: 4

Context: ... patches_width = width // self.patch_size         unpadded_features, newline_features = self._get_unpadded_features( ...

[View in documentation](processing_llava_next.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...along with other useful data.         """         vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_llava_next.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 6

Context: ...        Patch size from the vision tower.         vision_feature_select_strategy (`str`, *optional*):             The feature sele...

[View in documentation](processing_llava_next.py_docs.md)

### `width_best_resolution`

Occurrences: 2

Context: ...e_grid_pinpoints          height_best_resolution, width_best_resolution = select_best_resolution(             [orig_heigh...

[View in documentation](processing_llava_next.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_llava_next.py_docs.md)

