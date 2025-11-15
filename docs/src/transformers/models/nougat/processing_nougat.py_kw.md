# Keywords: processing_nougat.py

**File**: `src/transformers/models/nougat/processing_nougat.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ChannelDimension`

Occurrences: 2

Context: ...t[float]]] = None,         data_format: Optional["ChannelDimension"] = "channels_first",  # noqa: F821         input...

[View in documentation](processing_nougat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_nougat.py_docs.md)

### `NougatImageProcessor`

Occurrences: 3

Context: ...atProcessor`] offers all the functionalities of [`NougatImageProcessor`] and [`NougatTokenizerFast`]. See the     [`~Nou...

[View in documentation](processing_nougat.py_docs.md)

### `NougatProcessor`

Occurrences: 5

Context: ....utils import PaddingStrategy, TensorType   class NougatProcessor(ProcessorMixin):     r"""     Constructs a Nougat...

[View in documentation](processing_nougat.py_docs.md)

### `NougatTokenizer`

Occurrences: 1

Context: ...        This method forwards all its arguments to NougatTokenizer's [`~PreTrainedTokenizer.post_process_generation`...

[View in documentation](processing_nougat.py_docs.md)

### `NougatTokenizerFast`

Occurrences: 3

Context: ...functionalities of [`NougatImageProcessor`] and [`NougatTokenizerFast`]. See the     [`~NougatProcessor.__call__`] and ...

[View in documentation](processing_nougat.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...ocessor class for Nougat. """  from typing import Optional, Union  from transformers.tokenization_utils_base...

[View in documentation](processing_nougat.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ..._utils import ProcessorMixin from ...utils import PaddingStrategy, TensorType   class NougatProcessor(ProcessorMixi...

[View in documentation](processing_nougat.py_docs.md)

### `PreTokenizedInput`

Occurrences: 7

Context: ... from transformers.tokenization_utils_base import PreTokenizedInput, TextInput, TruncationStrategy  from ...processin...

[View in documentation](processing_nougat.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...orwards all its arguments to NougatTokenizer's [`~PreTrainedTokenizer.post_process_generation`].         Please refer t...

[View in documentation](processing_nougat.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...uncationStrategy  from ...processing_utils import ProcessorMixin from ...utils import PaddingStrategy, TensorType ...

[View in documentation](processing_nougat.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...cessorMixin from ...utils import PaddingStrategy, TensorType   class NougatProcessor(ProcessorMixin):     r"""...

[View in documentation](processing_nougat.py_docs.md)

### `TextInput`

Occurrences: 7

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput, TruncationStrategy  from ...processing_utils imp...

[View in documentation](processing_nougat.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...n_utils_base import PreTokenizedInput, TextInput, TruncationStrategy  from ...processing_utils import ProcessorMixin f...

[View in documentation](processing_nougat.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You need to specify either an `images` or `text`...

[View in documentation](processing_nougat.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...atTokenizerFast`]. See the     [`~NougatProcessor.__call__`] and [`~NougatProcessor.decode`] for more inform...

[View in documentation](processing_nougat.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_nougat.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...ist[PreTokenizedInput]]         ] = None,         add_special_tokens: bool = True,         padding: Union[bool, str, P...

[View in documentation](processing_nougat.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...     data_format: Optional["ChannelDimension"] = "channels_first",  # noqa: F821         input_data_format: Option...

[View in documentation](processing_nougat.py_docs.md)

### `data_format`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         data_format: Optional["ChannelDimension"] = "channels_first",...

[View in documentation](processing_nougat.py_docs.md)

### `do_align_long_axis`

Occurrences: 3

Context: ...     do_thumbnail: Optional[bool] = None,         do_align_long_axis: Optional[bool] = None,         do_pad: Optional[...

[View in documentation](processing_nougat.py_docs.md)

### `do_crop_margin`

Occurrences: 3

Context: ...,         images=None,         text=None,         do_crop_margin: Optional[bool] = None,         do_resize: Option...

[View in documentation](processing_nougat.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ctor: Optional[Union[int, float]] = None,         do_normalize: Optional[bool] = None,         image_mean: Optio...

[View in documentation](processing_nougat.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...o_align_long_axis: Optional[bool] = None,         do_pad: Optional[bool] = None,         do_rescale: Optio...

[View in documentation](processing_nougat.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...e,         do_pad: Optional[bool] = None,         do_rescale: Optional[bool] = None,         rescale_factor: O...

[View in documentation](processing_nougat.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...   do_crop_margin: Optional[bool] = None,         do_resize: Optional[bool] = None,         size: Optional[di...

[View in documentation](processing_nougat.py_docs.md)

### `do_thumbnail`

Occurrences: 3

Context: ...PILImageResampling" = None,  # noqa: F821         do_thumbnail: Optional[bool] = None,         do_align_long_axi...

[View in documentation](processing_nougat.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...     do_normalize: Optional[bool] = None,         image_mean: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](processing_nougat.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor ([`NougatImageProcessor`]):             An instan...

[View in documentation](processing_nougat.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         image_std: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](processing_nougat.py_docs.md)

### `input_data_format`

Occurrences: 3

Context: ...nsion"] = "channels_first",  # noqa: F821         input_data_format: Optional[Union[str, "ChannelDimension"]] = None,...

[View in documentation](processing_nougat.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      def post_process...

[View in documentation](processing_nougat.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](processing_nougat.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...n[bool, str, TruncationStrategy]] = None,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](processing_nougat.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...       is_split_into_words: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](processing_nougat.py_docs.md)

### `post_process_generation`

Occurrences: 3

Context: ...s["input_ids"]             return inputs      def post_process_generation(self, *args, **kwargs):         """         This ...

[View in documentation](processing_nougat.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...izedInput, TextInput, TruncationStrategy  from ...processing_utils import ProcessorMixin from ...utils import Paddin...

[View in documentation](processing_nougat.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...       do_rescale: Optional[bool] = None,         rescale_factor: Optional[Union[int, float]] = None,         do_n...

[View in documentation](processing_nougat.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](processing_nougat.py_docs.md)

### `return_length`

Occurrences: 3

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](processing_nougat.py_docs.md)

### `return_offsets_mapping`

Occurrences: 3

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](processing_nougat.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 3

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](processing_nougat.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 3

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](processing_nougat.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](processing_nougat.py_docs.md)

### `return_token_type_ids`

Occurrences: 3

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](processing_nougat.py_docs.md)

### `text_pair`

Occurrences: 3

Context: ...ChannelDimension"]] = None,  # noqa: F821         text_pair: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](processing_nougat.py_docs.md)

### `text_pair_target`

Occurrences: 3

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair_target: Optional[             Union[TextInput, PreTokeni...

[View in documentation](processing_nougat.py_docs.md)

### `text_target`

Occurrences: 3

Context: ...Input], list[PreTokenizedInput]]] = None,         text_target: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](processing_nougat.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... typing import Optional, Union  from transformers.tokenization_utils_base import PreTokenizedInput, TextInput, TruncationSt...

[View in documentation](processing_nougat.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...at. """  from typing import Optional, Union  from transformers.tokenization_utils_base import PreTokenizedInput, TextInput, TruncationSt...

[View in documentation](processing_nougat.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """ Processor class for Nougat. """  from typing import Optional, Union  from transformers.tokeniz...

[View in documentation](processing_nougat.py_docs.md)

