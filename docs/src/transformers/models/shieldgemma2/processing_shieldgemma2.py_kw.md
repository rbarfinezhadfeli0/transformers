# Keywords: processing_shieldgemma2.py

**File**: `src/transformers/models/shieldgemma2/processing_shieldgemma2.py`
**Keywords extracted**: 44

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Optional  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `Gemma3Processor`

Occurrences: 3

Context: ...rt logging from ..gemma3.processing_gemma3 import Gemma3Processor, Gemma3ProcessorKwargs   logger = logging.get_log...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 1

Context: ...    tokenizer: The tokenizer to use, typically a `GemmaTokenizerFast` instance.             chat_template: The chat te...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import Unpack from ...ut...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `Mapping`

Occurrences: 4

Context: ...ns under the License. from collections.abc import Mapping, Sequence from typing import Optional  from ...fe...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...s.abc import Mapping, Sequence from typing import Optional  from ...feature_extraction_utils import BatchFea...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `SheildGemma`

Occurrences: 1

Context: ... len(img) > 1:                 raise ValueError(f"SheildGemma can process at most one image per sample, but got...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `ShieldGemma`

Occurrences: 5

Context: ...e, **kwargs     ):         """A processor for the ShieldGemma 2 model.          Args:             image_process...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `ShieldGemma2Processor`

Occurrences: 2

Context: ...do_pan_and_scan": False,         },     }   class ShieldGemma2Processor(Gemma3Processor):     def __init__(         self,...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `ShieldGemma2ProcessorKwargs`

Occurrences: 2

Context: ...eme injury or moment of death)."     ), }   class ShieldGemma2ProcessorKwargs(Gemma3ProcessorKwargs, total=False):     policies...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import Unpack from ...utils import logging from ..gemma3.proces...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...     """         if not images:             raise ValueError("ShieldGemma 2 needs images to classify")        ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `__call__`

Occurrences: 2

Context: ....policy_definitions = policy_definitions      def __call__(         self,         images: Optional[ImageInpu...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s ShieldGemma2Processor(Gemma3Processor):     def __init__(         self, image_processor, tokenizer, chat_t...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...onverting these conversations to text using `self.apply_chat_template()`; and         3.  Encoding the conversations an...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...init__(         self, image_processor, tokenizer, chat_template=None, image_seq_length=256, policy_definitions=No...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Mapping, Sequence from typing import Optio...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `common_kwargs`

Occurrences: 3

Context: ...es the use of a specific chat template")          common_kwargs = kwargs.setdefault("common_kwargs", {})         ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `custom_policies`

Occurrences: 5

Context: ...False):     policies: Optional[Sequence[str]]     custom_policies: Optional[Mapping[str, str]]     _defaults = {   ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `do_pan_and_scan`

Occurrences: 3

Context: ...       },         "images_kwargs": {             "do_pan_and_scan": False,         },     }   class ShieldGemma2Pro...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `expanded_images`

Occurrences: 3

Context: ...s from PIL or URLs.         messages = []         expanded_images = []         for img in images:             if no...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ng, Sequence from typing import Optional  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ocessor, Gemma3ProcessorKwargs   logger = logging.get_logger(__name__)  DEFAULT_SHIELDGEMMA2_POLICIES: Mapping...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...Gemma3Processor):     def __init__(         self, image_processor, tokenizer, chat_template=None, image_seq_length=...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `image_seq_length`

Occurrences: 3

Context: ..., image_processor, tokenizer, chat_template=None, image_seq_length=256, policy_definitions=None, **kwargs     ):    ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...             "padding": True,         },         "images_kwargs": {             "do_pan_and_scan": False,        ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...Returns:             A `BatchFeature` containing `input_ids`, `pixel_values`, etc. where each Tensor is of sh...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..gemma3.processing_gemma3 import Gemma3Proc...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...rgs.pop("padding", True)             text_kwargs["padding_side"] = kwargs.pop("padding_side", "left")          p...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...        A `BatchFeature` containing `input_ids`, `pixel_values`, etc. where each Tensor is of shape             ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `policy`

Occurrences: 9

Context: ...y.             policy_definitions: A mapping from policy name to its description in text used as the defau...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `policy_definitions`

Occurrences: 14

Context: ...enizer, chat_template=None, image_seq_length=256, policy_definitions=None, **kwargs     ):         """A processor for ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](processing_shieldgemma2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...wargs.setdefault("common_kwargs", {})         if "return_tensors" in kwargs:             common_kwargs["return_ten...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...nal[Mapping[str, str]]     _defaults = {         "text_kwargs": {             "padding": True,         },      ...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rom collections.abc import Mapping, Sequence from typing import Optional  from ...feature_extraction_utils...

[View in documentation](processing_shieldgemma2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...et("do_pan_and_scan") is True:             logger.warning_once("ShieldGemma2 does not support pan and scan.")   ...

[View in documentation](processing_shieldgemma2.py_docs.md)

