# Keywords: processing_oneformer.py

**File**: `src/transformers/models/oneformer/processing_oneformer.py`
**Keywords extracted**: 45

---

## Keyword Index

### `BatchFeature`

Occurrences: 2

Context: ...(i.e. **masked**).         Returns:             [`BatchFeature`]: A [`BatchFeature`] with the following fields: ...

[View in documentation](processing_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SHI Labs and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_oneformer.py_docs.md)

### `ImageInput`

Occurrences: 1

Context: ...ts are supported.             segmentation_maps (`ImageInput`, *optional*):                 The corresponding ...

[View in documentation](processing_oneformer.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_oneformer.py_docs.md)

### `OneFormer`

Occurrences: 2

Context: ...r the License. """ Image/Text processor class for OneFormer """  from ...processing_utils import ProcessorMix...

[View in documentation](processing_oneformer.py_docs.md)

### `OneFormerImageProcessor`

Occurrences: 8

Context: ...  Constructs an OneFormer processor which wraps [`OneFormerImageProcessor`] and     [`CLIPTokenizer`]/[`CLIPTokenizerFast`]...

[View in documentation](processing_oneformer.py_docs.md)

### `OneFormerProcessor`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class OneFormerProcessor(ProcessorMixin):     r"""     Constructs an OneFo...

