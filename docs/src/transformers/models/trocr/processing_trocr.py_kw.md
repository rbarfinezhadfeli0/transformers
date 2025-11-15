# Keywords: processing_trocr.py

**File**: `src/transformers/models/trocr/processing_trocr.py`
**Keywords extracted**: 34

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...l mode, this method forwards all its arguments to AutoImageProcessor's         [`~AutoImageProcessor.__call__`] and re...

[View in documentation](processing_trocr.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_trocr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_trocr.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_trocr.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...rocessor class for TrOCR. """  from typing import Optional, Union  from ...image_processing_utils import Bat...

[View in documentation](processing_trocr.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class TrOCRProcessorKwargs(Processin...

[View in documentation](processing_trocr.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_trocr.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_trocr.py_docs.md)

### `RobertaTokenizer`

Occurrences: 3

Context: ...iTImageProcessor`/`DeiTImageProcessor`] and     [`RobertaTokenizer`/`XLMRobertaTokenizer`]. See the [`~TrOCRProcesso...

[View in documentation](processing_trocr.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class TrOCRProcessorKwargs(ProcessingKwargs, to...

[View in documentation](processing_trocr.py_docs.md)

### `TrOCRProcessor`

Occurrences: 6

Context: ...gKwargs, total=False):     _defaults = {}   class TrOCRProcessor(ProcessorMixin):     r"""     Constructs a TrOCR ...

[View in documentation](processing_trocr.py_docs.md)

### `TrOCRProcessorKwargs`

Occurrences: 3

Context: ..._base import PreTokenizedInput, TextInput   class TrOCRProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_trocr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You need to specify either an `images` or `text`...

[View in documentation](processing_trocr.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...`XLMRobertaTokenizer`]. See the [`~TrOCRProcessor.__call__`] and [`~TrOCRProcessor.decode`] for     more inf...

[View in documentation](processing_trocr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_trocr.py_docs.md)

### `as_target_processor`

Occurrences: 1

Context: ... If used in the context         [`~TrOCRProcessor.as_target_processor`] this method forwards all its arguments to TrOCR...

[View in documentation](processing_trocr.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_trocr.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...de`] for     more information.      Args:         image_processor ([`ViTImageProcessor`/`DeiTImageProcessor`], *opt...

[View in documentation](processing_trocr.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_trocr.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_trocr.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])         if text is not None:             encod...

[View in documentation](processing_trocr.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if imag...

[View in documentation](processing_trocr.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      @property     de...

[View in documentation](processing_trocr.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...             return inputs      @property     def model_input_names(self):         image_processor_input_names = self...

[View in documentation](processing_trocr.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ...n `images` or `text` input to process.")          output_kwargs = self._merge_kwargs(             TrOCRProcessorK...

[View in documentation](processing_trocr.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_trocr.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...encodings = self.tokenizer(text, **output_kwargs["text_kwargs"])          if text is None:             return i...

[View in documentation](processing_trocr.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class TrOCR...

[View in documentation](processing_trocr.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             TrOCRProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_trocr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """ Processor class for TrOCR. """  from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_trocr.py_docs.md)

