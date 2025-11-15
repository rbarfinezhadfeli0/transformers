# Keywords: processing_gemma3.py

**File**: `src/transformers/models/gemma3/processing_gemma3.py`
**Keywords extracted**: 72

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_neste...

[View in documentation](processing_gemma3.py_docs.md)

### `Gemma3Processor`

Occurrences: 2

Context: ...ratio_to_activate": 1.2,         },     }   class Gemma3Processor(ProcessorMixin):     def __init__(         self, ...

[View in documentation](processing_gemma3.py_docs.md)

### `Gemma3ProcessorKwargs`

Occurrences: 3

Context: ... TextInput from ...utils import to_py_obj   class Gemma3ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](processing_gemma3.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_ut...

[View in documentation](processing_gemma3.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...ed_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_gemma3.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...s under the License. import re from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_gemma3.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import to_py_obj   class...

[View in documentation](processing_gemma3.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...s from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_gemma3.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_gemma3.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import to_py_obj   class Gemma3Proc...

[View in documentation](processing_gemma3.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_gemma3.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ext is None and images is None:             raise ValueError("Provide at least one of `text` or `images`.")   ...

[View in documentation](processing_gemma3.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...emplate,             **kwargs,         )      def __call__(         self,         images: Optional[ImageInpu...

[View in documentation](processing_gemma3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   class Gemma3Processor(ProcessorMixin):     def __init__(         self,         image_processor,         t...

[View in documentation](processing_gemma3.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_gemma3.py_docs.md)

### `array_ids`

Occurrences: 3

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_gemma3.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ...))] for images in batched_images]             for batch_idx, (prompt, images, num_crops) in enumerate(zip(tex...

[View in documentation](processing_gemma3.py_docs.md)

### `batch_num_crops`

Occurrences: 2

Context: ...py_obj(image_inputs.pop("num_crops"))             batch_num_crops = [[num_crops.pop(0) for _ in range(len(images))]...

[View in documentation](processing_gemma3.py_docs.md)

### `batched_images`

Occurrences: 6

Context: ....image_processor.fetch_images(images)             batched_images = make_nested_list_of_images(images)             ...

[View in documentation](processing_gemma3.py_docs.md)

### `boi_token`

Occurrences: 9

Context: ..._token_id = tokenizer.image_token_id         self.boi_token = tokenizer.boi_token         self.image_token = ...

[View in documentation](processing_gemma3.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...      image_processor,         tokenizer,         chat_template=None,         image_seq_length: int = 256,       ...

[View in documentation](processing_gemma3.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "do_convert_rgb": True,             "do_pan_and_scan": False,    ...

[View in documentation](processing_gemma3.py_docs.md)

### `do_pan_and_scan`

Occurrences: 1

Context: ...             "do_convert_rgb": True,             "do_pan_and_scan": False,             "pan_and_scan_min_crop_size"...

[View in documentation](processing_gemma3.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...nizer.boi_token}{image_tokens_expanded}{tokenizer.eoi_token}\n\n"          super().__init__(             imag...

[View in documentation](processing_gemma3.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_gemma3.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             batched_images = make_nested_...

[View in documentation](processing_gemma3.py_docs.md)

### `formatted_image_text`

Occurrences: 2

Context: ...                  if num:                         formatted_image_text = (                             f"Here is the ori...

[View in documentation](processing_gemma3.py_docs.md)

### `full_image_sequence`

Occurrences: 2

Context: ...zer.image_token] * image_seq_length)         self.full_image_sequence = f"\n\n{tokenizer.boi_token}{image_tokens_expand...

[View in documentation](processing_gemma3.py_docs.md)

### `image_indexes`

Occurrences: 4

Context: ...atched_images, batch_num_crops)):                 image_indexes = [m.start() for m in re.finditer(self.boi_token,...

[View in documentation](processing_gemma3.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...provide a string, or a list of strings")          image_inputs = {}         if images is not None:             i...

[View in documentation](processing_gemma3.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...orMixin):     def __init__(         self,         image_processor,         tokenizer,         chat_template=None,  ...

[View in documentation](processing_gemma3.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ...er.model_input_names + ["token_type_ids"]         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_gemma3.py_docs.md)

### `image_seq_length`

Occurrences: 5

Context: ...   tokenizer,         chat_template=None,         image_seq_length: int = 256,         **kwargs,     ):         self...

[View in documentation](processing_gemma3.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_gemma3.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...self.boi_token = tokenizer.boi_token         self.image_token = tokenizer.image_token         image_tokens_expa...

[View in documentation](processing_gemma3.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ....image_seq_length = image_seq_length         self.image_token_id = tokenizer.image_token_id         self.boi_token...

[View in documentation](processing_gemma3.py_docs.md)

### `image_tokens_expanded`

Occurrences: 2

Context: ... self.image_token = tokenizer.image_token         image_tokens_expanded = "".join([tokenizer.image_token] * image_seq_len...

[View in documentation](processing_gemma3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images fro...

[View in documentation](processing_gemma3.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...urn_mm_token_type_ids": True,         },         "images_kwargs": {             "do_convert_rgb": True,          ...

[View in documentation](processing_gemma3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_gemma3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ds:             array_ids = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(...

[View in documentation](processing_gemma3.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_utils import MultiModalData, P...

[View in documentation](processing_gemma3.py_docs.md)

### `mm_token_type_ids`

Occurrences: 3

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(array_ids)             mm_token_t...

[View in documentation](processing_gemma3.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...tiModalData(**vision_data)      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_gemma3.py_docs.md)

### `num_crops`

Occurrences: 6

Context: ... tokens by the full expanded sequence             num_crops = to_py_obj(image_inputs.pop("num_crops"))       ...

[View in documentation](processing_gemma3.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ....image_seq_length] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)              vision_data...

[View in documentation](processing_gemma3.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...NOTE: no image cropping supported yet             num_image_tokens = [self.image_seq_length] * len(image_sizes)     ...

[View in documentation](processing_gemma3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort re from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_gemma3.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...de at least one of `text` or `images`.")          output_kwargs = self._merge_kwargs(             Gemma3Processor...

[View in documentation](processing_gemma3.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 1

Context: ...  "pan_and_scan_min_crop_size": 256,             "pan_and_scan_max_num_crops": 4,             "pan_and_scan_min_ratio_to_activ...

[View in documentation](processing_gemma3.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 1

Context: ...           "do_pan_and_scan": False,             "pan_and_scan_min_crop_size": 256,             "pan_and_scan_max_num_crops": ...

[View in documentation](processing_gemma3.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 1

Context: ...    "pan_and_scan_max_num_crops": 4,             "pan_and_scan_min_ratio_to_activate": 1.2,         },     }   class Gemma3Processor(P...

[View in documentation](processing_gemma3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, make_nested_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_gemma3.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": True,         },         "images_kwargs": {    ...

[View in documentation](processing_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...full_image_sequence) for prompt in text]          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_gemma3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_gemma3.py_docs.md)

### `text_inputs`

Occurrences: 5

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text=text, **output_kwargs["text...

[View in documentation](processing_gemma3.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_gemma3.py_docs.md)

### `to_py_obj`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import to_py_obj   class Gemma3ProcessorKwargs(ProcessingKwargs, t...

[View in documentation](processing_gemma3.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...self.image_token_id] = 1             text_inputs["token_type_ids"] = mm_token_type_ids.tolist()          return Ba...

[View in documentation](processing_gemma3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_gemma3.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...s(             Gemma3ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_gemma3.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names + ["token_type...

[View in documentation](processing_gemma3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...d # limitations under the License. import re from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_gemma3.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_gemma3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(array_ids)             mm_token_type_ids[array_id...

[View in documentation](processing_gemma3.py_docs.md)

