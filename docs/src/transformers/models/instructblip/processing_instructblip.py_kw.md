# Keywords: processing_instructblip.py

**File**: `src/transformers/models/instructblip/processing_instructblip.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_instructblip.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...e functionalities of [`BlipImageProcessor`] and [`AutoTokenizer`]. See the     docstring of [`~BlipProcessor.__ca...

[View in documentation](processing_instructblip.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_instructblip.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ... to prepare image(s) for the model, and         [`BertTokenizerFast.__call__`] to prepare text for the model.        ...

[View in documentation](processing_instructblip.py_docs.md)

### `BlipImageProcessor`

Occurrences: 4

Context: ...ipProcessor`] offers all the functionalities of [`BlipImageProcessor`] and [`AutoTokenizer`]. See the     docstring of...

[View in documentation](processing_instructblip.py_docs.md)

### `BlipProcessor`

Occurrences: 2

Context: ...nd [`AutoTokenizer`]. See the     docstring of [`~BlipProcessor.__call__`] and [`~BlipProcessor.decode`] for more...

[View in documentation](processing_instructblip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_instructblip.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_instructblip.py_docs.md)

### `InstructBlipProcessor`

Occurrences: 3

Context: ...        "verbose": True,         },     }   class InstructBlipProcessor(ProcessorMixin):     r"""     Constructs an Instr...

[View in documentation](processing_instructblip.py_docs.md)

### `InstructBlipProcessorKwargs`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class InstructBlipProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_instructblip.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_instructblip.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...kenizer for the Q-Former. """  from typing import Optional, Union  from ...image_processing_utils import Bat...

[View in documentation](processing_instructblip.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: ...rom ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_instructblip.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...r (`AutoTokenizer`):             An instance of ['PreTrainedTokenizer`]. The tokenizer is a required input.         qfo...

[View in documentation](processing_instructblip.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_instructblip.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ad...

[View in documentation](processing_instructblip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_instructblip.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ..._utils_base import AddedToken, PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_instructblip.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mages is None and text is None:             raise ValueError("You have to specify at least images or text.")  ...

[View in documentation](processing_instructblip.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...izer`]. See the     docstring of [`~BlipProcessor.__call__`] and [`~BlipProcessor.decode`] for more informat...

[View in documentation](processing_instructblip.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ld be same as in model's config.     """      def __init__(self, image_processor, tokenizer, qformer_tokeniz...

[View in documentation](processing_instructblip.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_instructblip.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...alized=False, special=True)             tokenizer.add_tokens([self.image_token], special_tokens=True)         ...

[View in documentation](processing_instructblip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...mer_attention_mask"] = qformer_text_encoding.pop("attention_mask")              # We need this hacky manipulation ...

[View in documentation](processing_instructblip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class InstructBlipProcessorKwargs(Pro...

[View in documentation](processing_instructblip.py_docs.md)

### `image_encoding`

Occurrences: 2

Context: ...ding)          if images is not None:             image_encoding = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_instructblip.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_instructblip.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor (`BlipImageProcessor`):             An instance o...

[View in documentation](processing_instructblip.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_instructblip.py_docs.md)

### `image_text_encoding`

Occurrences: 2

Context: ...xt_kwargs"]["truncation"] = False                 image_text_encoding = self.tokenizer(image_tokens, **output_kwargs["t...

[View in documentation](processing_instructblip.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...ne, **kwargs):         if not hasattr(tokenizer, "image_token"):             self.image_token = AddedToken("<im...

[View in documentation](processing_instructblip.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ... prepended with special BOS token                 image_tokens = self.image_token.content * self.num_query_token...

[View in documentation](processing_instructblip.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_instructblip.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...g = self.image_processor(images, **output_kwargs["images_kwargs"])             encoding.update(image_encoding)   ...

[View in documentation](processing_instructblip.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          return_...

[View in documentation](processing_instructblip.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..."qformer_input_ids"] = qformer_text_encoding.pop("input_ids")             encoding["qformer_attention_mask"] ...

[View in documentation](processing_instructblip.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_instructblip.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class I...

[View in documentation](processing_instructblip.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...             if output_kwargs["text_kwargs"].get("max_length") is not None:                 output_kwargs["tex...

[View in documentation](processing_instructblip.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...s)         return encoding      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_instructblip.py_docs.md)

### `num_query_tokens`

Occurrences: 6

Context: ...e Q-Former tokenizer is a required input.         num_query_tokens (`int`, *optional*):"             Number of token...

[View in documentation](processing_instructblip.py_docs.md)

### `output_kwargs`

Occurrences: 11

Context: ...ve to specify at least images or text.")          output_kwargs = self._merge_kwargs(             InstructBlipPro...

[View in documentation](processing_instructblip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_instructblip.py_docs.md)

### `qformer_attention_mask`

Occurrences: 2

Context: ...t_encoding.pop("input_ids")             encoding["qformer_attention_mask"] = qformer_text_encoding.pop("attention_mask")  ...

[View in documentation](processing_instructblip.py_docs.md)

### `qformer_input_ids`

Occurrences: 2

Context: ...tput_kwargs["text_kwargs"])             encoding["qformer_input_ids"] = qformer_text_encoding.pop("input_ids")       ...

[View in documentation](processing_instructblip.py_docs.md)

### `qformer_input_names`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         qformer_input_names = ["qformer_input_ids", "qformer_attention_mask"]...

[View in documentation](processing_instructblip.py_docs.md)

### `qformer_text_encoding`

Occurrences: 3

Context: ...ide a string, or a list of strings")              qformer_text_encoding = self.qformer_tokenizer(text, **output_kwargs["t...

[View in documentation](processing_instructblip.py_docs.md)

### `qformer_tokenizer`

Occurrences: 4

Context: ...zer`]. The tokenizer is a required input.         qformer_tokenizer (`AutoTokenizer`):             An instance of ['P...

[View in documentation](processing_instructblip.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...     "return_token_type_ids": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_instructblip.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_token_type_ids": Fal...

[View in documentation](processing_instructblip.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_instructblip.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_instructblip.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ..._kwargs,             **kwargs,         )          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](processing_instructblip.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_token_type_ids": False,             "return_length": False,     ...

[View in documentation](processing_instructblip.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...         tokenizer.add_tokens([self.image_token], special_tokens=True)         else:             self.image_token ...

[View in documentation](processing_instructblip.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...rs type         encoding = BatchFeature(encoding, tensor_type=return_tensors)         return encoding      @pro...

[View in documentation](processing_instructblip.py_docs.md)

### `text_encoding`

Occurrences: 5

Context: ...max_length"] -= self.num_query_tokens             text_encoding = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_instructblip.py_docs.md)

### `text_kwargs`

Occurrences: 10

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_instructblip.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import AddedToken, PreTokenizedInput, TextInput f...

[View in documentation](processing_instructblip.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...         InstructBlipProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_instructblip.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_instructblip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...dition of a tokenizer for the Q-Former. """  from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_instructblip.py_docs.md)

