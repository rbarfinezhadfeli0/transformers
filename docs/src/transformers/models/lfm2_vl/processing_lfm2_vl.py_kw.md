# Keywords: processing_lfm2_vl.py

**File**: `src/transformers/models/lfm2_vl/processing_lfm2_vl.py`
**Keywords extracted**: 99

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ... Unpack, ) from ...tokenization_utils_base import BatchEncoding, TextInput from ...utils import logging   logger ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_neste...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ...ls import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_ut...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `Lfm2VlProcessor`

Occurrences: 3

Context: ...plit_into_words": False,         },     }   class Lfm2VlProcessor(ProcessorMixin):     r"""     Constructs a Lfm2Vl...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `Lfm2VlProcessorKwargs`

Occurrences: 3

Context: ... use_image_special_tokens: Optional[bool]   class Lfm2VlProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `Lfm2VlTextKwargs`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Lfm2VlTextKwargs(TextKwargs, total=False):     use_image_special_t...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...under the License. import math from typing import Optional, Union  from ...feature_extraction_utils import B...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... forwards all its arguments to LFM2Tokeniser's [`~PreTrainedTokenizer.batch_decode`]. Please         refer to the docst...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...rocessor is a required input.         tokenizer (`PreTrainedTokenizerBase`):             An instance of [`PreTrainedTokeniz...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...l return tensors of a particular framework. See [`PreTrainedTokenizerFast.__call__`] for more                 information. ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t_of_images from ...processing_utils import (     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ocessing_utils import (     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenizati...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of type `list[Image...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...okens.             return_tensors (`Optional[str, TensorType]`, *optional*):                 If set, will retu...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ... ...tokenization_utils_base import BatchEncoding, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...t (     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ext is None and images is None:             raise ValueError("You must provide one of `text` or `images`.")   ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..., chat_template=chat_template, **kwargs)      def __call__(         self,         images: Optional[Union[Ima...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor,         t...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `_get_image_num_tokens`

Occurrences: 2

Context: ... num_thumbnail_tokens, num_tokens_per_tile = self._get_image_num_tokens(image_size, **images_kwargs)                  if ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...   "use_image_special_tokens": True,             "add_special_tokens": False,             "padding": False,           ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...    return thumbnail_tokens, tile_tokens      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `batched_decode_output`

Occurrences: 2

Context: ... method for more information.         """         batched_decode_output = self.tokenizer.batch_decode(*args, **kwargs)   ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `batched_images`

Occurrences: 4

Context: ....image_processor.fetch_images(images)             batched_images = make_nested_list_of_images(images)             ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...model. The tokenizer is a required input.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `decode`

Occurrences: 3

Context: ...gs)         return batched_decode_output      def decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `decode_output`

Occurrences: 2

Context: ... method for more information.         """         decode_output = self.tokenizer.decode(*args, **kwargs)         ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 6

Context: ...le_size", self.image_processor.tile_size)         downsample_factor = images_kwargs.get("downsample_factor", self.ima...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `dwn_num_patches_height`

Occurrences: 2

Context: ...h = image_width // encoder_patch_size             dwn_num_patches_height = math.ceil(num_patches_height / downsample_facto...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `dwn_num_patches_tile`

Occurrences: 3

Context: ...es_tile = tile_size // encoder_patch_size         dwn_num_patches_tile = math.ceil(num_patches_tile / downsample_factor)...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `dwn_num_patches_width`

Occurrences: 2

Context: ...m_patches_height / downsample_factor)             dwn_num_patches_width = math.ceil(num_patches_width / downsample_factor...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `encoder_patch_size`

Occurrences: 6

Context: ..., self.image_processor.downsample_factor)         encoder_patch_size = images_kwargs.get("encoder_patch_size", self.im...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `expand_text_with_placeholders`

Occurrences: 2

Context: ...same."                 )              text = self.expand_text_with_placeholders(                 text,                 batched_im...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ... math from typing import Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             batched_images = make_nested_...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class Lfm2VlTextKwargs(TextKwargs, to...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_cols`

Occurrences: 4

Context: ...=vision_inputs.pop("image_rows"),                 image_cols=vision_inputs.pop("image_cols"),                 ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_data`

Occurrences: 2

Context: ...args,     ):         prompt_strings = []          image_data = iter(zip(*[image_rows, image_cols, image_sizes]...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_end_token`

Occurrences: 3

Context: ..._token = tokenizer.image_start_token         self.image_end_token = tokenizer.image_end_token         self.image_th...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_height`

Occurrences: 2

Context: ..._tokens = 0         if use_thumbnail:             image_height, image_width = image_size             num_patches...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...essor`] and [`Lfm2Tokenizer`].      Args:         image_processor (`Lfm2VlImageProcessor`):              An instanc...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_rows`

Occurrences: 4

Context: ...,                 batched_images,                 image_rows=vision_inputs.pop("image_rows"),                 ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...lf.image_start_token                  rows, cols, image_size = next(image_data)                 num_thumbnail_...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...=vision_inputs.pop("image_cols"),                 image_sizes=vision_inputs.pop("image_sizes"),                ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_start_token`

Occurrences: 3

Context: ..._token_id = tokenizer.image_token_id         self.image_start_token = tokenizer.image_start_token         self.image_...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_thumbnail`

Occurrences: 1

Context: ...en         self.image_thumbnail_token = tokenizer.image_thumbnail         super().__init__(image_processor, tokeniz...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_thumbnail_token`

Occurrences: 2

