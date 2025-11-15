# Keywords: processing_idefics2.py

**File**: `src/transformers/models/idefics2/processing_idefics2.py`
**Keywords extracted**: 81

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ... Unpack, ) from ...tokenization_utils_base import AddedToken, TextInput from ...utils import logging   if TYPE...

[View in documentation](processing_idefics2.py_docs.md)

### `BatchEncoding`

Occurrences: 1

Context: ...        Processes the input prompts and returns a BatchEncoding.          Example:          ```python         >>>...

[View in documentation](processing_idefics2.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_i...

[View in documentation](processing_idefics2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_idefics2.py_docs.md)

### `Idefics2Processor`

Occurrences: 4

Context: ...plit_into_words": False,         },     }   class Idefics2Processor(ProcessorMixin):     r"""     Constructs a IDEFIC...

[View in documentation](processing_idefics2.py_docs.md)

### `Idefics2ProcessorKwargs`

Occurrences: 3

Context: ...turn is_url(elem) or is_valid_image(elem)   class Idefics2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_idefics2.py_docs.md)

### `IdeficsProcessor`

Occurrences: 3

Context: ...2 image processor into a single processor.      [`IdeficsProcessor`] offers all the functionalities of [`Idefics2Ima...

[View in documentation](processing_idefics2.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...ls import BatchFeature from ...image_utils import ImageInput, is_valid_image, load_image from ...processing_ut...

[View in documentation](processing_idefics2.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 1

Context: ...nctionalities of [`Idefics2ImageProcessor`] and [`LlamaTokenizerFast`]. See     the docstring of [`~IdeficsProcessor._...

[View in documentation](processing_idefics2.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of...

[View in documentation](processing_idefics2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...CKING:     from ...tokenization_utils_base import PreTokenizedInput   logger = logging.get_logger(__name__)   def is_...

[View in documentation](processing_idefics2.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...rocessor is a required input.         tokenizer (`PreTrainedTokenizerBase`, *optional*):             An instance of [`PreTr...

[View in documentation](processing_idefics2.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...l return tensors of a particular framework. See [`PreTrainedTokenizerFast.__call__`] for more                 information. ...

[View in documentation](processing_idefics2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ... load_image from ...processing_utils import (     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokeni...

[View in documentation](processing_idefics2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ocessing_utils import (     ProcessingKwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_idefics2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. If is of type `list[Image...

[View in documentation](processing_idefics2.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...om itertools import accumulate from typing import TYPE_CHECKING, Optional, Union  from ...feature_extraction_util...

[View in documentation](processing_idefics2.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ..._image>`.             return_tensors (`Union[str, TensorType]`, *optional*):                 If set, will retu...

[View in documentation](processing_idefics2.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...rom ...tokenization_utils_base import AddedToken, TextInput from ...utils import logging   if TYPE_CHECKING: ...

[View in documentation](processing_idefics2.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ext is None and images is None:             raise ValueError("You must provide either `text` or `images`.")   ...

[View in documentation](processing_idefics2.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...t`]. See     the docstring of [`~IdeficsProcessor.__call__`] and [`~IdeficsProcessor.decode`] for more infor...

[View in documentation](processing_idefics2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self, image_processor, tokenizer=None, i...

[View in documentation](processing_idefics2.py_docs.md)

### `_extract_images_from_prompts`

Occurrences: 1

Context: ... tokenizer, chat_template=chat_template)      def _extract_images_from_prompts(self, prompts):         prompt_images = []       ...

[View in documentation](processing_idefics2.py_docs.md)

### `accumulate`

Occurrences: 2

Context: ...or class for IDEFICS2. """  from itertools import accumulate from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](processing_idefics2.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_idefics2.py_docs.md)

### `additional_special_tokens`

Occurrences: 2

Context: ...ecial=True).content             tokens_to_add = {"additional_special_tokens": [self.fake_image_token, self.image_token]}     ...

[View in documentation](processing_idefics2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ds         >>> input_tokens = processor.tokenizer.batch_decode(input_ids)         >>> print(input_tokens)       ...

[View in documentation](processing_idefics2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...mpler_n_latents value for the model used.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_idefics2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..._add)             self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         else:             self....

[View in documentation](processing_idefics2.py_docs.md)

### `cumsum_images_in_text`

Occurrences: 3

Context: ...e images to match the prompts                     cumsum_images_in_text = [0] + list(accumulate(n_images_in_text))       ...

[View in documentation](processing_idefics2.py_docs.md)

### `do_image_splitting`

Occurrences: 2

Context: ..._seq_len=2)         >>> processor.image_processor.do_image_splitting = False  # Force as False to simplify the example...

[View in documentation](processing_idefics2.py_docs.md)

### `end_of_utterance`

Occurrences: 1

Context: ...       self.end_of_utterance_token = AddedToken("<end_of_utterance>", normalized=False, special=True)         tokeni...

[View in documentation](processing_idefics2.py_docs.md)

### `end_of_utterance_token`

Occurrences: 2

Context: ...token_id = tokenizer.image_token_id          self.end_of_utterance_token = AddedToken("<end_of_utterance>", normalized=Fal...

[View in documentation](processing_idefics2.py_docs.md)

### `fake_image_token`

Occurrences: 10

Context: ...sattr(tokenizer, "image_token"):             self.fake_image_token = AddedToken("<fake_token_around_image>", normali...

[View in documentation](processing_idefics2.py_docs.md)

### `fake_token_around_image`

Occurrences: 7

Context: ...             self.fake_image_token = AddedToken("<fake_token_around_image>", normalized=False, special=True).content       ...

[View in documentation](processing_idefics2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ng import TYPE_CHECKING, Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_idefics2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._image          >>> processor = Idefics2Processor.from_pretrained("HuggingFaceM4/idefics2-8b", image_seq_len=2)    ...

[View in documentation](processing_idefics2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._base import PreTokenizedInput   logger = logging.get_logger(__name__)   def is_url(val) -> bool:     return i...

[View in documentation](processing_idefics2.py_docs.md)

### `image_boundary_token`

Occurrences: 1

Context: ...se:             self.fake_image_token = tokenizer.image_boundary_token             self.image_token = tokenizer.image_to...

[View in documentation](processing_idefics2.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ...r im in sample] for sample in images]             image_inputs = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_idefics2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor (`Idefics2ImageProcessor`):             An instan...

[View in documentation](processing_idefics2.py_docs.md)

### `image_seq_len`

Occurrences: 8

Context: ...model. The tokenizer is a required input.         image_seq_len (`int`, *optional*, defaults to 64):             ...

[View in documentation](processing_idefics2.py_docs.md)

### `image_str`

Occurrences: 4

Context: ...       image_token = self.image_token             image_str = f"{fake_image_token}{image_token * self.image_s...

[View in documentation](processing_idefics2.py_docs.md)

### `image_token`

Occurrences: 13

Context: ...*kwargs     ):         if not hasattr(tokenizer, "image_token"):             self.fake_image_token = AddedToken...

[View in documentation](processing_idefics2.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...dd_special_tokens(tokens_to_add)             self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_idefics2.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_image, load_image fro...

[View in documentation](processing_idefics2.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])             inputs.update(image_inputs)       ...

[View in documentation](processing_idefics2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         return_t...

[View in documentation](processing_idefics2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...t, return_tensors="pt", padding=True)         >>> input_ids = outputs.input_ids         >>> input_tokens = pr...

[View in documentation](processing_idefics2.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...    >>> input_ids = outputs.input_ids         >>> input_tokens = processor.tokenizer.batch_decode(input_ids)    ...

[View in documentation](processing_idefics2.py_docs.md)

### `is_image_or_image_url`

Occurrences: 4

Context: ...stance(val, str) and val.startswith("http")   def is_image_or_image_url(elem):     return is_url(elem) or is_valid_image(...

[View in documentation](processing_idefics2.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ... True,             "padding": False,             "is_split_into_words": False,         },     }   class Idefics2Process...

[View in documentation](processing_idefics2.py_docs.md)

### `is_url`

Occurrences: 3

Context: ...put   logger = logging.get_logger(__name__)   def is_url(val) -> bool:     return isinstance(val, str) and...

[View in documentation](processing_idefics2.py_docs.md)

### `is_valid_image`

Occurrences: 3

Context: ...tchFeature from ...image_utils import ImageInput, is_valid_image, load_image from ...processing_utils import (    ...

[View in documentation](processing_idefics2.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...ense. """ Processor class for IDEFICS2. """  from itertools import accumulate from typing import TYPE_CHECKIN...

[View in documentation](processing_idefics2.py_docs.md)

### `load_image`

Occurrences: 6

Context: ......image_utils import ImageInput, is_valid_image, load_image from ...processing_utils import (     ProcessingK...

[View in documentation](processing_idefics2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...import AddedToken, TextInput from ...utils import logging   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](processing_idefics2.py_docs.md)

### `n_images_in_images`

Occurrences: 3

Context: ...f list of images."                 )              n_images_in_images = [len(sample) for sample in images]             ...

[View in documentation](processing_idefics2.py_docs.md)

### `n_images_in_text`

Occurrences: 8

Context: ...ext_kwargs"].pop("return_tensors", None)          n_images_in_text = []         inputs = {}          if text is not ...

[View in documentation](processing_idefics2.py_docs.md)

### `output_kwargs`

Occurrences: 4

Context: ...ust provide either `text` or `images`.")          output_kwargs = self._merge_kwargs(             Idefics2Process...

[View in documentation](processing_idefics2.py_docs.md)

### `perceiver_config`

Occurrences: 1

Context: ...ge tokens and should match the             config.perceiver_config.resampler_n_latents value for the model used.    ...

[View in documentation](processing_idefics2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rt ImageInput, is_valid_image, load_image from ...processing_utils import (     ProcessingKwargs,     ProcessorMixin...

[View in documentation](processing_idefics2.py_docs.md)

### `prompt_images`

Occurrences: 3

Context: ...tract_images_from_prompts(self, prompts):         prompt_images = []         for prompt in prompts:             i...

[View in documentation](processing_idefics2.py_docs.md)

### `prompt_strings`

Occurrences: 4

Context: ...           image_str = image_str * 5              prompt_strings = []             for sample in text:             ...

[View in documentation](processing_idefics2.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> from transformers import Idefics2Proc...

[View in documentation](processing_idefics2.py_docs.md)

### `resampler_n_latents`

Occurrences: 1

Context: ...uld match the             config.perceiver_config.resampler_n_latents value for the model used.         chat_template (...

[View in documentation](processing_idefics2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...>>> outputs = processor(images=images, text=text, return_tensors="pt", padding=True)         >>> input_ids = outpu...

[View in documentation](processing_idefics2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...mage_inputs)          return BatchFeature(inputs, tensor_type=return_tensors)   __all__ = ["Idefics2Processor"]...

[View in documentation](processing_idefics2.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ...       prompt_strings.append(sample)              text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_idefics2.py_docs.md)

### `text_kwargs`

Occurrences: 3

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_idefics2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...Kwargs,     ProcessorMixin,     Unpack, ) from ...tokenization_utils_base import AddedToken, TextInput from ...utils import...

[View in documentation](processing_idefics2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             Idefics2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_idefics2.py_docs.md)

### `tokens_to_add`

Occurrences: 2

Context: ...rmalized=False, special=True).content             tokens_to_add = {"additional_special_tokens": [self.fake_image_...

[View in documentation](processing_idefics2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...thon         >>> import requests         >>> from transformers import Idefics2Processor         >>> from transfo...

[View in documentation](processing_idefics2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...formers import Idefics2Processor         >>> from transformers.image_utils import load_image          >>> processor = Idefic...

[View in documentation](processing_idefics2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...FICS2. """  from itertools import accumulate from typing import TYPE_CHECKING, Optional, Union  from ...fe...

[View in documentation](processing_idefics2.py_docs.md)

