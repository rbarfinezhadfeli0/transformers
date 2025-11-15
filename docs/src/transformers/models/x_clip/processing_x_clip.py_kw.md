# Keywords: processing_x_clip.py

**File**: `src/transformers/models/x_clip/processing_x_clip.py`
**Keywords extracted**: 8

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_x_clip.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ss for XCLIP """  from ...processing_utils import ProcessorMixin   class XCLIPProcessor(ProcessorMixin):     r""" ...

[View in documentation](processing_x_clip.py_docs.md)

### `XCLIPProcessor`

Occurrences: 5

Context: ......processing_utils import ProcessorMixin   class XCLIPProcessor(ProcessorMixin):     r"""     Constructs an X-CLI...

[View in documentation](processing_x_clip.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_x_clip.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor ([`CLIPImageProcessor`], *optional*):            ...

[View in documentation](processing_x_clip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...Image/Text processor class for XCLIP """  from ...processing_utils import ProcessorMixin   class XCLIPProcessor(Proc...

[View in documentation](processing_x_clip.py_docs.md)

### `video_processor`

Occurrences: 1

Context: ...__init__(image_processor, tokenizer)         self.video_processor = self.image_processor   __all__ = ["XCLIPProcess...

[View in documentation](processing_x_clip.py_docs.md)

