# Keywords: processing_aya_vision.py

**File**: `src/transformers/models/aya_vision/processing_aya_vision.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ... Constructs a AyaVision processor which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer i...

[View in documentation](processing_aya_vision.py_docs.md)

### `AyaVision`

Occurrences: 1

Context: ...cessor(ProcessorMixin):     r"""     Constructs a AyaVision processor which wraps a [`AutoImageProcessor`] an...

[View in documentation](processing_aya_vision.py_docs.md)

### `AyaVisionProcessor`

Occurrences: 4

Context: ..."crop_to_patches": True,         },     }   class AyaVisionProcessor(ProcessorMixin):     r"""     Constructs a AyaVis...

[View in documentation](processing_aya_vision.py_docs.md)

### `AyaVisionProcessorKwargs`

Occurrences: 4

Context: ..._base import PreTokenizedInput, TextInput   class AyaVisionProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_aya_vision.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput, make_flat_...

[View in documentation](processing_aya_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_aya_vision.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...processing_util...

[View in documentation](processing_aya_vision.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...at_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_aya_vision.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_aya_vision.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](processing_aya_vision.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class AyaVisionProcessorKwargs(Proce...

[View in documentation](processing_aya_vision.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):       ...

[View in documentation](processing_aya_vision.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](processing_aya_vision.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...or which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer into a single processor that inherits...

[View in documentation](processing_aya_vision.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...s from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_aya_vision.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_aya_vision.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_aya_vision.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_aya_vision.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class AyaVisionProcessorKwargs(ProcessingKwargs...

[View in documentation](processing_aya_vision.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...   """         if text is None:             raise ValueError("You have to specify text.")          output_kwar...

[View in documentation](processing_aya_vision.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...er functionalities. See the [`~AyaVisionProcessor.__call__`] and [`~AyaVisionProcessor.decode`] for more inf...

[View in documentation](processing_aya_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_aya_vision.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_aya_vision.py_docs.md)

### `_prompt_split_image`

Occurrences: 2

Context: ...f_img_token, end_of_img_token]         )      def _prompt_split_image(self, num_patches):         """         Create a ...

[View in documentation](processing_aya_vision.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_aya_vision.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_aya_vision.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...to represent the cover image in the text.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_aya_vision.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...bal_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.img_patch_token)         self.image_ids = to...

[View in documentation](processing_aya_vision.py_docs.md)

### `crop_to_patches`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "crop_to_patches": True,         },     }   class AyaVisionProcess...

[View in documentation](processing_aya_vision.py_docs.md)

### `downsample_factor`

Occurrences: 3

Context: ...e used to represent an image in the text.         downsample_factor (`int`, *optional*, defaults to 1):             T...

[View in documentation](processing_aya_vision.py_docs.md)

### `end_of_img_token`

Occurrences: 6

Context: ...resent the start of an image in the text.         end_of_img_token (`str`, *optional*, defaults to `"<|END_OF_IMG|>"...

