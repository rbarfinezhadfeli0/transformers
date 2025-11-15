# Keywords: processing_udop.py

**File**: `src/transformers/models/udop/processing_udop.py`
**Keywords extracted**: 61

---

## Keyword Index

### `BatchFeature`

Occurrences: 2

Context: ...rt logging  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_udop.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_udop.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_udop.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...Processor class for UDOP. """  from typing import Optional, Union  from transformers import logging  from .....

[View in documentation](processing_udop.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   logger = logging.get_logger(__name__...

[View in documentation](processing_udop.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_udop.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_ba...

[View in documentation](processing_udop.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   logger = logging.get_logger(__name__)   class U...

[View in documentation](processing_udop.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...ng_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_udop.py_docs.md)

### `UdopImageProcessor`

Occurrences: 3

Context: ...method first forwards the `images` argument to [`~UdopImageProcessor.__call__`]. In case         [`UdopImageProcessor`...

[View in documentation](processing_udop.py_docs.md)

### `UdopProcessor`

Occurrences: 3

Context: ...        "verbose": True,         },     }   class UdopProcessor(ProcessorMixin):     r"""     Constructs a UDOP p...

[View in documentation](processing_udop.py_docs.md)

### `UdopProcessorKwargs`

Occurrences: 3

Context: ...[list[list[int]], list[list[list[int]]]]]   class UdopProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_udop.py_docs.md)

### `UdopTextKwargs`

Occurrences: 2

Context: ...t   logger = logging.get_logger(__name__)   class UdopTextKwargs(TextKwargs, total=False):     word_labels: Option...

[View in documentation](processing_udop.py_docs.md)

### `UdopTokenizer`

Occurrences: 5

Context: ...ized bounding boxes. These are then provided to [`UdopTokenizer`] or [`UdopTokenizerFast`],     which turns the w...

[View in documentation](processing_udop.py_docs.md)

### `UdopTokenizerFast`

Occurrences: 3

Context: ...These are then provided to [`UdopTokenizer`] or [`UdopTokenizerFast`],     which turns the words and bounding boxes i...

[View in documentation](processing_udop.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ly_ocr and (boxes is not None):             raise ValueError(                 "You cannot provide bounding box...

[View in documentation](processing_udop.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...r().__init__(image_processor, tokenizer)      def __call__(         self,         images: Optional[ImageInpu...

[View in documentation](processing_udop.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_udop.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_udop.py_docs.md)

### `apply_ocr`

Occurrences: 7

Context: ...     [`UdopImageProcessor`] was initialized with `apply_ocr` set to `True`, it passes the obtained words and ...

[View in documentation](processing_udop.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...and bounding boxes into token-level `input_ids`, `attention_mask`, `token_type_ids`, `bbox`.     Optionally, one c...

[View in documentation](processing_udop.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...args"]["text_pair"] = features_words              encoded_inputs = self.tokenizer(                 text=text if te...

[View in documentation](processing_udop.py_docs.md)

### `features_boxes`

Occurrences: 2

Context: ...s_words = features.pop("words", None)             features_boxes = features.pop("boxes", None)              output...

[View in documentation](processing_udop.py_docs.md)

### `features_words`

Occurrences: 3

Context: ...es, **output_kwargs["images_kwargs"])             features_words = features.pop("words", None)             feature...

[View in documentation](processing_udop.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t PreTokenizedInput, TextInput   logger = logging.get_logger(__name__)   class UdopTextKwargs(TextKwargs, tota...

[View in documentation](processing_udop.py_docs.md)

### `get_overflowing_images`

Occurrences: 3

Context: ...:                 features["pixel_values"] = self.get_overflowing_images(                     features["pixel_values"], en...

[View in documentation](processing_udop.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... Union  from transformers import logging  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_udop.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...s for language modeling tasks.      Args:         image_processor (`LayoutLMv3ImageProcessor`):             An inst...

[View in documentation](processing_udop.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_udop.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_udop.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             features_words = features.pop("wor...

[View in documentation](processing_udop.py_docs.md)

### `images_with_overflow`

Occurrences: 5

Context: ...mple is mapped to its corresponding image         images_with_overflow = []         for sample_idx in overflow_to_sample...

[View in documentation](processing_udop.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          boxes =...

[View in documentation](processing_udop.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...ns the words and bounding boxes into token-level `input_ids`, `attention_mask`, `token_type_ids`, `bbox`.    ...

[View in documentation](processing_udop.py_docs.md)

### `logging`

Occurrences: 2

Context: ... import Optional, Union  from transformers import logging  from ...image_processing_utils import BatchFeatu...

[View in documentation](processing_udop.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...eturn images_with_overflow      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_udop.py_docs.md)

### `output_kwargs`

Occurrences: 16

Context: ...ation.         """         # verify input         output_kwargs = self._merge_kwargs(             UdopProcessorKw...

[View in documentation](processing_udop.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 6

Context: ...        features["pixel_values"], encoded_inputs["overflow_to_sample_mapping"]                 )             features.update(e...

[View in documentation](processing_udop.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...s the output,         together with the prepared `pixel_values`. In case [`UdopImageProcessor`] was initialized ...

[View in documentation](processing_udop.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwar...

[View in documentation](processing_udop.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_udop.py_docs.md)

### `return_offsets_mapping`

Occurrences: 4

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_length": False,     ...

[View in documentation](processing_udop.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 5

Context: ...on": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_udop.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_udop.py_docs.md)

### `sample_idx`

Occurrences: 2

Context: ...age         images_with_overflow = []         for sample_idx in overflow_to_sample_mapping:             images...

[View in documentation](processing_udop.py_docs.md)

### `text_kwargs`

Occurrences: 16

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: UdopTextKwargs     _defaults = {         "text_k...

[View in documentation](processing_udop.py_docs.md)

### `text_pair`

Occurrences: 7

Context: ...        to `False`, it passes the words (`text`/``text_pair`) and `boxes` specified by the user along with th...

[View in documentation](processing_udop.py_docs.md)

### `text_pair_target`

Occurrences: 3

Context: ...ally, it also supports passing `text_target` and `text_pair_target` to the tokenizer, which can be used to     prepa...

[View in documentation](processing_udop.py_docs.md)

### `text_target`

Occurrences: 6

Context: ...RD).      Additionally, it also supports passing `text_target` and `text_pair_target` to the tokenizer, which c...

[View in documentation](processing_udop.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ... into token-level `input_ids`, `attention_mask`, `token_type_ids`, `bbox`.     Optionally, one can provide integer...

[View in documentation](processing_udop.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   logger = lo...

[View in documentation](processing_udop.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             UdopProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_udop.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_udop.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...OP. """  from typing import Optional, Union  from transformers import logging  from ...image_processing_utils im...

[View in documentation](processing_udop.py_docs.md)

### `transformers.models.layoutlmv3.processing_layoutlmv3.LayoutLMv3Processor.get_overflowing_images`

Occurrences: 1

Context: ...)              return features      # Copied from transformers.models.layoutlmv3.processing_layoutlmv3.LayoutLMv3Processor.get_overflowing_images     def get_overflowing_images(self, images, over...

[View in documentation](processing_udop.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """ Processor class for UDOP. """  from typing import Optional, Union  from transformers import ...

[View in documentation](processing_udop.py_docs.md)

### `word_labels`

Occurrences: 7

Context: ...lass UdopTextKwargs(TextKwargs, total=False):     word_labels: Optional[Union[list[int], list[list[int]]]]     ...

[View in documentation](processing_udop.py_docs.md)

