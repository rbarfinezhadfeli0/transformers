# Keywords: processing_blip_2.py

**File**: `src/transformers/models/blip_2/processing_blip_2.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import AddedToken, BatchEncoding, PreTokenizedInput, TextInput from...

[View in documentation](processing_blip_2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...e functionalities of [`BlipImageProcessor`] and [`AutoTokenizer`]. See the docstring     of [`~BlipProcessor.__ca...

[View in documentation](processing_blip_2.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...rom ...tokenization_utils_base import AddedToken, BatchEncoding, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_blip_2.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_blip_2.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ... to prepare image(s) for the model, and         [`BertTokenizerFast.__call__`] to prepare text for the model.        ...

[View in documentation](processing_blip_2.py_docs.md)

### `Blip2Processor`

Occurrences: 2

Context: ...        "verbose": True,         },     }   class Blip2Processor(ProcessorMixin):     r"""     Constructs a BLIP-2...

[View in documentation](processing_blip_2.py_docs.md)

### `Blip2ProcessorKwargs`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class Blip2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_blip_2.py_docs.md)

### `BlipImageProcessor`

Occurrences: 4

Context: ...ipProcessor`] offers all the functionalities of [`BlipImageProcessor`] and [`AutoTokenizer`]. See the docstring     of...

[View in documentation](processing_blip_2.py_docs.md)

### `BlipProcessor`

Occurrences: 3

Context: ... OPT/T5 tokenizer into a single processor.      [`BlipProcessor`] offers all the functionalities of [`BlipImagePr...

[View in documentation](processing_blip_2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_blip_2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_blip_2.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_blip_2.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ocessor class for BLIP-2. """  from typing import Optional, Union  from ...image_processing_utils import Bat...

[View in documentation](processing_blip_2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 4

Context: ...tion_utils_base import AddedToken, BatchEncoding, PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_blip_2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...r (`AutoTokenizer`):             An instance of ['PreTrainedTokenizer`]. The tokenizer is a required input.         num...

[View in documentation](processing_blip_2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_blip_2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ad...

[View in documentation](processing_blip_2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_blip_2.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_blip_2.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...ort AddedToken, BatchEncoding, PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_blip_2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mages is None and text is None:             raise ValueError("You have to specify either images or text.")    ...

[View in documentation](processing_blip_2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...izer`]. See the docstring     of [`~BlipProcessor.__call__`] and [`~BlipProcessor.decode`] for more informat...

[View in documentation](processing_blip_2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ld be same as in model's config.     """      def __init__(self, image_processor, tokenizer, num_query_token...

[View in documentation](processing_blip_2.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_blip_2.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...alized=False, special=True)             tokenizer.add_tokens([self.image_token], special_tokens=True)         ...

[View in documentation](processing_blip_2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class Blip2ProcessorKwargs(Processing...

[View in documentation](processing_blip_2.py_docs.md)

### `image_encoding`

Occurrences: 2

Context: ...oding.         if images is not None:             image_encoding = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_blip_2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_blip_2.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor (`BlipImageProcessor`):             An instance o...

[View in documentation](processing_blip_2.py_docs.md)

### `image_text_encoding`

Occurrences: 2

Context: ...xt_kwargs"]["truncation"] = False                 image_text_encoding = self.tokenizer(image_tokens, **output_kwargs["t...

[View in documentation](processing_blip_2.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...pe_ids = False         if not hasattr(tokenizer, "image_token"):             self.image_token = AddedToken("<im...

[View in documentation](processing_blip_2.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ... prepended with special BOS token                 image_tokens = self.image_token.content * self.num_query_token...

[View in documentation](processing_blip_2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_blip_2.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...g = self.image_processor(images, **output_kwargs["images_kwargs"])             encoding.update(image_encoding)   ...

[View in documentation](processing_blip_2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          # BC fo...

[View in documentation](processing_blip_2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_blip_2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](processing_blip_2.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...text_kwargs"].pop("return_tensors", None)         max_length = output_kwargs["text_kwargs"].pop("max_length", ...

[View in documentation](processing_blip_2.py_docs.md)

### `num_query_tokens`

Occurrences: 7

Context: ...zer`]. The tokenizer is a required input.         num_query_tokens (`int`, *optional*):             Number of tokens...

[View in documentation](processing_blip_2.py_docs.md)

### `output_kwargs`

Occurrences: 10

Context: ... have to specify either images or text.")         output_kwargs = self._merge_kwargs(             Blip2ProcessorK...

[View in documentation](processing_blip_2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...encoding.update(text_encoding)          # Now add pixel_values encoding. If we also have text_encoding, update i...

[View in documentation](processing_blip_2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_blip_2.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...     "return_token_type_ids": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_blip_2.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_blip_2.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_blip_2.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_blip_2.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_blip_2.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "return_length": False,     ...

[View in documentation](processing_blip_2.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...         tokenizer.add_tokens([self.image_token], special_tokens=True)         else:             self.image_token ...

[View in documentation](processing_blip_2.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...num_query_tokens          encoding = BatchFeature(tensor_type=return_tensors)         if text is not None:     ...

[View in documentation](processing_blip_2.py_docs.md)

### `text_encoding`

Occurrences: 6

Context: ...t the beginning even before BOS token             text_encoding = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_blip_2.py_docs.md)

### `text_kwargs`

Occurrences: 9

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_blip_2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import AddedToken, BatchEncoding, PreTokenizedInp...

[View in documentation](processing_blip_2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             Blip2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_blip_2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """ Processor class for BLIP-2. """  from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_blip_2.py_docs.md)

