# Keywords: processing_bridgetower.py

**File**: `src/transformers/models/bridgetower/processing_bridgetower.py`
**Keywords extracted**: 22

---

## Keyword Index

### `BridgeTower`

Occurrences: 3

Context: ...ations under the License. """ Processor class for BridgeTower. """  from ...processing_utils import ProcessingK...

[View in documentation](processing_bridgetower.py_docs.md)

### `BridgeTowerImageProcessor`

Occurrences: 3

Context: ...erProcessor`] offers all the functionalities of [`BridgeTowerImageProcessor`] and     [`RobertaTokenizerFast`]. See the docst...

[View in documentation](processing_bridgetower.py_docs.md)

### `BridgeTowerProcessor`

Occurrences: 5

Context: ... "do_center_crop": True,         },     }   class BridgeTowerProcessor(ProcessorMixin):     r"""     Constructs a Bridge...

[View in documentation](processing_bridgetower.py_docs.md)

### `BridgeTowerProcessorKwargs`

Occurrences: 2

Context: ...s import ProcessingKwargs, ProcessorMixin   class BridgeTowerProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_bridgetower.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Authors, The Microsoft Research Team Authors and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_bridgetower.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...BridgeTower. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class BridgeTowerProcessorKwarg...

[View in documentation](processing_bridgetower.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class BridgeTowerProcessorKwargs(ProcessingKwar...

[View in documentation](processing_bridgetower.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 3

Context: ...lities of [`BridgeTowerImageProcessor`] and     [`RobertaTokenizerFast`]. See the docstring of [`~BridgeTowerProcessor._...

[View in documentation](processing_bridgetower.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ssor_kwargs = BridgeTowerProcessorKwargs      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_bridgetower.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_bridgetower.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ... {             "do_normalize": True,             "do_center_crop": True,         },     }   class BridgeTowerProce...

[View in documentation](processing_bridgetower.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "do_normalize": True,             "do_center_crop": True,      ...

[View in documentation](processing_bridgetower.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...decode`] for more information.      Args:         image_processor (`BridgeTowerImageProcessor`):             An ins...

[View in documentation](processing_bridgetower.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...             "verbose": True,         },         "images_kwargs": {             "do_normalize": True,            ...

[View in documentation](processing_bridgetower.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...""" Processor class for BridgeTower. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class B...

[View in documentation](processing_bridgetower.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_bridgetower.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_length": False,     ...

[View in documentation](processing_bridgetower.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_bridgetower.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_bridgetower.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_bridgetower.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: .... The tokenizer is a required input.     """      valid_processor_kwargs = BridgeTowerProcessorKwargs      def __init__(se...

[View in documentation](processing_bridgetower.py_docs.md)

