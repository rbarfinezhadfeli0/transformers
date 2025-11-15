# Keywords: processing_aria.py

**File**: `src/transformers/models/aria/processing_aria.py`
**Keywords extracted**: 79

---

## Keyword Index

### `AriaImageProcessor`

Occurrences: 2

Context: ...w tokenizer.      Args:         image_processor (`AriaImageProcessor`, *optional*):             The AriaImageProcessor...

[View in documentation](processing_aria.py_docs.md)

### `AriaImagesKwargs`

Occurrences: 2

Context: ...nsorType from ..auto import AutoTokenizer   class AriaImagesKwargs(ImagesKwargs, total=False):     split_image: bool...

[View in documentation](processing_aria.py_docs.md)

### `AriaProcessor`

Occurrences: 3

Context: ...eturn_tensors": TensorType.PYTORCH,     }   class AriaProcessor(ProcessorMixin):     """     AriaProcessor is a p...

[View in documentation](processing_aria.py_docs.md)

### `AriaProcessorKwargs`

Occurrences: 4

Context: ...x_image_size: int     min_image_size: int   class AriaProcessorKwargs(ProcessingKwargs, total=False):     images_kwargs...

[View in documentation](processing_aria.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...rom ...utils import TensorType from ..auto import AutoTokenizer   class AriaImagesKwargs(ImagesKwargs, total=Fals...

[View in documentation](processing_aria.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2024 The Rhymes-AI Teams Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_aria.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, Mul...

[View in documentation](processing_aria.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin...

[View in documentation](processing_aria.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...put from ...processing_utils import ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_aria.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_aria.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...limitations under the License. from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](processing_aria.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...orMixin, Unpack from ...tokenization_utils import PreTokenizedInput, TextInput from ...utils import TensorType from ....

[View in documentation](processing_aria.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ... use for image preprocessing.         tokenizer (`PreTrainedTokenizerBase`, *optional*):             An instance of [`PreTr...

[View in documentation](processing_aria.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...essing_utils import ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_aria.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t ImagesKwargs, MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils import PreToke...

[View in documentation](processing_aria.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_aria.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import TensorType from ..auto import AutoTokenizer   class AriaImag...

[View in documentation](processing_aria.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...m ...tokenization_utils import PreTokenizedInput, TextInput from ...utils import TensorType from ..auto impor...

[View in documentation](processing_aria.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_aria.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... tokenizer, chat_template=chat_template)      def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](processing_aria.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ing size conversions for images.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_aria.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_aria.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_aria.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_aria.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...model. The tokenizer is a required input.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](processing_aria.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_aria.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...ngs")          if images is not None:             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_aria.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_aria.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ... and the LLama slow tokenizer.      Args:         image_processor (`AriaImageProcessor`, *optional*):             T...

[View in documentation](processing_aria.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_aria.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](processing_aria.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_aria.py_docs.md)

### `image_token`

Occurrences: 5

Context: ...or k, v in size_conversion.items()}          self.image_token = tokenizer.image_token         self.image_token_...

[View in documentation](processing_aria.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ....image_token = tokenizer.image_token         self.image_token_id = tokenizer.image_token_id         if tokenizer i...

[View in documentation](processing_aria.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_aria.py_docs.md)

### `images_kwargs`

Occurrences: 8

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     images_kwargs: AriaImagesKwargs      _defaults = {         "tex...

[View in documentation](processing_aria.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_aria.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ture`] with the following fields:             - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_aria.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_aria.py_docs.md)

### `max_image_size`

Occurrences: 4

Context: ...esKwargs, total=False):     split_image: bool     max_image_size: int     min_image_size: int   class AriaProcesso...

[View in documentation](processing_aria.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...        images_kwargs.update(kwargs)              max_size = images_kwargs.get("max_image_size", None) or se...

[View in documentation](processing_aria.py_docs.md)

### `min_image_size`

Occurrences: 1

Context: ...    split_image: bool     max_image_size: int     min_image_size: int   class AriaProcessorKwargs(ProcessingKwargs...

[View in documentation](processing_aria.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_aria.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not             `None`).       ...

[View in documentation](processing_aria.py_docs.md)

### `modular_aria`

Occurrences: 2

Context: ...cally generated from src/transformers/models/aria/modular_aria.py. #               Do NOT edit this file manuall...

[View in documentation](processing_aria.py_docs.md)

### `num_crops`

Occurrences: 6

Context: ...        # expand the image_token according to the num_crops and tokens per image             tokens_per_image...

[View in documentation](processing_aria.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...r self.image_processor.max_image_size             num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_aria.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...age_size in image_sizes             ]             num_image_tokens = [self.size_conversion[max_size] * num_patches f...

[View in documentation](processing_aria.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ..._image_tokens = [self.size_conversion[max_size] * num_patches for num_patches in num_image_patches]            ...

[View in documentation](processing_aria.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...cense. from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_aria.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             AriaProcessorKw...

[View in documentation](processing_aria.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...id         if tokenizer is not None and tokenizer.pad_token is None:             tokenizer.pad_token = tokeni...

[View in documentation](processing_aria.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...rned when `images` is not `None`.             - **pixel_mask** -- Pixel mask to be fed to a model. Returned wh...

[View in documentation](processing_aria.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...text` is not             `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_aria.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, MultiModalData, ProcessingKw...

[View in documentation](processing_aria.py_docs.md)

### `prompt_strings`

Occurrences: 5

Context: ...n[image_inputs.pixel_values.shape[2]]             prompt_strings = []             num_crops = image_inputs.pop("nu...

[View in documentation](processing_aria.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ld be attended to by the model (when             `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_aria.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_aria.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...        "split_image": False,         },         "return_tensors": TensorType.PYTORCH,     }   class AriaProcessor...

[View in documentation](processing_aria.py_docs.md)

### `size_conversion`

Occurrences: 8

Context: ...ages in a chat into a tokenizable string.         size_conversion (`Dict`, *optional*):             A dictionary in...

[View in documentation](processing_aria.py_docs.md)

### `split_image`

Occurrences: 2

Context: ... AriaImagesKwargs(ImagesKwargs, total=False):     split_image: bool     max_image_size: int     min_image_size:...

[View in documentation](processing_aria.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_aria.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_aria.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...rgs: AriaImagesKwargs      _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_aria.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_aria.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             AriaProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_aria.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_aria.py_docs.md)

### `tokens_per_image`

Occurrences: 2

Context: ...to the num_crops and tokens per image             tokens_per_image = self.size_conversion[image_inputs.pixel_values....

[View in documentation](processing_aria.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_aria.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...None:             tokenizer.pad_token = tokenizer.unk_token          super().__init__(image_processor, tokeni...

[View in documentation](processing_aria.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_aria.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_aria.py_docs.md)

