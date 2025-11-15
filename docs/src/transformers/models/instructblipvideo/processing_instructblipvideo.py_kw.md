# Keywords: processing_instructblipvideo.py

**File**: `src/transformers/models/instructblipvideo/processing_instructblipvideo.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...ixin from ...tokenization_utils_base import (     AddedToken,     PaddingStrategy,     PreTokenizedInput,     ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ties of [`InstructBlipVideoVideoProcessor`] and [`AutoTokenizer`]. See the     docstring of [`~InstructBlipVideoP...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ...image(s) or video(s) for the model, and         [`BertTokenizerFast.__call__`] to prepare text for the model.        ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoProcessor`

Occurrences: 5

Context: ...t   logger = logging.get_logger(__name__)   class InstructBlipVideoProcessor(ProcessorMixin):     r"""     Constructs an Instr...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoVideoProcessor`

Occurrences: 4

Context: ...eoProcessor`] offers all the functionalities of [`InstructBlipVideoVideoProcessor`] and [`AutoTokenizer`]. See the     docstring of...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...kenizer for the Q-Former. """  from typing import Optional, Union  from ...image_processing_utils import Bat...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ...enization_utils_base import (     AddedToken,     PaddingStrategy,     PreTokenizedInput,     TextInput,     Trunca...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...import (     AddedToken,     PaddingStrategy,     PreTokenizedInput,     TextInput,     TruncationStrategy, ) from .....

[View in documentation](processing_instructblipvideo.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...r (`AutoTokenizer`):             An instance of ['PreTrainedTokenizer`]. The tokenizer is a required input.         qfo...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import (     Adde...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...t,     TruncationStrategy, ) from ...utils import TensorType, logging from ...video_utils import VideoInput   ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...,     PaddingStrategy,     PreTokenizedInput,     TextInput,     TruncationStrategy, ) from ...utils import T...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...rategy,     PreTokenizedInput,     TextInput,     TruncationStrategy, ) from ...utils import TensorType, logging from ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mages is None and text is None:             raise ValueError("You have to specify at least one of images or te...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...rt TensorType, logging from ...video_utils import VideoInput   logger = logging.get_logger(__name__)   class I...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...he     docstring of [`~InstructBlipVideoProcessor.__call__`] and [`~InstructBlipVideoProcessor.decode`] for ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ld be same as in model's config.     """      def __init__(self, video_processor, tokenizer, qformer_tokeniz...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `add_special_tokens`

Occurrences: 6

Context: ...tInput], list[PreTokenizedInput]] = None,         add_special_tokens: bool = True,         padding: Union[bool, str, P...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...alized=False, special=True)             tokenizer.add_tokens([self.video_token], special_tokens=True)         ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...mer_attention_mask"] = qformer_text_encoding.pop("attention_mask")              # We need this hacky manipulation ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....video_utils import VideoInput   logger = logging.get_logger(__name__)   class InstructBlipVideoProcessor(Proc...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `image_encoding`

Occurrences: 2

Context: ...ding)          if images is not None:             image_encoding = self.video_processor(images, return_tensors=ret...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...image_processing_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..."qformer_input_ids"] = qformer_text_encoding.pop("input_ids")             encoding["qformer_attention_mask"] ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...on[bool, str, TruncationStrategy] = None,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...s)         return encoding      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `num_query_tokens`

Occurrences: 6

Context: ...e Q-Former tokenizer is a required input.         num_query_tokens (`int`, *optional*):             Number of tokens...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ...nal[int] = None,         stride: int = 0,         pad_to_multiple_of: Optional[int] = None,         return_attention_m...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `qformer_attention_mask`

Occurrences: 2

Context: ...t_encoding.pop("input_ids")             encoding["qformer_attention_mask"] = qformer_text_encoding.pop("attention_mask")  ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `qformer_input_ids`

Occurrences: 2

Context: ...    **kwargs,             )             encoding["qformer_input_ids"] = qformer_text_encoding.pop("input_ids")       ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `qformer_input_names`

Occurrences: 2

Context: ... = self.video_processor.model_input_names         qformer_input_names = ["qformer_input_ids", "qformer_attention_mask"]...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `qformer_text_encoding`

Occurrences: 3

Context: ...ide a string, or a list of strings")              qformer_text_encoding = self.qformer_tokenizer(                 text=te...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `qformer_tokenizer`

Occurrences: 4

Context: ...zer`]. The tokenizer is a required input.         qformer_tokenizer (`AutoTokenizer`):             An instance of ['P...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_attention_mask`

Occurrences: 7

Context: ...pad_to_multiple_of: Optional[int] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_length`

Occurrences: 7

Context: ...     return_token_type_ids: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_offsets_mapping`

Occurrences: 7

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_token_type_ids: boo...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 7

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 7

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ol = False,         verbose: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `return_token_type_ids`

Occurrences: 7

Context: ...    return_offsets_mapping: bool = False,         return_token_type_ids: bool = False,         return_length: bool = Fals...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...         tokenizer.add_tokens([self.video_token], special_tokens=True)         else:             self.video_token ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...oding)          encoding = BatchFeature(encoding, tensor_type=return_tensors)         return encoding      @pro...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `text_encoding`

Occurrences: 5

Context: ...  max_length -= self.num_query_tokens             text_encoding = self.tokenizer(                 text=text,     ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import (     AddedToken,     PaddingStrategy,    ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         video_...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...dition of a tokenizer for the Q-Former. """  from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `video_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         video_processor (`InstructBlipVideoVideoProcessor`):             ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `video_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         video_processor_input_names = self.video_processor.model_input_names         ...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `video_text_encoding`

Occurrences: 2

Context: ...ntent * self.num_query_tokens * 4                 video_text_encoding = self.tokenizer(                     video_token...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `video_token`

Occurrences: 6

Context: ...ne, **kwargs):         if not hasattr(tokenizer, "video_token"):             self.video_token = AddedToken("<vi...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `video_tokens`

Occurrences: 2

Context: ...           if images is not None:                 video_tokens = self.video_token.content * self.num_query_token...

[View in documentation](processing_instructblipvideo.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ... from ...utils import TensorType, logging from ...video_utils import VideoInput   logger = logging.get_logger(_...

[View in documentation](processing_instructblipvideo.py_docs.md)