Context: ...nd_token = tokenizer.image_end_token         self.image_thumbnail_token = tokenizer.image_thumbnail         super().__ini...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_token`

Occurrences: 7

Context: ...tr] = None,         **kwargs,     ):         self.image_token = tokenizer.image_token         self.image_token_...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ....image_token = tokenizer.image_token         self.image_token_id = tokenizer.image_token_id         self.image_sta...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, make_nested_list_of_images fro...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...      if use_thumbnail:             image_height, image_width = image_size             num_patches_height = ima...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `images_kwargs`

Occurrences: 10

Context: ...args: Lfm2VlTextKwargs     _defaults = {         "images_kwargs": {             "return_row_col_info": True,     ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `img_row_`

Occurrences: 1

Context: ...             sample_text_with_image_tokens += f"<|img_row_{row + 1}_col_{col + 1}|>"                        ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...False,             "padding": False,             "is_split_into_words": False,         },     }   class Lfm2VlProcessor...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ort BatchEncoding, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, make_nested_list_of_images from ...processing_utils import (     ProcessingK...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `math`

Occurrences: 4

Context: ...sions and # limitations under the License. import math from typing import Optional, Union  from ...featu...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...      return decode_output      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `n_images_in_images`

Occurrences: 3

Context: ...s, **output_kwargs["images_kwargs"])              n_images_in_images = [len(sublist) for sublist in batched_images]   ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `n_images_in_text`

Occurrences: 5

Context: ...provide a string, or a list of strings")          n_images_in_text = [sample.count(self.image_token) for sample in t...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `num_patches_height`

Occurrences: 2

Context: ...mage_height, image_width = image_size             num_patches_height = image_height // encoder_patch_size             ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `num_patches_tile`

Occurrences: 2

Context: ...m_patches_height * dwn_num_patches_width          num_patches_tile = tile_size // encoder_patch_size         dwn_num...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `num_patches_width`

Occurrences: 2

Context: ... = image_height // encoder_patch_size             num_patches_width = image_width // encoder_patch_size             d...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `num_thumbnail_tokens`

Occurrences: 4

Context: ...ls, image_size = next(image_data)                 num_thumbnail_tokens, num_tokens_per_tile = self._get_image_num_tokens...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `num_tokens_per_tile`

Occurrences: 2

Context: ...image_data)                 num_thumbnail_tokens, num_tokens_per_tile = self._get_image_num_tokens(image_size, **images...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... of a single image token."             )          output_kwargs = self._merge_kwargs(             Lfm2VlProcessor...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, make_nested_list_of_images from ...processing_utils import (     ProcessingKwargs,     ProcessorMixin...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...ns: bool,         **images_kwargs,     ):         prompt_strings = []          image_data = iter(zip(*[image_rows,...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `return_row_col_info`

Occurrences: 1

Context: ...aults = {         "images_kwargs": {             "return_row_col_info": True,         },         "text_kwargs": {      ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...to a proper sequence of image tokens.             return_tensors (`Optional[str, TensorType]`, *optional*):       ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `sample_images`

Occurrences: 2

Context: ...age_cols, image_sizes]))         for sample_text, sample_images in zip(text, images):             split_sample = ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `sample_text`

Occurrences: 2

Context: ...mage_rows, image_cols, image_sizes]))         for sample_text, sample_images in zip(text, images):             ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `sample_text_with_image_tokens`

Occurrences: 11

Context: ...= sample_text.split(self.image_token)             sample_text_with_image_tokens = ""             for i, image in enumerate(sample...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `split_sample`

Occurrences: 3

Context: ..., sample_images in zip(text, images):             split_sample = sample_text.split(self.image_token)            ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...text_inputs)          return BatchFeature(inputs, tensor_type=return_tensors)      def expand_text_with_placeho...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...ext_kwargs"].pop("return_tensors", None)          text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `text_kwargs`

Occurrences: 5

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: Lfm2VlTextKwargs     _defaults = {         "imag...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `thumbnail_tokens`

Occurrences: 3

Context: ...il", self.image_processor.use_thumbnail)          thumbnail_tokens = 0         if use_thumbnail:             image_h...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `tile_size`

Occurrences: 4

Context: ...nt], **images_kwargs) -> tuple[int, int]:         tile_size = images_kwargs.get("tile_size", self.image_proce...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `tile_tokens`

Occurrences: 2

Context: ...eil(num_patches_tile / downsample_factor)         tile_tokens = dwn_num_patches_tile * dwn_num_patches_tile    ...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ame for name in tokenizer_input_names if name != "token_type_ids"]         return list(tokenizer_input_names + ima...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...essorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base import BatchEncoding, TextInput from ...utils imp...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...s(             Lfm2VlProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `tokenizer_input_names`

Occurrences: 4

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...# limitations under the License. import math from typing import Optional, Union  from ...feature_extractio...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `use_image_special_tokens`

Occurrences: 11

Context: ...ss Lfm2VlTextKwargs(TextKwargs, total=False):     use_image_special_tokens: Optional[bool]   class Lfm2VlProcessorKwargs(Pro...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `use_thumbnail`

Occurrences: 4

Context: ... self.image_processor.encoder_patch_size)         use_thumbnail = images_kwargs.get("use_thumbnail", self.image_p...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `vision_inputs`

Occurrences: 5

Context: ... = make_nested_list_of_images(images)             vision_inputs = self.image_processor(batched_images, **output_k...

[View in documentation](processing_lfm2_vl.py_docs.md)

### `with`

Occurrences: 3

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](processing_lfm2_vl.py_docs.md)

