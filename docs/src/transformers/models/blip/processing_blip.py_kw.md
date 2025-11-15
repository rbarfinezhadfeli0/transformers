# Keywords: processing_blip.py

**File**: `src/transformers/models/blip/processing_blip.py`
**Keywords extracted**: 46

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput   class BlipProcess...

[View in documentation](processing_blip.py_docs.md)

### `BertTokenizerFast`

Occurrences: 4

Context: ...e functionalities of [`BlipImageProcessor`] and [`BertTokenizerFast`]. See the     docstring of [`~BlipProcessor.__ca...

[View in documentation](processing_blip.py_docs.md)

### `BlipImageProcessor`

Occurrences: 4

Context: ...ipProcessor`] offers all the functionalities of [`BlipImageProcessor`] and [`BertTokenizerFast`]. See the     docstrin...

[View in documentation](processing_blip.py_docs.md)

### `BlipProcessor`

Occurrences: 5

Context: ...        "verbose": True,         },     }   class BlipProcessor(ProcessorMixin):     r"""     Constructs a BLIP p...

[View in documentation](processing_blip.py_docs.md)

### `BlipProcessorKwargs`

Occurrences: 3

Context: ...tchEncoding, PreTokenizedInput, TextInput   class BlipProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_blip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_blip.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...mport Optional, Union  from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_blip.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_blip.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...Processor class for Blip. """  from typing import Optional, Union  from ...image_utils import ImageInput fro...

[View in documentation](processing_blip.py_docs.md)

### `PreTokenizedInput`

Occurrences: 4

Context: ... ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput   class BlipProcessorKwargs(Processing...

[View in documentation](processing_blip.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_blip.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ba...

[View in documentation](processing_blip.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_blip.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_blip.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...ils_base import BatchEncoding, PreTokenizedInput, TextInput   class BlipProcessorKwargs(ProcessingKwargs, tot...

[View in documentation](processing_blip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You have to specify either images or text.")    ...

[View in documentation](processing_blip.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...Fast`]. See the     docstring of [`~BlipProcessor.__call__`] and [`~BlipProcessor.decode`] for more informat...

[View in documentation](processing_blip.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer, **kwargs):     ...

[View in documentation](processing_blip.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_blip.py_docs.md)

### `encoding_image_processor`

Occurrences: 3

Context: ...rgs"])         if images is not None:             encoding_image_processor = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_blip.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor (`BlipImageProcessor`):             An instance o...

[View in documentation](processing_blip.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_blip.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_blip.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...r = self.image_processor(images, **output_kwargs["images_kwargs"])              if text_encoding is not None:    ...

[View in documentation](processing_blip.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if text ...

[View in documentation](processing_blip.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_blip.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...      return text_encoding      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_blip.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ...        # else, return the text encoding.         output_kwargs = self._merge_kwargs(             BlipProcessorKw...

[View in documentation](processing_blip.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...t.")          text_encoding = None          # add pixel_values encoding. If we also have text_encoding, update i...

[View in documentation](processing_blip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...on  from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_blip.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...     "return_token_type_ids": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_blip.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_blip.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_blip.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_blip.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_blip.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "return_length": False,     ...

[View in documentation](processing_blip.py_docs.md)

### `text_encoding`

Occurrences: 6

Context: ...have to specify either images or text.")          text_encoding = None          # add pixel_values encoding. If w...

[View in documentation](processing_blip.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_blip.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ame for name in tokenizer_input_names if name != "token_type_ids"]         return tokenizer_input_names + image_pr...

[View in documentation](processing_blip.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInpu...

[View in documentation](processing_blip.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             BlipProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_blip.py_docs.md)

### `tokenizer_input_names`

Occurrences: 4

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_blip.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """ Processor class for Blip. """  from typing import Optional, Union  from ...image_utils impor...

[View in documentation](processing_blip.py_docs.md)