[View in documentation](processing_aya_vision.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](processing_aya_vision.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_ids`

Occurrences: 2

Context: ..._tokens_to_ids(self.img_patch_token)         self.image_ids = tokenizer.convert_tokens_to_ids(             [i...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_index`

Occurrences: 4

Context: ...hes = image_inputs.pop("num_patches")             image_index = 0             processed_text = []             f...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...  text = [text]          # Process images         image_inputs = {}         if images is not None:             i...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ....decode`] for more information.     Args:         image_processor ([`AutoImageProcessor`], *optional*):            ...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...to the size given to the image processor.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...ile_global_token = tile_global_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.img_patch_...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ... with structured image tokens                     image_tokens = self._prompt_split_image(num_patches[image_inde...

[View in documentation](processing_aya_vision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...

[View in documentation](processing_aya_vision.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "images_kwargs": {             "crop_to_patches": True,         ...

[View in documentation](processing_aya_vision.py_docs.md)

### `img_line_break_token`

Occurrences: 4

Context: ... to represent an image patch in the text.         img_line_break_token (`str`, *optional*, defaults to `"<|IMG_LINE_BREA...

[View in documentation](processing_aya_vision.py_docs.md)

### `img_patch_token`

Occurrences: 8

Context: ...epresent the end of an image in the text.         img_patch_token (`str`, *optional*, defaults to `"<|IMG_PATCH|>"`...

[View in documentation](processing_aya_vision.py_docs.md)

### `img_patches_per_tile`

Occurrences: 3

Context: ...ith appropriate image tokens         """          img_patches_per_tile = (self.img_size // self.patch_size) ** 2        ...

[View in documentation](processing_aya_vision.py_docs.md)

### `img_size`

Occurrences: 6

Context: ...e size of image patches for tokenization.         img_size (`int`, *optional*, defaults to 364):            ...

[View in documentation](processing_aya_vision.py_docs.md)

### `img_string`

Occurrences: 5

Context: ...= (self.img_size // self.patch_size) ** 2         img_string = f"{self.start_of_img_token}"         if num_pat...

[View in documentation](processing_aya_vision.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if not ...

[View in documentation](processing_aya_vision.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_aya_vision.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_aya_vision.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_flat_list_of_images from ...processing_utils import MultiModalData, P...

[View in documentation](processing_aya_vision.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_aya_vision.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_aya_vision.py_docs.md)

### `new_prompt`

Occurrences: 5

Context: ...]             for prompt in text:                 new_prompt = prompt                 while "<image>" in new_p...

[View in documentation](processing_aya_vision.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...        images_kwargs.update(kwargs)              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_aya_vision.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...elf.img_size // self.patch_size) ** 2             num_image_tokens = [                 token_per_patch + 3 + sum(tok...

[View in documentation](processing_aya_vision.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ...ken]         )      def _prompt_split_image(self, num_patches):         """         Create a structured string ...

[View in documentation](processing_aya_vision.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ense.  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_aya_vision.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ... ValueError("You have to specify text.")          output_kwargs = self._merge_kwargs(             AyaVisionProces...

[View in documentation](processing_aya_vision.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "padding_side": "left",             "padding": True,           ...

[View in documentation](processing_aya_vision.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...       The tokenizer is a required input.         patch_size (`int`, *optional*, defaults to 28):             ...

[View in documentation](processing_aya_vision.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_aya_vision.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...patches")             image_index = 0             processed_text = []             for prompt in text:             ...

[View in documentation](processing_aya_vision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...port ImageInput, make_flat_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_aya_vision.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_aya_vision.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ..."left",             "padding": True,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_aya_vision.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_aya_vision.py_docs.md)

### `start_of_img_token`

Occurrences: 6

Context: ... factor by which to scale the patch size.         start_of_img_token (`str`, *optional*, defaults to `"<|START_OF_IMG|...

[View in documentation](processing_aya_vision.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_aya_vision.py_docs.md)

### `text_inputs`

Occurrences: 5

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_aya_vision.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding_side": "left",          ...

[View in documentation](processing_aya_vision.py_docs.md)

### `tile_global_token`

Occurrences: 6

Context: ... to represent an image patch in the text.         tile_global_token (`str`, *optional*, defaults to `"TILE_GLOBAL"`):...

[View in documentation](processing_aya_vision.py_docs.md)

### `tile_token`

Occurrences: 6

Context: ...ed to represent a line break in the text.         tile_token (`str`, *optional*, defaults to `"TILE"`):       ...

[View in documentation](processing_aya_vision.py_docs.md)

### `token_per_patch`

Occurrences: 3

Context: ...ge_size in image_sizes             ]              token_per_patch = (self.img_size // self.patch_size) ** 2        ...

[View in documentation](processing_aya_vision.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class AyaVi...

[View in documentation](processing_aya_vision.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            AyaVisionProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_aya_vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_aya_vision.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_aya_vision.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_aya_vision.py_docs.md)

