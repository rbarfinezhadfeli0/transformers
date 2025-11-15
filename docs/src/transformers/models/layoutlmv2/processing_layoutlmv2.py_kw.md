# Keywords: processing_layoutlmv2.py

**File**: `src/transformers/models/layoutlmv2/processing_layoutlmv2.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding, PaddingStrategy, PreTokenizedInput, TextInput, T...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `LayoutLMv2Processor`

Occurrences: 3

Context: ...nStrategy from ...utils import TensorType   class LayoutLMv2Processor(ProcessorMixin):     r"""     Constructs a Layout...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...sor class for LayoutLMv2. """  from typing import Optional, Union  from ...processing_utils import Processor...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ... ...tokenization_utils_base import BatchEncoding, PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...utils_base import BatchEncoding, PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy from ...utils impo...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... Optional, Union  from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...extInput, TruncationStrategy from ...utils import TensorType   class LayoutLMv2Processor(ProcessorMixin):     ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...atchEncoding, PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy from ...utils import TensorTy...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...g, PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy from ...utils import TensorType   class LayoutLMv...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ly_ocr and (boxes is not None):             raise ValueError(                 "You cannot provide bounding box...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...r().__init__(image_processor, tokenizer)      def __call__(         self,         images,         text: Unio...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...nion[list[int], list[list[int]]]] = None,         add_special_tokens: bool = True,         padding: Union[bool, str, P...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `apply_ocr`

Occurrences: 7

Context: ...`LayoutLMv2ImageProcessor`] was initialized with `apply_ocr` set to `True`, it passes the obtained words and ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...bounding boxes into token-level `input_ids`,     `attention_mask`, `token_type_ids`, `bbox`. Optionally, one can p...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `encoded_inputs`

Occurrences: 4

Context: ...           text_pair = features["words"]          encoded_inputs = self.tokenizer(             text=text if text i...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `get_overflowing_images`

Occurrences: 2

Context: ...flowing_tokens is True:             images = self.get_overflowing_images(images, encoded_inputs["overflow_to_sample_mappin...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...n tasks (such as FUNSD, CORD).      Args:         image_processor (`LayoutLMv2ImageProcessor`, *optional*):        ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `images_with_overflow`

Occurrences: 5

Context: ...mple is mapped to its corresponding image         images_with_overflow = []         for sample_idx in overflow_to_sample...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ns the words and bounding boxes into token-level `input_ids`,     `attention_mask`, `token_type_ids`, `bbox`....

[View in documentation](processing_layoutlmv2.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...n[bool, str, TruncationStrategy] = False,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...eturn images_with_overflow      @property     def model_input_names(self):         return ["input_ids", "bbox", "toke...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 6

Context: ...lf.get_overflowing_images(images, encoded_inputs["overflow_to_sample_mapping"])         encoded_inputs["image"] = images      ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...nal[int] = None,         stride: int = 0,         pad_to_multiple_of: Optional[int] = None,         return_token_type_...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...# add pixel values         images = features.pop("pixel_values")         if return_overflowing_tokens is True:  ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_length`

Occurrences: 3

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_offsets_mapping`

Occurrences: 4

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 5

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 3

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ol = False,         verbose: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `return_token_type_ids`

Occurrences: 3

Context: ...pad_to_multiple_of: Optional[int] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `sample_idx`

Occurrences: 2

Context: ...age         images_with_overflow = []         for sample_idx in overflow_to_sample_mapping:             images...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `text_pair`

Occurrences: 7

Context: ...tInput], list[PreTokenizedInput]] = None,         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...o token-level `input_ids`,     `attention_mask`, `token_type_ids`, `bbox`. Optionally, one can provide integer `wo...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncoding, PaddingStrategy, PreTokeniz...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """ Processor class for LayoutLMv2. """  from typing import Optional, Union  from ...processing_utils ...

[View in documentation](processing_layoutlmv2.py_docs.md)

### `word_labels`

Occurrences: 5

Context: ...ds`, `bbox`. Optionally, one can provide integer `word_labels`, which are turned     into token-level `labels` ...

[View in documentation](processing_layoutlmv2.py_docs.md)