[View in documentation](processing_oneformer.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...or OneFormer """  from ...processing_utils import ProcessorMixin from ...utils import is_torch_available   if is_t...

[View in documentation](processing_oneformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_oneformer.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ....task_seq_length)         else:             raise TypeError("Task Inputs should be a string or a list of stri...

[View in documentation](processing_oneformer.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...:         if text_list is None:             raise ValueError("tokens cannot be None.")          tokens = self....

[View in documentation](processing_oneformer.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...puts, dim=0)         return token_inputs      def __call__(self, images=None, task_inputs=None, segmentation...

[View in documentation](processing_oneformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nce length for input task token.     """      def __init__(         self, image_processor=None, tokenizer=No...

[View in documentation](processing_oneformer.py_docs.md)

### `_preprocess_text`

Occurrences: 5

Context: ...r().__init__(image_processor, tokenizer)      def _preprocess_text(self, text_list=None, max_length=77):         if ...

[View in documentation](processing_oneformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ue)          attention_masks, input_ids = tokens["attention_mask"], tokens["input_ids"]          token_inputs = []...

[View in documentation](processing_oneformer.py_docs.md)

### `attention_masks`

Occurrences: 2

Context: ... max_length=max_length, truncation=True)          attention_masks, input_ids = tokens["attention_mask"], tokens["in...

[View in documentation](processing_oneformer.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...nput_ids"]          token_inputs = []         for attn_mask, input_id in zip(attention_masks, input_ids):    ...

[View in documentation](processing_oneformer.py_docs.md)

### `encode_inputs`

Occurrences: 3

Context: ...s, dim=0)          return encoded_inputs      def encode_inputs(self, images=None, task_inputs=None, segmentation...

[View in documentation](processing_oneformer.py_docs.md)

### `encoded_inputs`

Occurrences: 12

Context: ...st be semantic, instance, or panoptic.")          encoded_inputs = self.image_processor(images, task_inputs, segme...

[View in documentation](processing_oneformer.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...    tokenizer functionalities.      Args:         image_processor ([`OneFormerImageProcessor`]):             The im...

[View in documentation](processing_oneformer.py_docs.md)

### `input_id`

Occurrences: 2

Context: ...         token_inputs = []         for attn_mask, input_id in zip(attention_masks, input_ids):             t...

[View in documentation](processing_oneformer.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ength, truncation=True)          attention_masks, input_ids = tokens["attention_mask"], tokens["input_ids"]  ...

[View in documentation](processing_oneformer.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._utils import ProcessorMixin from ...utils import is_torch_available   if is_torch_available():     import torch   cla...

[View in documentation](processing_oneformer.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...)      def _preprocess_text(self, text_list=None, max_length=77):         if text_list is None:             ra...

[View in documentation](processing_oneformer.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...       The tokenizer is a required input.         max_seq_len (`int`, *optional*, defaults to 77)):            ...

[View in documentation](processing_oneformer.py_docs.md)

### `max_seq_length`

Occurrences: 5

Context: ...      self, image_processor=None, tokenizer=None, max_seq_length: int = 77, task_seq_length: int = 77, **kwargs   ...

[View in documentation](processing_oneformer.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...turned when `text` is not `None`.             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_oneformer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 3

Context: ...s_semantic_segmentation(*args, **kwargs)      def post_process_instance_segmentation(self, *args, **kwargs):         """         This ...

[View in documentation](processing_oneformer.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 3

Context: ...s_instance_segmentation(*args, **kwargs)      def post_process_panoptic_segmentation(self, *args, **kwargs):         """         This ...

[View in documentation](processing_oneformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 3

Context: ...s, dim=0)          return encoded_inputs      def post_process_semantic_segmentation(self, *args, **kwargs):         """         This ...

[View in documentation](processing_oneformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...e/Text processor class for OneFormer """  from ...processing_utils import ProcessorMixin from ...utils import is_tor...

[View in documentation](processing_oneformer.py_docs.md)

### `segmentation_maps`

Occurrences: 5

Context: ...def __call__(self, images=None, task_inputs=None, segmentation_maps=None, **kwargs):         """         Main method ...

[View in documentation](processing_oneformer.py_docs.md)

### `task_input`

Occurrences: 10

Context: ...        raise ValueError("You have to specify the task_input. Found None.")         elif images is None:      ...

[View in documentation](processing_oneformer.py_docs.md)

### `task_inputs`

Occurrences: 30

Context: ...token_inputs      def __call__(self, images=None, task_inputs=None, segmentation_maps=None, **kwargs):         ...

[View in documentation](processing_oneformer.py_docs.md)

### `task_seq_len`

Occurrences: 1

Context: ...     Sequence length for input text list.         task_seq_len (`int`, *optional*, defaults to 77):             ...

[View in documentation](processing_oneformer.py_docs.md)

### `task_seq_length`

Occurrences: 5

Context: ...r=None, tokenizer=None, max_seq_length: int = 77, task_seq_length: int = 77, **kwargs     ):         self.max_seq_l...

[View in documentation](processing_oneformer.py_docs.md)

### `task_token_inputs`

Occurrences: 6

Context: ... str) for task_input in task_inputs):             task_token_inputs = []             for task in task_inputs:        ...

[View in documentation](processing_oneformer.py_docs.md)

### `text_input_list`

Occurrences: 4

Context: ...         for texts in texts_list:                 text_input_list = self._preprocess_text(texts, max_length=self.ma...

[View in documentation](processing_oneformer.py_docs.md)

### `text_inputs`

Occurrences: 12

Context: ...f strings.")          if hasattr(encoded_inputs, "text_inputs"):             texts_list = encoded_inputs.text_i...

[View in documentation](processing_oneformer.py_docs.md)

### `text_list`

Occurrences: 3

Context: ...essor, tokenizer)      def _preprocess_text(self, text_list=None, max_length=77):         if text_list is Non...

[View in documentation](processing_oneformer.py_docs.md)

### `texts_list`

Occurrences: 4

Context: ...sattr(encoded_inputs, "text_inputs"):             texts_list = encoded_inputs.text_inputs              text_in...

[View in documentation](processing_oneformer.py_docs.md)

### `token_inputs`

Occurrences: 5

Context: ...s["attention_mask"], tokens["input_ids"]          token_inputs = []         for attn_mask, input_id in zip(atten...

[View in documentation](processing_oneformer.py_docs.md)

### `torch`

Occurrences: 8

Context: ...h_available   if is_torch_available():     import torch   class OneFormerProcessor(ProcessorMixin):     r...

[View in documentation](processing_oneformer.py_docs.md)

