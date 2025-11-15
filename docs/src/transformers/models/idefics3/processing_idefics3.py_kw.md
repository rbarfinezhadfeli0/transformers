# Keywords: processing_idefics3.py

**File**: `src/transformers/models/idefics3/processing_idefics3.py`
**Keywords extracted**: 126

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...in, Unpack from ...tokenization_utils_base import AddedToken, BatchEncoding, TextInput from ...utils import lo...

[View in documentation](processing_idefics3.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rom ...tokenization_utils_base import AddedToken, BatchEncoding, TextInput from ...utils import logging   if TYPE...

[View in documentation](processing_idefics3.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_i...

[View in documentation](processing_idefics3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_idefics3.py_docs.md)

### `Idefics3Processor`

Occurrences: 5

Context: ...urn_row_col_info": True,         },     }   class Idefics3Processor(ProcessorMixin):     r"""     Constructs a Idefic...

[View in documentation](processing_idefics3.py_docs.md)

### `Idefics3ProcessorKwargs`

Occurrences: 4

Context: ...mage, image_token, global_img_token     )   class Idefics3ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_idefics3.py_docs.md)

### `IdeficsProcessor`

Occurrences: 2

Context: ...fics3TokenizerFast`]. See     the docstring of [`~IdeficsProcessor.__call__`] and [`~IdeficsProcessor.decode`] for m...

[View in documentation](processing_idefics3.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...ls import BatchFeature from ...image_utils import ImageInput, is_valid_image, load_image from ...processing_ut...

[View in documentation](processing_idefics3.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...image, load_image from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_idefics3.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of...

[View in documentation](processing_idefics3.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...CKING:     from ...tokenization_utils_base import PreTokenizedInput  logger = logging.get_logger(__name__)   def is_u...

[View in documentation](processing_idefics3.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...rocessor is a required input.         tokenizer (`PreTrainedTokenizerBase`, *optional*):             An instance of [`PreTr...

