# Keywords: processing_markuplm.py

**File**: `src/transformers/models/markuplm/processing_markuplm.py`
**Keywords extracted**: 39

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding, PaddingStrategy, TruncationStrategy   class Mark...

[View in documentation](processing_markuplm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_markuplm.py_docs.md)

### `MarkupLMProcessor`

Occurrences: 3

Context: ...ding, PaddingStrategy, TruncationStrategy   class MarkupLMProcessor(ProcessorMixin):     r"""     Constructs a Markup...

[View in documentation](processing_markuplm.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...essor class for MarkupLM. """  from typing import Optional, Union  from ...file_utils import TensorType from...

[View in documentation](processing_markuplm.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ... ...tokenization_utils_base import BatchEncoding, PaddingStrategy, TruncationStrategy   class MarkupLMProcessor(Pro...

[View in documentation](processing_markuplm.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...import TensorType from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_markuplm.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...import Optional, Union  from ...file_utils import TensorType from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_markuplm.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...utils_base import BatchEncoding, PaddingStrategy, TruncationStrategy   class MarkupLMProcessor(ProcessorMixin):     r"...

[View in documentation](processing_markuplm.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...   if html_strings is None:                 raise ValueError("Make sure to pass HTML strings in case `parse_ht...

[View in documentation](processing_markuplm.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...).__init__(feature_extractor, tokenizer)      def __call__(         self,         html_strings=None,        ...

[View in documentation](processing_markuplm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g xpaths.     """      parse_html = True      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_markuplm.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...node_labels=None,         questions=None,         add_special_tokens: bool = True,         padding: Union[bool, str, P...

[View in documentation](processing_markuplm.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ich turns them into token-level     `input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags_seq` and `xpath_s...

[View in documentation](processing_markuplm.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...extractor always adds a batch dimension)          encoded_inputs = self.tokenizer(             text=questions if q...

[View in documentation](processing_markuplm.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...ags_seq` and `xpath_subs_seq`.      Args:         feature_extractor (`MarkupLMFeatureExtractor`):             An inst...

[View in documentation](processing_markuplm.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...file_utils import TensorType from ...processing_utils import...

[View in documentation](processing_markuplm.py_docs.md)

### `html_strings`

Occurrences: 5

Context: ...kenizer)      def __call__(         self,         html_strings=None,         nodes=None,         xpaths=None,   ...

[View in documentation](processing_markuplm.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...zerFast`], which turns them into token-level     `input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags...

[View in documentation](processing_markuplm.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...on[bool, str, TruncationStrategy] = None,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](processing_markuplm.py_docs.md)

### `node_labels`

Occurrences: 4

Context: ...         nodes=None,         xpaths=None,         node_labels=None,         questions=None,         add_special...

[View in documentation](processing_markuplm.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...nal[int] = None,         stride: int = 0,         pad_to_multiple_of: Optional[int] = None,         return_token_type_...

[View in documentation](processing_markuplm.py_docs.md)

### `parse_html`

Occurrences: 8

Context: ...ast`]. The tokenizer is a required input.         parse_html (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](processing_markuplm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ion  from ...file_utils import TensorType from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_markuplm.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](processing_markuplm.py_docs.md)

### `return_length`

Occurrences: 3

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](processing_markuplm.py_docs.md)

### `return_offsets_mapping`

Occurrences: 3

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](processing_markuplm.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 3

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](processing_markuplm.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 3

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](processing_markuplm.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ol = False,         verbose: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](processing_markuplm.py_docs.md)

### `return_token_type_ids`

Occurrences: 3

Context: ...pad_to_multiple_of: Optional[int] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](processing_markuplm.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ... if questions is not None else nodes,             text_pair=nodes if questions is not None else None,        ...

[View in documentation](processing_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...o token-level     `input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags_seq` and `xpath_subs_seq`.      Arg...

[View in documentation](processing_markuplm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncoding, PaddingStrategy, Truncation...

[View in documentation](processing_markuplm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """ Processor class for MarkupLM. """  from typing import Optional, Union  from ...file_utils import...

[View in documentation](processing_markuplm.py_docs.md)

### `xpath_subs_seq`

Occurrences: 1

Context: ...on_mask`, `token_type_ids`, `xpath_tags_seq` and `xpath_subs_seq`.      Args:         feature_extractor (`MarkupLM...

[View in documentation](processing_markuplm.py_docs.md)

### `xpath_tags_seq`

Occurrences: 1

Context: ...`input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags_seq` and `xpath_subs_seq`.      Args:         feature...

[View in documentation](processing_markuplm.py_docs.md)

