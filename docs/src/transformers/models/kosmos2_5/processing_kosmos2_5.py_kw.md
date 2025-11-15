# Keywords: processing_kosmos2_5.py

**File**: `src/transformers/models/kosmos2_5/processing_kosmos2_5.py`
**Keywords extracted**: 55

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `Kosmos2_5Processor`

Occurrences: 7

Context: ..._kwargs": {"return_tensors": "pt"},     }   class Kosmos2_5Processor(ProcessorMixin):     r"""     Constructs a Kosmos...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ProcessorKwargs`

Occurrences: 3

Context: ...if is_torch_available():     import torch   class Kosmos2_5ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ge_embeds_position_mask = (                 torch.LongTensor(image_embeds_position_mask).unsqueeze(0).repeat(b...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...ssor class for Kosmos2_5. """  from typing import Optional, Union  from ...image_processing_utils import Bat...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... all its arguments to Kosmos2_5TokenizerFast's [`~PreTrainedTokenizer.batch_decode`].         Please refer to the docst...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...   Constructs a Kosmos2_5 processor which wraps a PreTrainedTokenizerFast and Kosmos2_5 image processor into a single     p...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Te...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import TextInput from ...utils import is_torch_available   if is_t...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mages is None and text is None:             raise ValueError("You have to specify either images or text.")    ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...]. See     the docstring of [`~Kosmos2_5Processor.__call__`] and [`~Kosmos2_5Processor.decode`] for more inf...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ge tokens used as a placeholder.     """      def __init__(self, image_processor, tokenizer, num_image_token...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...input_ids": input.input_ids,                     "attention_mask": input.attention_mask,                     "imag...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...}             )          return encoding      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...ext, **output_kwargs["text_kwargs"])              batch_size, seq_len = input.input_ids.shape             imag...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...2048):         self.image_start_token = tokenizer.boi_token  # "<image>" : fixed token for the start of image...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...age_encoding)          prompt = f"{self.tokenizer.bos_token}{self.image_start_token}{self.image_token * self....

[View in documentation](processing_kosmos2_5.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...         "max_patches": 4096,         },         "common_kwargs": {"return_tensors": "pt"},     }   class Kosmos2...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `decode`

Occurrences: 4

Context: ...2_5Processor.__call__`] and [`~Kosmos2_5Processor.decode`] for more information.      Args:         image_...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...of image         self.image_end_token = tokenizer.eoi_token  # "</image>" : fixed token for the end of image ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 7

Context: ...size, seq_len = input.input_ids.shape             image_embeds_position_mask = [0, -1] + [1] * self.num_image_tokens + [-1]   ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_encoding`

Occurrences: 4

Context: ...ure()          if images is not None:             image_encoding = self.image_processor(images, **output_kwargs["i...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_end_token`

Occurrences: 2

Context: ...: fixed token for the start of image         self.image_end_token = tokenizer.eoi_token  # "</image>" : fixed token...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor (`Kosmos2_5ImageProcessor`):             An insta...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_start_token`

Occurrences: 2

Context: ...izer, num_image_tokens: int = 2048):         self.image_start_token = tokenizer.boi_token  # "<image>" : fixed token ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_token`

Occurrences: 3

Context: ..." : fixed token for the end of image         self.image_token = tokenizer.image_token  # "<s>" : within a <imag...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...          "truncation": True,         },         "images_kwargs": {             "max_patches": 4096,         },  ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         encoding...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...wargs"])              batch_size, seq_len = input.input_ids.shape             image_embeds_position_mask = [0...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._utils_base import TextInput from ...utils import is_torch_available   if is_torch_available():     import torch   cla...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "max_patches": 4096,         },         "common_kwargs": {"ret...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...er.decode(*args, **kwargs)      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...zer`]. The tokenizer is a required input.         num_image_tokens (`int`, *optional*, defaults to 2048):           ...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ...rocessor requires images to be passed.")          output_kwargs = self._merge_kwargs(             Kosmos2_5Proces...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...hes": 4096,         },         "common_kwargs": {"return_tensors": "pt"},     }   class Kosmos2_5Processor(Process...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...rgs": {             "padding": True,             "return_token_type_ids": False,             "stride": 0,             "tr...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...t_kwargs["text_kwargs"])              batch_size, seq_len = input.input_ids.shape             image_embeds_...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": True,             "ret...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import TextInput from ...utils import is_torch_av...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            Kosmos2_5ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch   class Kosmos2_5ProcessorKwargs(ProcessingKwargs...

[View in documentation](processing_kosmos2_5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """ Processor class for Kosmos2_5. """  from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_kosmos2_5.py_docs.md)

