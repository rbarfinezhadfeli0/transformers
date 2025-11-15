# Keywords: processing_ovis2.py

**File**: `src/transformers/models/ovis2/processing_ovis2.py`
**Keywords extracted**: 57

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...l, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_ovis2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_ovis2.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_ovis2.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_ovis2.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...imitations under the License.  from typing import Optional, Union  from ...feature_extraction_utils import B...

[View in documentation](processing_ovis2.py_docs.md)

### `Ovis2Processor`

Occurrences: 5

Context: ...     },         "image_kwargs": {},     }   class Ovis2Processor(ProcessorMixin):     r"""     Constructs a Ovis2 ...

[View in documentation](processing_ovis2.py_docs.md)

### `Ovis2ProcessorKwargs`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class Ovis2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_ovis2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_ovis2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...ards all its arguments to Qwen2TokenizerFast's [`~PreTrainedTokenizer.batch_decode`]. Please         refer to the docst...

[View in documentation](processing_ovis2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_ovis2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_ovis2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_ovis2.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_ovis2.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_ovis2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...en2TokenizerFast`]. See the     [`~Ovis2Processor.__call__`] and [`~Ovis2Processor.decode`] for more informa...

[View in documentation](processing_ovis2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...sed for each image in the input.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_ovis2.py_docs.md)

### `_expand_image_tokens`

Occurrences: 2

Context: ...uts.pop("grids").tolist()             text = self._expand_image_tokens(text, image_grids)          text_inputs = self.to...

[View in documentation](processing_ovis2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_ovis2.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...nd(sample)         return processed_text      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_ovis2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_ovis2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...image_token_id", None)             else tokenizer.convert_tokens_to_ids(self.image_token)         )         super().__ini...

[View in documentation](processing_ovis2.py_docs.md)

### `decode`

Occurrences: 4

Context: ...`~Ovis2Processor.__call__`] and [`~Ovis2Processor.decode`] for more information.      Args:         image_...

[View in documentation](processing_ovis2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nse.  from typing import Optional, Union  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_ovis2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class Ovis2ProcessorKwargs(Processing...

[View in documentation](processing_ovis2.py_docs.md)

### `grid_index`

Occurrences: 3

Context: ...int]],     ):         processed_text = []         grid_index = 0         for sample in text:             while...

[View in documentation](processing_ovis2.py_docs.md)

### `image_grids`

Occurrences: 2

Context: ...es, **output_kwargs["images_kwargs"])             image_grids = image_inputs.pop("grids").tolist()             ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...provide a string, or a list of strings")          image_inputs = {}          if images is not None:             ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_kwargs`

Occurrences: 1

Context: ...            "padding": False,         },         "image_kwargs": {},     }   class Ovis2Processor(ProcessorMixin...

[View in documentation](processing_ovis2.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`Ovis2ImageProcessor`], *optional*):           ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_seq_length`

Occurrences: 6

Context: ...cial token used to denote image location.         image_seq_length (`int`, *optional*, defaults to 256):            ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...rned when `images` is not `None`.             - **image_sizes** -- Size of each image that will be used to unpa...

[View in documentation](processing_ovis2.py_docs.md)

### `image_token`

Occurrences: 7

Context: ...     in a chat into a tokenizable string.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...zer, "image_token") else image_token         self.image_token_id = (             tokenizer.image_token_id         ...

[View in documentation](processing_ovis2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_ovis2.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])             image_grids = image_inputs.pop("gr...

[View in documentation](processing_ovis2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if isin...

[View in documentation](processing_ovis2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_ovis2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_ovis2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class O...

[View in documentation](processing_ovis2.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_ovis2.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ...when `images` is not `None`.         """          output_kwargs = self._merge_kwargs(             Ovis2ProcessorK...

[View in documentation](processing_ovis2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_ovis2.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...],         grids: list[list[int]],     ):         processed_text = []         grid_index = 0         for sample in...

[View in documentation](processing_ovis2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_ovis2.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_ovis2.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...._expand_image_tokens(text, image_grids)          text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_ovis2.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,         },     ...

[View in documentation](processing_ovis2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_ovis2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             Ovis2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_ovis2.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_ovis2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  from ...feature_extractio...

[View in documentation](processing_ovis2.py_docs.md)

