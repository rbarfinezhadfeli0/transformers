# Keywords: processing_llava.py

**File**: `src/transformers/models/llava/processing_llava.py`
**Keywords extracted**: 71

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, get_image_...

[View in documentation](processing_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_llava.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processin...

[View in documentation](processing_llava.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ... functionalities of [`LlavaImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~LlavaProcessor.__call__`] and [...

[View in documentation](processing_llava.py_docs.md)

### `LlavaImageProcessor`

Occurrences: 2

Context: ...vaProcessor`] offers all the functionalities of [`LlavaImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~Llav...

[View in documentation](processing_llava.py_docs.md)

### `LlavaProcessor`

Occurrences: 5

Context: ..."return_mm_token_type_ids": False},     }   class LlavaProcessor(ProcessorMixin):     r"""     Constructs a LLaVa ...

[View in documentation](processing_llava.py_docs.md)

### `LlavaProcessorKwargs`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LlavaProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_llava.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...numpy_array from ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Un...

[View in documentation](processing_llava.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_llava.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rocessor class for Llava. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_llava.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_llava.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokeni...

[View in documentation](processing_llava.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_llava.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_llava.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_llava.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_llava.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_llava.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You have to specify at least one of `images` or ...

[View in documentation](processing_llava.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...amaTokenizerFast`]. See the     [`~LlavaProcessor.__call__`] and [`~LlavaProcessor.decode`] for more informa...

[View in documentation](processing_llava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pended, no need to set this arg.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_llava.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_llava.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...age_token_id = tokenizer.encode(self.image_token, add_special_tokens=False)[0]         super().__init__(image_processo...

[View in documentation](processing_llava.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_llava.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_llava.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...      Should be same as in model's config         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_llava.py_docs.md)

### `crop_size`

Occurrences: 5

Context: ...         images_kwargs.update(kwargs)             crop_size = images_kwargs.get("crop_size", None) or self.im...

[View in documentation](processing_llava.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_llava.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import (...

[View in documentation](processing_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class LlavaProcessorKwargs(Processing...

[View in documentation](processing_llava.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...     )         if images is not None:             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_llava.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`LlavaImageProcessor`], *optional*):           ...

[View in documentation](processing_llava.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_llava.py_docs.md)

### `image_token`

Occurrences: 9

Context: ...     in a chat into a tokenizable string.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_llava.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...zer, "image_token") else image_token         self.image_token_id = tokenizer.encode(self.image_token, add_special_...

[View in documentation](processing_llava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array...

[View in documentation](processing_llava.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])         else:             image_inputs = {}   ...

[View in documentation](processing_llava.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if image...

[View in documentation](processing_llava.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_llava.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_llava.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](processing_llava.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_llava.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_llava.py_docs.md)

### `num_additional_image_tokens`

Occurrences: 6

Context: ...cial token used to denote image location.         num_additional_image_tokens (`int`, *optional*, defaults to 0):             N...

[View in documentation](processing_llava.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...[num_image_tokens] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)             vision_data....

[View in documentation](processing_llava.py_docs.md)

### `num_image_tokens`

Occurrences: 10

Context: ...size(to_numpy_array(pixel_values[0]))             num_image_tokens = (height // self.patch_size) * (                ...

[View in documentation](processing_llava.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_llava.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...fy at least one of `images` or `text`.")          output_kwargs = self._merge_kwargs(             LlavaProcessorK...

[View in documentation](processing_llava.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...       The tokenizer is a required input.         patch_size (`int`, *optional*):             Patch size from ...

[View in documentation](processing_llava.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_llava.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mageInput, get_image_size, to_numpy_array from ...processing_utils import (     MultiModalData,     ProcessingKwargs...

[View in documentation](processing_llava.py_docs.md)

### `prompt_strings`

Occurrences: 5

Context: ...processing if we have the necessary parts         prompt_strings = text         if image_inputs.get("pixel_values"...

[View in documentation](processing_llava.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ...ne) or self.image_processor.crop_size             resized_height, resized_width = crop_size["height"], crop_size["...

[View in documentation](processing_llava.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ...e_processor.crop_size             resized_height, resized_width = crop_size["height"], crop_size["width"]        ...

[View in documentation](processing_llava.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_llava.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...ts = {         "text_kwargs": {"padding": False, "return_mm_token_type_ids": False},     }   class LlavaProcessor(ProcessorM...

[View in documentation](processing_llava.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_llava.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_llava.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_llava.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {"padding": False, "return_mm_token_type_ids": ...

[View in documentation](processing_llava.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ......image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import (     MultiModalD...

[View in documentation](processing_llava.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...Kwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_llava.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             LlavaProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_llava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """ Processor class for Llava. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_llava.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 6

Context: ...        Patch size from the vision tower.         vision_feature_select_strategy (`str`, *optional*):             The feature sele...

[View in documentation](processing_llava.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_llava.py_docs.md)

