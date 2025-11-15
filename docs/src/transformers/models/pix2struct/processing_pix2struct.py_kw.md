# Keywords: processing_pix2struct.py

**File**: `src/transformers/models/pix2struct/processing_pix2struct.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_pix2struct.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...rt Union  from ...feature_extraction_utils import BatchFeature from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_pix2struct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_pix2struct.py_docs.md)

### `Pix2StructProcessor`

Occurrences: 5

Context: ...}   logger = logging.get_logger(__name__)   class Pix2StructProcessor(ProcessorMixin):     r"""     Constructs a PIX2ST...

[View in documentation](processing_pix2struct.py_docs.md)

### `Pix2StructProcessorKwargs`

Occurrences: 3

Context: ...t, TextInput from ...utils import logging   class Pix2StructProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_pix2struct.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import logging   class P...

[View in documentation](processing_pix2struct.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_pix2struct.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ba...

[View in documentation](processing_pix2struct.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...ils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import logging   class Pix2StructPr...

[View in documentation](processing_pix2struct.py_docs.md)

### `Union`

Occurrences: 4

Context: ...sor class for Pix2Struct. """  from typing import Union  from ...feature_extraction_utils import BatchFea...

[View in documentation](processing_pix2struct.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You have to specify either images or text.")    ...

[View in documentation](processing_pix2struct.py_docs.md)

### `__call__`

Occurrences: 3

Context: .... See     the docstring of [`~Pix2StructProcessor.__call__`] and [`~Pix2StructProcessor.decode`] for more in...

[View in documentation](processing_pix2struct.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer):         tokeni...

[View in documentation](processing_pix2struct.py_docs.md)

### `add_special_tokens`

Occurrences: 9

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_pix2struct.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ... **output_kwargs["text_kwargs"])              if "attention_mask" in text_encoding:                 text_encoding[...

[View in documentation](processing_pix2struct.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ... in text_encoding:                 text_encoding["decoder_attention_mask"] = text_encoding.pop("attention_mask")          ...

[View in documentation](processing_pix2struct.py_docs.md)

### `decoder_ids`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         decoder_ids = ["decoder_attention_mask", "decoder_input_ids"]...

[View in documentation](processing_pix2struct.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ... in text_encoding:                 text_encoding["decoder_input_ids"] = text_encoding.pop("input_ids")         else: ...

[View in documentation](processing_pix2struct.py_docs.md)

### `encoding_image_processor`

Occurrences: 4

Context: ...s_vqa:             # add pixel_values             encoding_image_processor = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_pix2struct.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ix2Struct. """  from typing import Union  from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_pix2struct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tches": 2048,         },     }   logger = logging.get_logger(__name__)   class Pix2StructProcessor(ProcessorMi...

[View in documentation](processing_pix2struct.py_docs.md)

### `header_text`

Occurrences: 1

Context: ...       output_kwargs["images_kwargs"].setdefault("header_text", text)             encoding_image_processor = se...

[View in documentation](processing_pix2struct.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...decode`] for more information.      Args:         image_processor (`Pix2StructImageProcessor`):             An inst...

[View in documentation](processing_pix2struct.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_pix2struct.py_docs.md)

### `images_kwargs`

Occurrences: 4

Context: ...             "verbose": True,         },         "images_kwargs": {             "max_patches": 2048,         },  ...

[View in documentation](processing_pix2struct.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         add_spec...

[View in documentation](processing_pix2struct.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...xt_encoding.pop("attention_mask")             if "input_ids" in text_encoding:                 text_encoding[...

[View in documentation](processing_pix2struct.py_docs.md)

### `is_vqa`

Occurrences: 3

Context: ...   if images is None and not self.image_processor.is_vqa:             output_kwargs["text_kwargs"]["add_sp...

[View in documentation](processing_pix2struct.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   class Pix2StructProcessorKwargs(ProcessingKwarg...

[View in documentation](processing_pix2struct.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "max_patches": 2048,         },     }   logger = logging.get_l...

[View in documentation](processing_pix2struct.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...n encoding_image_processor      @property     def model_input_names(self):         image_processor_input_names = self...

[View in documentation](processing_pix2struct.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ...have to specify either images or text.")          output_kwargs = self._merge_kwargs(             Pix2StructProce...

[View in documentation](processing_pix2struct.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ot self.image_processor.is_vqa:             # add pixel_values             encoding_image_processor = self.image...

[View in documentation](processing_pix2struct.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_pix2struct.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...     "return_token_type_ids": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_pix2struct.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_pix2struct.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_pix2struct.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_pix2struct.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "return_length": False,     ...

[View in documentation](processing_pix2struct.py_docs.md)

### `text_encoding`

Occurrences: 12

Context: ...s is not None else True             )             text_encoding = self.tokenizer(text=text, **output_kwargs["text...

[View in documentation](processing_pix2struct.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_pix2struct.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInpu...

[View in documentation](processing_pix2struct.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...           Pix2StructProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_pix2struct.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """ Processor class for Pix2Struct. """  from typing import Union  from ...feature_extraction_utils im...

[View in documentation](processing_pix2struct.py_docs.md)

