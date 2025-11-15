# Keywords: processing_align.py

**File**: `src/transformers/models/align/processing_align.py`
**Keywords extracted**: 25

---

## Keyword Index

### `AlignProcessor`

Occurrences: 5

Context: ...       "max_length": 64,         },     }   class AlignProcessor(ProcessorMixin):     r"""     Constructs an ALIGN...

[View in documentation](processing_align.py_docs.md)

### `AlignProcessorKwargs`

Occurrences: 2

Context: ...s import ProcessingKwargs, ProcessorMixin   class AlignProcessorKwargs(ProcessingKwargs, total=False):     # see process...

[View in documentation](processing_align.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...ch wraps [`EfficientNetImageProcessor`] and     [`BertTokenizer`]/[`BertTokenizerFast`] into a single processor t...

[View in documentation](processing_align.py_docs.md)

### `BertTokenizerFast`

Occurrences: 2

Context: ...ntNetImageProcessor`] and     [`BertTokenizer`]/[`BertTokenizerFast`] into a single processor that inherits both the ...

[View in documentation](processing_align.py_docs.md)

### `EfficientNetImageProcessor`

Occurrences: 2

Context: ..."     Constructs an ALIGN processor which wraps [`EfficientNetImageProcessor`] and     [`BertTokenizer`]/[`BertTokenizerFast`]...

[View in documentation](processing_align.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_align.py_docs.md)

### `Image`

Occurrences: 2

Context: ...missions and # limitations under the License. """ Image/Text processor class for ALIGN """  from ...proce...

[View in documentation](processing_align.py_docs.md)

### `ProcessingKwargs`

Occurrences: 3

Context: ...ss for ALIGN """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class AlignProcessorKwargs(Proc...

[View in documentation](processing_align.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class AlignProcessorKwargs(ProcessingKwargs, to...

[View in documentation](processing_align.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._processor_kwargs = AlignProcessorKwargs      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_align.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...t_kwargs = {"padding": "do_not_pad"},             common_kwargs = {"return_tensors": "pt"},         )         ```...

[View in documentation](processing_align.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...=["What is that?"],             images_kwargs = {"crop_size": {"height": 224, "width": 224}},             tex...

[View in documentation](processing_align.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...h": 224}},             text_kwargs = {"padding": "do_not_pad"},             common_kwargs = {"return_tensors":...

[View in documentation](processing_align.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...in/align-base"         processor = AlignProcessor.from_pretrained(model_id)          processor(             images=...

[View in documentation](processing_align.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...: "pt"},         )         ```      Args:         image_processor ([`EfficientNetImageProcessor`]):             The...

[View in documentation](processing_align.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...,             text=["What is that?"],             images_kwargs = {"crop_size": {"height": 224, "width": 224}},  ...

[View in documentation](processing_align.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...         "text_kwargs": {             "padding": "max_length",             "max_length": 64,         },     } ...

[View in documentation](processing_align.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...gnProcessor         from PIL import Image         model_id = "kakaobrain/align-base"         processor = Ali...

[View in documentation](processing_align.py_docs.md)

### `processing_utils`

Occurrences: 2

Context: ...Image/Text processor class for ALIGN """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class A...

[View in documentation](processing_align.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ng": "do_not_pad"},             common_kwargs = {"return_tensors": "pt"},         )         ```      Args:        ...

[View in documentation](processing_align.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...cumentation for usage.     _defaults = {         "text_kwargs": {             "padding": "max_length",         ...

[View in documentation](processing_align.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...age example below.         ```python         from transformers import AlignProcessor         from PIL import Ima...

[View in documentation](processing_align.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: ... The tokenizer is a required input.      """      valid_processor_kwargs = AlignProcessorKwargs      def __init__(self, im...

[View in documentation](processing_align.py_docs.md)

### `your_pil_image`

Occurrences: 1

Context: ...(model_id)          processor(             images=your_pil_image,             text=["What is that?"],             ...

[View in documentation](processing_align.py_docs.md)

