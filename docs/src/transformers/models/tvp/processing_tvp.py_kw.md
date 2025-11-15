# Keywords: processing_tvp.py

**File**: `src/transformers/models/tvp/processing_tvp.py`
**Keywords extracted**: 19

---

## Keyword Index

### `BertTokenizerFast`

Occurrences: 2

Context: ...he functionalities of [`TvpImageProcessor`] and [`BertTokenizerFast`]. See the     [`~TvpProcessor.__call__`] and [`~...

[View in documentation](processing_tvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2023 The Intel AIA Team Authors, and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_tvp.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ass for TVP. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class TvpProcessorKwargs(Proces...

[View in documentation](processing_tvp.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class TvpProcessorKwargs(ProcessingKwargs, tota...

[View in documentation](processing_tvp.py_docs.md)

### `TvpForVideoGrounding`

Occurrences: 1

Context: ...ch.Tensor`):                 The logits output of TvpForVideoGrounding.             video_durations (`float`):          ...

[View in documentation](processing_tvp.py_docs.md)

### `TvpImageProcessor`

Occurrences: 2

Context: ...vpProcessor`] offers all the functionalities of [`TvpImageProcessor`] and [`BertTokenizerFast`]. See the     [`~TvpPr...

[View in documentation](processing_tvp.py_docs.md)

### `TvpProcessor`

Occurrences: 5

Context: ..._token_type_ids": False,         },     }   class TvpProcessor(ProcessorMixin):     r"""     Constructs an TVP p...

[View in documentation](processing_tvp.py_docs.md)

### `TvpProcessorKwargs`

Occurrences: 1

Context: ...s import ProcessingKwargs, ProcessorMixin   class TvpProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_tvp.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_tvp.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor ([`TvpImageProcessor`], *optional*):             ...

[View in documentation](processing_tvp.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      "truncation": True,             "padding": "max_length",             "pad_to_max_length": True,         ...

[View in documentation](processing_tvp.py_docs.md)

### `pad_to_max_length`

Occurrences: 1

Context: ...            "padding": "max_length",             "pad_to_max_length": True,             "return_token_type_ids": Fals...

[View in documentation](processing_tvp.py_docs.md)

### `post_process_video_grounding`

Occurrences: 1

Context: ...  self.video_processor = image_processor      def post_process_video_grounding(self, logits, video_durations):         """      ...

[View in documentation](processing_tvp.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...icense. """ Processor class for TVP. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class T...

[View in documentation](processing_tvp.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...          "pad_to_max_length": True,             "return_token_type_ids": False,         },     }   class TvpProcessor(Pr...

[View in documentation](processing_tvp.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "truncation": True,             "...

[View in documentation](processing_tvp.py_docs.md)

### `video_durations`

Occurrences: 4

Context: ...   def post_process_video_grounding(self, logits, video_durations):         """         Compute the time of the vid...

[View in documentation](processing_tvp.py_docs.md)

### `video_processor`

Occurrences: 1

Context: ...__init__(image_processor, tokenizer)         self.video_processor = image_processor      def post_process_video_gro...

[View in documentation](processing_tvp.py_docs.md)

