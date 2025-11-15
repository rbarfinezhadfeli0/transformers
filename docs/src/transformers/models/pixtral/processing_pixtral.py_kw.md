# Keywords: processing_pixtral.py

**File**: `src/transformers/models/pixtral/processing_pixtral.py`
**Keywords extracted**: 88

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_i...

[View in documentation](processing_pixtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_pixtral.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import (...

[View in documentation](processing_pixtral.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...e functionalities of [`CLIPImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~PixtralProcessor.__call__`] and...

[View in documentation](processing_pixtral.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...valid_image from ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Un...

[View in documentation](processing_pixtral.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_pixtral.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...cessor class for Pixtral. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_pixtral.py_docs.md)

### `PixtralImageProcessor`

Occurrences: 1

Context: ...nformation.      Args:         image_processor ([`PixtralImageProcessor`], *optional*):             The image processor i...

[View in documentation](processing_pixtral.py_docs.md)

### `PixtralProcessor`

Occurrences: 5

Context: ...turn is_url(elem) or is_valid_image(elem)   class PixtralProcessor(ProcessorMixin):     r"""     Constructs a Pixtra...

[View in documentation](processing_pixtral.py_docs.md)

### `PixtralProcessorKwargs`

Occurrences: 4

Context: ...e   logger = logging.get_logger(__name__)   class PixtralProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_pixtral.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_vision_availab...

[View in documentation](processing_pixtral.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokeni...

[View in documentation](processing_pixtral.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_pixtral.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_pixtral.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_pixtral.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import is_vision_available, logging...

[View in documentation](processing_pixtral.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_pixtral.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...aTokenizerFast`]. See the     [`~PixtralProcessor.__call__`] and [`~PixtralProcessor.decode`] for more infor...

[View in documentation](processing_pixtral.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...enote the end of an image input.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_pixtral.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_pixtral.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_pixtral.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_pixtral.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...g factor for the spatial merge operation.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_pixtral.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...rn_mm_token_type_ids": False,         },         "common_kwargs": {             "return_tensors": "pt",         }...

[View in documentation](processing_pixtral.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...age_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.image_break_token ...

[View in documentation](processing_pixtral.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_pixtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t get_resize_output_image_size   logger = logging.get_logger(__name__)   class PixtralProcessorKwargs(Processi...

[View in documentation](processing_pixtral.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...able():     from .image_processing_pixtral import get_resize_output_image_size   logger = logging.get_logger(__name__)   class P...

[View in documentation](processing_pixtral.py_docs.md)

### `image_break_token`

Occurrences: 6

Context: ...cial token used to denote image location.         image_break_token (`str`, *optional*, defaults to `"[IMG_BREAK]"`):...

[View in documentation](processing_pixtral.py_docs.md)

### `image_break_token_id`

Occurrences: 2

Context: ...vert_tokens_to_ids(self.image_token)         self.image_break_token_id = tokenizer.convert_tokens_to_ids(self.image_brea...

[View in documentation](processing_pixtral.py_docs.md)

### `image_end_token`

Occurrences: 6

Context: ... the end of a line of pixels in an image.         image_end_token (`str`, *optional*, defaults to `"[IMG_END]"`):  ...

[View in documentation](processing_pixtral.py_docs.md)

### `image_end_token_id`

Occurrences: 2

Context: ...okens_to_ids(self.image_break_token)         self.image_end_token_id = tokenizer.convert_tokens_to_ids(self.image_end_...

[View in documentation](processing_pixtral.py_docs.md)

### `image_ids`

Occurrences: 2

Context: ..._tokens_to_ids(self.image_end_token)         self.image_ids = [self.image_token_id, self.image_break_token_id...

[View in documentation](processing_pixtral.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...s_kwargs"]["patch_size"] = patch_size             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_pixtral.py_docs.md)

### `image_processing_pixtral`

Occurrences: 1

Context: ...le, logging   if is_vision_available():     from .image_processing_pixtral import get_resize_output_image_size   logger = lo...

[View in documentation](processing_pixtral.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor ([`PixtralImageProcessor`], *optional*):         ...

[View in documentation](processing_pixtral.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_pixtral.py_docs.md)

### `image_sizes`

Occurrences: 9

Context: ...ith the expanded image token sequence             image_sizes = iter(image_inputs["image_sizes"])             p...

[View in documentation](processing_pixtral.py_docs.md)

### `image_token`

Occurrences: 9

Context: ...     in a chat into a tokenizable string.         image_token (`str`, *optional*, defaults to `"[IMG]"`):      ...

[View in documentation](processing_pixtral.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...      self.image_token = image_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_pixtral.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...process...

[View in documentation](processing_pixtral.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...if images is not None:             output_kwargs["images_kwargs"]["patch_size"] = patch_size             image_in...

[View in documentation](processing_pixtral.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          patch_s...

[View in documentation](processing_pixtral.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_pixtral.py_docs.md)

### `is_image_or_image_url`

Occurrences: 2

Context: ... transformers.models.idefics2.processing_idefics2.is_image_or_image_url def is_image_or_image_url(elem):     return is_ur...

[View in documentation](processing_pixtral.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_pixtral.py_docs.md)

### `is_url`

Occurrences: 3

Context: ... transformers.models.idefics2.processing_idefics2.is_url def is_url(val) -> bool:     return isinstance(va...

[View in documentation](processing_pixtral.py_docs.md)

### `is_valid_image`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import (     MultiModalD...

[View in documentation](processing_pixtral.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_vision_available, logging   if is_vision_available():     from .im...

[View in documentation](processing_pixtral.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...ight, width, 3)),                     size=(size["longest_edge"], size["longest_edge"]),                     pat...

[View in documentation](processing_pixtral.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_pixtral.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not             `None`).       ...

[View in documentation](processing_pixtral.py_docs.md)

### `num_height_tokens`

Occurrences: 4

Context: ...ht, width = next(image_sizes)                     num_height_tokens = height // patch_size                     num_wi...

[View in documentation](processing_pixtral.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...dth_tokens + 1) * num_height_tokens)              num_image_patches = [1] * len(image_sizes)             vision_data....

[View in documentation](processing_pixtral.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...patch_size * self.spatial_merge_size              num_image_tokens = []             for height, width in image_sizes...

[View in documentation](processing_pixtral.py_docs.md)

### `num_width_tokens`

Occurrences: 4

Context: ...tokens = height // patch_size                     num_width_tokens = width // patch_size                     replace...

[View in documentation](processing_pixtral.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_pixtral.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...when `images` is not `None`.         """          output_kwargs = self._merge_kwargs(             PixtralProcesso...

[View in documentation](processing_pixtral.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ...       The tokenizer is a required input.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](processing_pixtral.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...text` is not             `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_pixtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...e_utils import ImageInput, is_valid_image from ...processing_utils import (     MultiModalData,     ProcessingKwargs...

[View in documentation](processing_pixtral.py_docs.md)

### `prompt_strings`

Occurrences: 5

Context: ...processing if we have the necessary parts         prompt_strings = text         if image_inputs.get("pixel_values"...

[View in documentation](processing_pixtral.py_docs.md)

### `replace_str`

Occurrences: 4

Context: ...ns[-1] = self.image_end_token                     replace_str = "".join(replace_tokens)                     rep...

[View in documentation](processing_pixtral.py_docs.md)

### `replace_strings`

Occurrences: 3

Context: ...es"])             prompt_strings = []             replace_strings = []              for sample in text:            ...

[View in documentation](processing_pixtral.py_docs.md)

### `replace_tokens`

Occurrences: 5

Context: ..._tokens = width // patch_size                     replace_tokens = [                         [self.image_token] * ...

[View in documentation](processing_pixtral.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ...for height, width in image_sizes:                 resized_height, resized_width = get_resize_output_image_size(   ...

[View in documentation](processing_pixtral.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ...h in image_sizes:                 resized_height, resized_width = get_resize_output_image_size(                  ...

[View in documentation](processing_pixtral.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_pixtral.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "common_kwargs": {   ...

[View in documentation](processing_pixtral.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...       },         "common_kwargs": {             "return_tensors": "pt",         },     }   # Copied from transfor...

[View in documentation](processing_pixtral.py_docs.md)

### `spatial_merge_size`

Occurrences: 6

Context: ...        Patch size from the vision tower.         spatial_merge_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](processing_pixtral.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_pixtral.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_pixtral.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_pixtral.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Kwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_pixtral.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             PixtralProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_pixtral.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_pixtral.py_docs.md)

### `transformers.models.idefics2.processing_idefics2.is_image_or_image_url`

Occurrences: 1

Context: ..., str) and val.startswith("http")   # Copied from transformers.models.idefics2.processing_idefics2.is_image_or_image_url def is_image_or_image_url(elem):     return is_ur...

[View in documentation](processing_pixtral.py_docs.md)

### `transformers.models.idefics2.processing_idefics2.is_url`

Occurrences: 1

Context: ..._tensors": "pt",         },     }   # Copied from transformers.models.idefics2.processing_idefics2.is_url def is_url(val) -> bool:     return isinstance(va...

[View in documentation](processing_pixtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """ Processor class for Pixtral. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_pixtral.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...along with other useful data.         """         vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_pixtral.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_pixtral.py_docs.md)