[View in documentation](processing_idefics3.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...l return tensors of a particular framework. See [`PreTrainedTokenizerFast.__call__`] for more                 information. ...

[View in documentation](processing_idefics3.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...e from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_idefics3.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ad...

[View in documentation](processing_idefics3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of type `list[Image...

[View in documentation](processing_idefics3.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...om itertools import accumulate from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...fea...

[View in documentation](processing_idefics3.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ctor**2))             return_tensors (`Union[str, TensorType]`, *optional*):                 If set, will retu...

[View in documentation](processing_idefics3.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...tion_utils_base import AddedToken, BatchEncoding, TextInput from ...utils import logging   if TYPE_CHECKING: ...

[View in documentation](processing_idefics3.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...ext is None and images is None:             raise ValueError("You must provide either `text` or `images`.")   ...

[View in documentation](processing_idefics3.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...t`]. See     the docstring of [`~IdeficsProcessor.__call__`] and [`~IdeficsProcessor.decode`] for more infor...

[View in documentation](processing_idefics3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self, image_processor, tokenizer=None, i...

[View in documentation](processing_idefics3.py_docs.md)

### `_extract_images_from_prompts`

Occurrences: 1

Context: ..., chat_template=chat_template, **kwargs)      def _extract_images_from_prompts(self, prompts):         prompt_images = []       ...

[View in documentation](processing_idefics3.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...data=inputs, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_idefics3.py_docs.md)

### `_prompt_single_image`

Occurrences: 2

Context: ..._image}"     )     return text_split_images   def _prompt_single_image(image_seq_len, fake_token_around_image, image_tok...

[View in documentation](processing_idefics3.py_docs.md)

### `_prompt_split_image`

Occurrences: 2

Context: ...return is_url(elem) or is_valid_image(elem)   def _prompt_split_image(image_seq_len, image_rows, image_cols, fake_token...

[View in documentation](processing_idefics3.py_docs.md)

### `accumulate`

Occurrences: 2

Context: ...or Idefics3. """  import re from itertools import accumulate from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](processing_idefics3.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_idefics3.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...+>\n?)+")          tokens_to_add = {             "additional_special_tokens": [                 self.fake_image_token,       ...

[View in documentation](processing_idefics3.py_docs.md)

### `array_ids`

Occurrences: 3

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(inputs["input_ids"])             mm_to...

[View in documentation](processing_idefics3.py_docs.md)

### `base_image_length`

Occurrences: 2

Context: ...ge_size in image_sizes             ]              base_image_length = self.image_seq_len + 3             col_length =...

[View in documentation](processing_idefics3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ds         >>> input_tokens = processor.tokenizer.batch_decode(input_ids)         >>> print(input_tokens)       ...

[View in documentation](processing_idefics3.py_docs.md)

### `batch_image_seq_lengths`

Occurrences: 3

Context: ...              prompt_strings = []                 batch_image_seq_lengths = []                 for sample, sample_rows, sam...

[View in documentation](processing_idefics3.py_docs.md)

### `begin_of_text`

Occurrences: 2

Context: ..._ids)         >>> print(input_tokens)         ['<|begin_of_text|><fake_token_around_image><global-img>((<image>)*...

[View in documentation](processing_idefics3.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...// patch_size) ** 2) / (scale_factor**2))         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_idefics3.py_docs.md)

### `col_length`

Occurrences: 2

Context: ...image_length = self.image_seq_len + 3             col_length = self.image_seq_len + 2             num_image_to...

[View in documentation](processing_idefics3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 5

Context: ...e_seq_len         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.fake_image_token_i...

[View in documentation](processing_idefics3.py_docs.md)

### `cumsum_images_in_text`

Occurrences: 3

Context: ...e images to match the prompts                     cumsum_images_in_text = [0] + list(accumulate(n_images_in_text))       ...

[View in documentation](processing_idefics3.py_docs.md)

### `do_image_splitting`

Occurrences: 1

Context: ...8B-Llama3")         >>> processor.image_processor.do_image_splitting = False  # Force as False to simplify the example...

[View in documentation](processing_idefics3.py_docs.md)

### `end_of_utterance`

Occurrences: 1

Context: ...       self.end_of_utterance_token = AddedToken("<end_of_utterance>", normalized=False, special=True).content       ...

[View in documentation](processing_idefics3.py_docs.md)

### `end_of_utterance_token`

Occurrences: 2

Context: ...malized=False, special=True).content         self.end_of_utterance_token = AddedToken("<end_of_utterance>", normalized=Fal...

[View in documentation](processing_idefics3.py_docs.md)

### `fake_image_token`

Occurrences: 6

Context: ...ptional[str] = None, **kwargs     ):         self.fake_image_token = AddedToken("<fake_token_around_image>", normali...

[View in documentation](processing_idefics3.py_docs.md)

### `fake_image_token_id`

Occurrences: 2

Context: ...vert_tokens_to_ids(self.image_token)         self.fake_image_token_id = tokenizer.convert_tokens_to_ids(self.fake_image...

[View in documentation](processing_idefics3.py_docs.md)

### `fake_image_wrapper`

Occurrences: 1

Context: ...              # Add +2 and +3 for special BOI/EOI/fake_image_wrapper tokens                         row_length = (self...

[View in documentation](processing_idefics3.py_docs.md)

### `fake_token_around_image`

Occurrences: 19

Context: ...plit_image(image_seq_len, image_rows, image_cols, fake_token_around_image, image_token, global_img_token):     """Prompt wi...

[View in documentation](processing_idefics3.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_idefics3.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._image          >>> processor = Idefics3Processor.from_pretrained("HuggingFaceM4/Idefics3-8B-Llama3")         >>> p...

[View in documentation](processing_idefics3.py_docs.md)

### `get_image_prompt_string`

Occurrences: 2

Context: ...       + f"{fake_token_around_image}"     )   def get_image_prompt_string(     image_rows, image_cols, image_seq_len, fake_...

[View in documentation](processing_idefics3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s_base import PreTokenizedInput  logger = logging.get_logger(__name__)   def is_url(val) -> bool:     return i...

[View in documentation](processing_idefics3.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...row_cols = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_idefics3.py_docs.md)

### `global_image_tag`

Occurrences: 3

Context: ...malized=False, special=True).content         self.global_image_tag = "<global-img>"  # https://github.com/huggingfac...

[View in documentation](processing_idefics3.py_docs.md)

### `global_image_token_id`

Occurrences: 1

Context: ...tokens_to_ids(self.fake_image_token)         self.global_image_token_id = tokenizer.convert_tokens_to_ids(self.global_ima...

[View in documentation](processing_idefics3.py_docs.md)

### `global_img_token`

Occurrences: 11

Context: ...image_cols, fake_token_around_image, image_token, global_img_token):     """Prompt with expanded image tokens for wh...

[View in documentation](processing_idefics3.py_docs.md)

### `image_cols`

Occurrences: 7

Context: ...ef _prompt_split_image(image_seq_len, image_rows, image_cols, fake_token_around_image, image_token, global_img...

[View in documentation](processing_idefics3.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ... im in sample] for sample in images]              image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_idefics3.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor (`Idefics3ImageProcessor`):             An instan...

[View in documentation](processing_idefics3.py_docs.md)

### `image_prompt_string`

Occurrences: 4

Context: ...ample_rows, sample_cols):                         image_prompt_string = get_image_prompt_string(                       ...

[View in documentation](processing_idefics3.py_docs.md)

### `image_prompt_strings`

Occurrences: 3

Context: ...nce of length `image_seq_len`                     image_prompt_strings = []                     image_seq_lengths = []  ...

[View in documentation](processing_idefics3.py_docs.md)

### `image_rows`

Occurrences: 7

Context: ...ge(elem)   def _prompt_split_image(image_seq_len, image_rows, image_cols, fake_token_around_image, image_token...

[View in documentation](processing_idefics3.py_docs.md)

### `image_seq_len`

Occurrences: 28

Context: ...or is_valid_image(elem)   def _prompt_split_image(image_seq_len, image_rows, image_cols, fake_token_around_image,...

[View in documentation](processing_idefics3.py_docs.md)

### `image_seq_lengths`

Occurrences: 3

Context: ...    image_prompt_strings = []                     image_seq_lengths = []                     for n_rows, n_cols in zi...

[View in documentation](processing_idefics3.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...el used. It is computed as: image_seq_len = int(((image_size // patch_size) ** 2) / (scale_factor**2))        ...

[View in documentation](processing_idefics3.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_idefics3.py_docs.md)

### `image_start_positions`

Occurrences: 4

Context: ...umerate(batch_image_seq_lengths):                 image_start_positions = np.where(array_ids[i] == self.fake_image_token_...

[View in documentation](processing_idefics3.py_docs.md)

### `image_token`

Occurrences: 22

Context: ... image_rows, image_cols, fake_token_around_image, image_token, global_img_token):     """Prompt with expanded i...

[View in documentation](processing_idefics3.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...  self.image_seq_len = image_seq_len         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_idefics3.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_image, load_image fro...

[View in documentation](processing_idefics3.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "images_kwargs": {             "return_row_col_info": True,     ...

[View in documentation](processing_idefics3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_s...

[View in documentation](processing_idefics3.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...t, return_tensors="pt", padding=True)         >>> input_ids = outputs.input_ids         >>> input_tokens = pr...

[View in documentation](processing_idefics3.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...    >>> input_ids = outputs.input_ids         >>> input_tokens = processor.tokenizer.batch_decode(input_ids)    ...

[View in documentation](processing_idefics3.py_docs.md)

### `is_image_or_image_url`

Occurrences: 4

Context: ...stance(val, str) and val.startswith("http")   def is_image_or_image_url(elem):     return is_url(elem) or is_valid_image(...

[View in documentation](processing_idefics3.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ... True,             "padding": False,             "is_split_into_words": False,             "return_mm_token_type_ids": ...

[View in documentation](processing_idefics3.py_docs.md)

### `is_url`

Occurrences: 4

Context: ...nput  logger = logging.get_logger(__name__)   def is_url(val) -> bool:     return isinstance(val, str) and...

[View in documentation](processing_idefics3.py_docs.md)

### `is_valid_image`

Occurrences: 3

Context: ...tchFeature from ...image_utils import ImageInput, is_valid_image, load_image from ...processing_utils import Multi...

[View in documentation](processing_idefics3.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...Processor class for Idefics3. """  import re from itertools import accumulate from typing import TYPE_CHECKIN...

[View in documentation](processing_idefics3.py_docs.md)

### `load_image`

Occurrences: 6

Context: ......image_utils import ImageInput, is_valid_image, load_image from ...processing_utils import MultiModalData, P...

[View in documentation](processing_idefics3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...en, BatchEncoding, TextInput from ...utils import logging   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](processing_idefics3.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ...y_ids = np.array(inputs["input_ids"])             mm_token_type_ids = np.zeros_like(array_ids)             for i, seq...

[View in documentation](processing_idefics3.py_docs.md)

### `n_cols`

Occurrences: 3

Context: ..._seq_lengths = []                     for n_rows, n_cols in zip(sample_rows, sample_cols):                ...

[View in documentation](processing_idefics3.py_docs.md)

### `n_images`

Occurrences: 4

Context: ...           image_rows = inputs.pop("rows", [[0] * n_images for n_images in n_images_in_text])               ...

[View in documentation](processing_idefics3.py_docs.md)

### `n_images_in_images`

Occurrences: 4

Context: ...rs", None)          n_images_in_text = []         n_images_in_images = []         inputs = {}          if text is not ...

[View in documentation](processing_idefics3.py_docs.md)

### `n_images_in_text`

Occurrences: 12

Context: ...ext_kwargs"].pop("return_tensors", None)          n_images_in_text = []         n_images_in_images = []         inpu...

[View in documentation](processing_idefics3.py_docs.md)

### `n_rows`

Occurrences: 3

Context: ...   image_seq_lengths = []                     for n_rows, n_cols in zip(sample_rows, sample_cols):        ...

[View in documentation](processing_idefics3.py_docs.md)

### `num_cols`

Occurrences: 2

Context: ...ches = []              for num_patches, num_rows, num_cols in num_image_row_cols:                 row_length...

[View in documentation](processing_idefics3.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...+ 2             num_image_tokens = []             num_image_patches = []              for num_patches, num_rows, num_...

[View in documentation](processing_idefics3.py_docs.md)

### `num_image_row_cols`

Occurrences: 2

Context: ...        images_kwargs.update(kwargs)              num_image_row_cols = [                 self.image_processor.get_numb...

[View in documentation](processing_idefics3.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...  col_length = self.image_seq_len + 2             num_image_tokens = []             num_image_patches = []          ...

[View in documentation](processing_idefics3.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...          num_image_patches = []              for num_patches, num_rows, num_cols in num_image_row_cols:       ...

[View in documentation](processing_idefics3.py_docs.md)

### `num_rows`

Occurrences: 2

Context: ..._image_patches = []              for num_patches, num_rows, num_cols in num_image_row_cols:                 ...

[View in documentation](processing_idefics3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_idefics3.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...ust provide either `text` or `images`.")          output_kwargs = self._merge_kwargs(             Idefics3Process...

[View in documentation](processing_idefics3.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ... computed as: image_seq_len = int(((image_size // patch_size) ** 2) / (scale_factor**2))         chat_template...

[View in documentation](processing_idefics3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, is_valid_image, load_image from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_idefics3.py_docs.md)

### `prompt_images`

Occurrences: 3

Context: ...tract_images_from_prompts(self, prompts):         prompt_images = []         for prompt in prompts:             i...

[View in documentation](processing_idefics3.py_docs.md)

### `prompt_strings`

Occurrences: 4

Context: ...mg_token = self.global_image_tag                  prompt_strings = []                 batch_image_seq_lengths = []...

[View in documentation](processing_idefics3.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> from transformers import Idefics3Proc...

[View in documentation](processing_idefics3.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...       "is_split_into_words": False,             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_idefics3.py_docs.md)

### `return_row_col_info`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "return_row_col_info": True,         },     }   class Idefics3Processo...

[View in documentation](processing_idefics3.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...>>> outputs = processor(images=images, text=text, return_tensors="pt", padding=True)         >>> input_ids = outpu...

[View in documentation](processing_idefics3.py_docs.md)

### `row_col_ids`

Occurrences: 1

Context: ...tokens_to_ids(self.global_image_tag)         self.row_col_ids = [             tokenizer.convert_tokens_to_ids(f...

[View in documentation](processing_idefics3.py_docs.md)

### `row_length`

Occurrences: 4

Context: ...fake_image_wrapper tokens                         row_length = (self.image_seq_len + 2) * n_cols + 1          ...

[View in documentation](processing_idefics3.py_docs.md)

### `row_x_col_y`

Occurrences: 2

Context: ...y surrounded by newline characters)         # or <row_x_col_y> tags (where x and y are digits, also optionally ...

[View in documentation](processing_idefics3.py_docs.md)

### `sample_cols`

Occurrences: 2

Context: ...ths = []                 for sample, sample_rows, sample_cols in zip(text, image_rows, image_cols):            ...

[View in documentation](processing_idefics3.py_docs.md)

### `sample_rows`

Occurrences: 2

Context: ...mage_seq_lengths = []                 for sample, sample_rows, sample_cols in zip(text, image_rows, image_cols)...

[View in documentation](processing_idefics3.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...eq_len = int(((image_size // patch_size) ** 2) / (scale_factor**2))         chat_template (`str`, *optional*): A...

[View in documentation](processing_idefics3.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ..._id)[0]                 j = 0                 for seq_len in seq_lengths:                     if j >= len(i...

[View in documentation](processing_idefics3.py_docs.md)

### `seq_lengths`

Occurrences: 2

Context: ...ids = np.zeros_like(array_ids)             for i, seq_lengths in enumerate(batch_image_seq_lengths):           ...

[View in documentation](processing_idefics3.py_docs.md)

### `split_sample`

Occurrences: 4

Context: ...ths.append(image_seq_lengths)                     split_sample = sample.split(image_token)                     i...

[View in documentation](processing_idefics3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...olist()          return BatchFeature(data=inputs, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_idefics3.py_docs.md)

### `text_inputs`

Occurrences: 5

Context: ...   prompt_strings.append(sample)                  text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_idefics3.py_docs.md)

### `text_kwargs`

Occurrences: 5

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_idefics3.py_docs.md)

### `text_split_images`

Occurrences: 5

Context: ... for when the image is split into patches."""     text_split_images = ""     for n_h in range(image_rows):         fo...

[View in documentation](processing_idefics3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import AddedToken, BatchEncoding, TextInput from ...

[View in documentation](processing_idefics3.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             Idefics3ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_idefics3.py_docs.md)

### `tokens_to_add`

Occurrences: 2

Context: ...<global-img>\n?|<row_\d+_col_\d+>\n?)+")          tokens_to_add = {             "additional_special_tokens": [   ...

[View in documentation](processing_idefics3.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... "<global-img>"  # https://github.com/huggingface/transformers/pull/32473/files/8063e5e17362571b693f1db95167f544...

[View in documentation](processing_idefics3.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...formers import Idefics3Processor         >>> from transformers.image_utils import load_image          >>> processor = Idefic...

[View in documentation](processing_idefics3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...  import re from itertools import accumulate from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](processing_idefics3.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_idefics3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(array_ids)             for i, seq_lengths in enum...

[View in documentation](processing_idefics3.py_docs.md)

