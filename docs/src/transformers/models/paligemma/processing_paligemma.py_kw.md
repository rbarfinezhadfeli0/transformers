# Keywords: processing_paligemma.py

**File**: `src/transformers/models/paligemma/processing_paligemma.py`
**Keywords extracted**: 97

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... Unpack, ) from ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_paligemma.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_i...

[View in documentation](processing_paligemma.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 4

Context: ...functionalities of [`SiglipImageProcessor`] and [`GemmaTokenizerFast`]. See the     [`~PaliGemmaProcessor.__call__`] a...

[View in documentation](processing_paligemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_paligemma.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import (...

[View in documentation](processing_paligemma.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...valid_image from ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Te...

[View in documentation](processing_paligemma.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case ...

[View in documentation](processing_paligemma.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ssor class for PaliGemma. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_paligemma.py_docs.md)

### `PaliGemma`

Occurrences: 6

Context: ...ations under the License. """ Processor class for PaliGemma. """  from typing import Optional, Union  import ...

[View in documentation](processing_paligemma.py_docs.md)

### `PaliGemmaProcessor`

Occurrences: 7

Context: ...q_len * num_images}{bos_token}{prompt}\n"   class PaliGemmaProcessor(ProcessorMixin):     r"""     Constructs a PaliGe...

[View in documentation](processing_paligemma.py_docs.md)

### `PaliGemmaProcessorKwargs`

Occurrences: 3

Context: ...ist[TextInput], list[PreTokenizedInput]]]   class PaliGemmaProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_paligemma.py_docs.md)

### `PaliGemmaTextKwargs`

Occurrences: 2

Context: ...] + [f"<seg{i:0>3}>" for i in range(128)]   class PaliGemmaTextKwargs(TextKwargs):     suffix: Optional[Union[TextInput...

[View in documentation](processing_paligemma.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...rom ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_paligemma.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ...

[View in documentation](processing_paligemma.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenizati...

[View in documentation](processing_paligemma.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case of a NumPy array/...

[View in documentation](processing_paligemma.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 4

Context: ...maProcessor`] offers all the functionalities of [`SiglipImageProcessor`] and [`GemmaTokenizerFast`]. See the     [`~Pali...

[View in documentation](processing_paligemma.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_paligemma.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ..._utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_paligemma.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...ta,     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_paligemma.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...processor, "image_seq_length"):             raise ValueError("Image processor is missing an `image_seq_length`...

[View in documentation](processing_paligemma.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...okenizerFast`]. See the     [`~PaliGemmaProcessor.__call__`] and [`~PaliGemmaProcessor.decode`] for more inf...

[View in documentation](processing_paligemma.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_paligemma.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...return_data, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_paligemma.py_docs.md)

### `_is_str_or_image`

Occurrences: 4

Context: ...return is_url(elem) or is_valid_image(elem)   def _is_str_or_image(elem):     return isinstance(elem, (str)) or is_i...

[View in documentation](processing_paligemma.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...enizer.add_tokens(EXTRA_TOKENS)         tokenizer.add_bos_token = False         tokenizer.add_eos_token = False  ...

[View in documentation](processing_paligemma.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ...tokenizer.add_bos_token = False         tokenizer.add_eos_token = False          super().__init__(image_processor...

[View in documentation](processing_paligemma.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ial_tokens": [image_token]}             tokenizer.add_special_tokens(tokens_to_add)             self.image_token_id = ...

[View in documentation](processing_paligemma.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ..._token = tokenizer.image_token          tokenizer.add_tokens(EXTRA_TOKENS)         tokenizer.add_bos_token = F...

[View in documentation](processing_paligemma.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...alse, special=True)             tokens_to_add = {"additional_special_tokens": [image_token]}             tokenizer.add_specia...

[View in documentation](processing_paligemma.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(return_data["input_ids"])             ...

[View in documentation](processing_paligemma.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...lso contain the suffix input ids.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_paligemma.py_docs.md)

### `big_vision`

Occurrences: 2

Context: ...inetuning. See https://github.com/google-research/big_vision/blob/main/big_vision/configs/proj/paligemma/READM...

[View in documentation](processing_paligemma.py_docs.md)

### `bos_index`

Occurrences: 3

Context: ...ded_sample.rfind(IMAGE_TOKEN)                     bos_index = bos_rfind_index + len(IMAGE_TOKEN) if bos_rfind...

[View in documentation](processing_paligemma.py_docs.md)

### `bos_rfind_index`

Occurrences: 3

Context: ...OKEN * self.image_seq_length)                     bos_rfind_index = expanded_sample.rfind(IMAGE_TOKEN)             ...

[View in documentation](processing_paligemma.py_docs.md)

### `bos_token`

Occurrences: 7

Context: ...e_url(elem)   def build_string_from_input(prompt, bos_token, image_seq_len, image_token, num_images):     """...

[View in documentation](processing_paligemma.py_docs.md)

### `build_string_from_input`

Occurrences: 3

Context: ...elem, (str)) or is_image_or_image_url(elem)   def build_string_from_input(prompt, bos_token, image_seq_len, image_token, nu...

[View in documentation](processing_paligemma.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...   "images_kwargs": {             "data_format": "channels_first",         },     }   # Copied from transformers.m...

[View in documentation](processing_paligemma.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_paligemma.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..._add)             self.image_token_id = tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)             self.image_token = IMAGE...

[View in documentation](processing_paligemma.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "data_format": "channels_first",         },     }   # Copied f...

[View in documentation](processing_paligemma.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ... None:             suffix = [sfx + self.tokenizer.eos_token for sfx in suffix]         pixel_values = self.im...

[View in documentation](processing_paligemma.py_docs.md)

### `expanded_sample`

Occurrences: 6

Context: ...          for sample in text:                     expanded_sample = sample.replace(IMAGE_TOKEN, IMAGE_TOKEN * self....

[View in documentation](processing_paligemma.py_docs.md)

### `expanded_samples`

Occurrences: 3

Context: ...              ]             else:                 expanded_samples = []                 for sample in text:         ...

[View in documentation](processing_paligemma.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_paligemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)  IMAGE_TOKEN = "<image>" EXTRA_TOKENS =...

[View in documentation](processing_paligemma.py_docs.md)

### `image_list`

Occurrences: 3

Context: ...AGE_TOKEN,                         num_images=len(image_list) if isinstance(image_list, list) else 1,         ...

[View in documentation](processing_paligemma.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...decode`] for more information.      Args:         image_processor ([`SiglipImageProcessor`], *optional*):          ...

[View in documentation](processing_paligemma.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...nput_names + ["token_type_ids", "labels"]         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_paligemma.py_docs.md)

### `image_seq_len`

Occurrences: 5

Context: ...   def build_string_from_input(prompt, bos_token, image_seq_len, image_token, num_images):     """     Builds a s...

[View in documentation](processing_paligemma.py_docs.md)

### `image_seq_length`

Occurrences: 7

Context: ...,     ):         if not hasattr(image_processor, "image_seq_length"):             raise ValueError("Image processor ...

[View in documentation](processing_paligemma.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_paligemma.py_docs.md)

### `image_token`

Occurrences: 11

Context: ...ring_from_input(prompt, bos_token, image_seq_len, image_token, num_images):     """     Builds a string from th...

[View in documentation](processing_paligemma.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...dd_special_tokens(tokens_to_add)             self.image_token_id = tokenizer.convert_tokens_to_ids(IMAGE_TOKEN)   ...

[View in documentation](processing_paligemma.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...process...

[View in documentation](processing_paligemma.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...rn_mm_token_type_ids": False,         },         "images_kwargs": {             "data_format": "channels_first", ...

[View in documentation](processing_paligemma.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         suffix =...

[View in documentation](processing_paligemma.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...      ```         Here `inputs` will contain the `input_ids` and `token_type_ids` that follow         ```pyth...

[View in documentation](processing_paligemma.py_docs.md)

### `input_strings`

Occurrences: 4

Context: ...ages or list of list of images")                  input_strings = [                     build_string_from_input( ...

[View in documentation](processing_paligemma.py_docs.md)

### `is_image_or_image_url`

Occurrences: 3

Context: ... transformers.models.idefics2.processing_idefics2.is_image_or_image_url def is_image_or_image_url(elem):     return is_ur...

[View in documentation](processing_paligemma.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_paligemma.py_docs.md)

### `is_url`

Occurrences: 3

Context: ... transformers.models.idefics2.processing_idefics2.is_url def is_url(val) -> bool:     return isinstance(va...

[View in documentation](processing_paligemma.py_docs.md)

### `is_valid_image`

Occurrences: 5

Context: ...tchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import (     MultiModalD...

[View in documentation](processing_paligemma.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)  IMAGE_TO...

[View in documentation](processing_paligemma.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(return_data["input_ids"])             mm_token_type_ids = np.zeros_like(return_data["input_ids"])        ...

[View in documentation](processing_paligemma.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_paligemma.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ....image_seq_length] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)             vision_data....

[View in documentation](processing_paligemma.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...}         if image_sizes is not None:             num_image_tokens = [self.image_seq_length] * len(image_sizes)     ...

[View in documentation](processing_paligemma.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...ut(prompt, bos_token, image_seq_len, image_token, num_images):     """     Builds a string from the input prom...

[View in documentation](processing_paligemma.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_paligemma.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...ning if `suffix` is not None         """          output_kwargs = self._merge_kwargs(             PaliGemmaProces...

[View in documentation](processing_paligemma.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_paligemma.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...e_utils import ImageInput, is_valid_image from ...processing_utils import (     MultiModalData,     ProcessingKwargs...

[View in documentation](processing_paligemma.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_paligemma.py_docs.md)

### `return_data`

Occurrences: 6

Context: ...t_strings, inputs, modalities=["image"])          return_data = {**inputs, "pixel_values": pixel_values}       ...

[View in documentation](processing_paligemma.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_paligemma.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_paligemma.py_docs.md)

### `return_token_type_ids`

Occurrences: 4

Context: ...wargs["text_kwargs"].pop("suffix", None)          return_token_type_ids = True          if images is None:             ra...

[View in documentation](processing_paligemma.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...()          return BatchFeature(data=return_data, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_paligemma.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: PaliGemmaTextKwargs     _defaults = {         "t...

[View in documentation](processing_paligemma.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ...tokenizer(             input_strings,             text_pair=suffix,             return_token_type_ids=return_...

[View in documentation](processing_paligemma.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...  Here `inputs` will contain the `input_ids` and `token_type_ids` that follow         ```python         inputs["in...

[View in documentation](processing_paligemma.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...essorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput f...

[View in documentation](processing_paligemma.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            PaliGemmaProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_paligemma.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names + ["token_type...

[View in documentation](processing_paligemma.py_docs.md)

### `tokens_to_add`

Occurrences: 2

Context: ...OKEN, normalized=False, special=True)             tokens_to_add = {"additional_special_tokens": [image_token]}   ...

[View in documentation](processing_paligemma.py_docs.md)

### `transformers.models.idefics2.processing_idefics2.is_image_or_image_url`

Occurrences: 1

Context: ..., str) and val.startswith("http")   # Copied from transformers.models.idefics2.processing_idefics2.is_image_or_image_url def is_image_or_image_url(elem):     return is_ur...

[View in documentation](processing_paligemma.py_docs.md)

### `transformers.models.idefics2.processing_idefics2.is_url`

Occurrences: 1

Context: ...channels_first",         },     }   # Copied from transformers.models.idefics2.processing_idefics2.is_url def is_url(val) -> bool:     return isinstance(va...

[View in documentation](processing_paligemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """ Processor class for PaliGemma. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_paligemma.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...along with other useful data.         """         vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_paligemma.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...ce.")         if text is None:             logger.warning_once(                 "You are using PaliGemma without...

[View in documentation](processing_paligemma.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(return_data["input_ids"])             mm_token_ty...

[View in documentation](processing_paligemma.py_docs.md)

