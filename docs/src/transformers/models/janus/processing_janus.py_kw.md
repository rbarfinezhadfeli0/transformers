# Keywords: processing_janus.py

**File**: `src/transformers/models/janus/processing_janus.py`
**Keywords extracted**: 58

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](processing_janus.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_janus.py_docs.md)

### `JanusImageProcessor`

Occurrences: 4

Context: ...usProcessor`] offers all the functionalities of [`JanusImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~Janu...

[View in documentation](processing_janus.py_docs.md)

### `JanusProcessor`

Occurrences: 5

Context: ..._kwargs": {"return_tensors": "pt"},     }   class JanusProcessor(ProcessorMixin):     r"""     Constructs a Janus ...

[View in documentation](processing_janus.py_docs.md)

### `JanusProcessorKwargs`

Occurrences: 3

Context: ...s, total=False):     generation_mode: str   class JanusProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_janus.py_docs.md)

### `JanusTextKwargs`

Occurrences: 2

Context: ...y of tasks using natural language.\n\n" )   class JanusTextKwargs(TextKwargs, total=False):     generation_mode: st...

[View in documentation](processing_janus.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ... functionalities of [`JanusImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~JanusProcessor.__call__`] and [...

[View in documentation](processing_janus.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_janus.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rocessor class for Janus. """  from typing import Optional, Union  from ...feature_extraction_utils import B...

[View in documentation](processing_janus.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_janus.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_janus.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_ba...

[View in documentation](processing_janus.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_janus.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_janus.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_janus.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...ng_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_janus.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ext is None and images is None:             raise ValueError("You must specify either text or images.")       ...

[View in documentation](processing_janus.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...amaTokenizerFast`]. See the     [`~JanusProcessor.__call__`] and [`~JanusProcessor.decode`] for more informa...

[View in documentation](processing_janus.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...stem prompt for Text Generation.     """      def __init__(self, image_processor, tokenizer, chat_template=N...

[View in documentation](processing_janus.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_janus.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ..._token         self.image_start_token = tokenizer.boi_token         self.image_end_token = tokenizer.eoi_toke...

[View in documentation](processing_janus.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_janus.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...ing": False, "generation_mode": "text"},         "common_kwargs": {"return_tensors": "pt"},     }   class JanusPr...

[View in documentation](processing_janus.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...oi_token         self.image_end_token = tokenizer.eoi_token         self.use_default_system_prompt = use_defa...

[View in documentation](processing_janus.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_janus.py_docs.md)

### `generation_mode`

Occurrences: 7

Context: ...ass JanusTextKwargs(TextKwargs, total=False):     generation_mode: str   class JanusProcessorKwargs(ProcessingKwarg...

[View in documentation](processing_janus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)  DEFAULT_SYSTEM_PROMPT = (     "You are...

[View in documentation](processing_janus.py_docs.md)

### `image_end_token`

Occurrences: 2

Context: ...ge_start_token = tokenizer.boi_token         self.image_end_token = tokenizer.eoi_token         self.use_default_sy...

[View in documentation](processing_janus.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`JanusImageProcessor`]):             The image ...

[View in documentation](processing_janus.py_docs.md)

### `image_start_token`

Occurrences: 3

Context: ....image_token = tokenizer.image_token         self.image_start_token = tokenizer.boi_token         self.image_end_toke...

[View in documentation](processing_janus.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...         self.num_image_tokens = 576         self.image_token = tokenizer.image_token         self.image_start_...

[View in documentation](processing_janus.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_janus.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])[                 "pixel_values"             ] ...

[View in documentation](processing_janus.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...essorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )          if text is None and ...

[View in documentation](processing_janus.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_janus.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_janus.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)  DEFAULT_...

[View in documentation](processing_janus.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_janus.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ...ault_system_prompt=False, **kwargs):         self.num_image_tokens = 576         self.image_token = tokenizer.image_...

[View in documentation](processing_janus.py_docs.md)

### `one_img_tokens`

Occurrences: 2

Context: ...image tokens.         prompt_strings = []         one_img_tokens = self.image_start_token + (self.image_token * se...

[View in documentation](processing_janus.py_docs.md)

### `output_kwargs`

Occurrences: 4

Context: ...when `images` is not `None`.         """          output_kwargs = self._merge_kwargs(             JanusProcessorK...

[View in documentation](processing_janus.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_janus.py_docs.md)

### `postprocess`

Occurrences: 3

Context: ...          return BatchFeature(data=data)      def postprocess(self, images: ImageInput, **kwargs):         """ ...

[View in documentation](processing_janus.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwar...

[View in documentation](processing_janus.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...e image token with expanded image tokens.         prompt_strings = []         one_img_tokens = self.image_start_to...

[View in documentation](processing_janus.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_janus.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ration_mode": "text"},         "common_kwargs": {"return_tensors": "pt"},     }   class JanusProcessor(ProcessorMi...

[View in documentation](processing_janus.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: JanusTextKwargs     _defaults = {         "text_...

[View in documentation](processing_janus.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_janus.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...._merge_kwargs(             JanusProcessorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )   ...

[View in documentation](processing_janus.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """ Processor class for Janus. """  from typing import Optional, Union  from ...feature_extractio...

[View in documentation](processing_janus.py_docs.md)

### `use_default_system_prompt`

Occurrences: 5

Context: ...     in a chat into a tokenizable string.         use_default_system_prompt (`str`, *optional*, defaults to `False`):        ...

[View in documentation](processing_janus.py_docs.md)

