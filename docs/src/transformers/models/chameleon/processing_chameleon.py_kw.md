# Keywords: processing_chameleon.py

**File**: `src/transformers/models/chameleon/processing_chameleon.py`
**Keywords extracted**: 73

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_chameleon.py_docs.md)

### `ChameleonImageProcessor`

Occurrences: 2

Context: ...onProcessor`] offers all the functionalities of [`ChameleonImageProcessor`] and [`LlamaTokenizerFast`].     See the [`~Cham...

[View in documentation](processing_chameleon.py_docs.md)

### `ChameleonProcessor`

Occurrences: 5

Context: ... "return_tensors": "pt",         },     }   class ChameleonProcessor(ProcessorMixin):     r"""     Constructs a Chamel...

[View in documentation](processing_chameleon.py_docs.md)

### `ChameleonProcessorKwargs`

Occurrences: 3

Context: ...se):     return_for_text_completion: bool   class ChameleonProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_chameleon.py_docs.md)

### `ChameleonTextKwargs`

Occurrences: 2

Context: ..._base import PreTokenizedInput, TextInput   class ChameleonTextKwargs(TextKwargs, total=False):     return_for_text_com...

[View in documentation](processing_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_chameleon.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import (     MultiModalD...

[View in documentation](processing_chameleon.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...ctionalities of [`ChameleonImageProcessor`] and [`LlamaTokenizerFast`].     See the [`~ChameleonProcessor.__call__`] a...

[View in documentation](processing_chameleon.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ... ImageInput from ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     Te...

[View in documentation](processing_chameleon.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_chameleon.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ssor class for Chameleon. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_chameleon.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput   class ChameleonTextKwargs(TextKwargs...

[View in documentation](processing_chameleon.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...processing_utils import (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ...

[View in documentation](processing_chameleon.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...t (     MultiModalData,     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenizati...

[View in documentation](processing_chameleon.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_chameleon.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_chameleon.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class ChameleonTextKwargs(TextKwargs, total=Fal...

[View in documentation](processing_chameleon.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...ta,     ProcessingKwargs,     ProcessorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base im...

[View in documentation](processing_chameleon.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_chameleon.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ext is None and images is None:             raise ValueError("You must provide either text or images")        ...

[View in documentation](processing_chameleon.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...okenizerFast`].     See the [`~ChameleonProcessor.__call__`] and [`~ChameleonProcessor.decode`] for more inf...

[View in documentation](processing_chameleon.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d to indicate image in the text.     """      def __init__(self, image_processor, tokenizer, image_seq_lengt...

[View in documentation](processing_chameleon.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_chameleon.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_chameleon.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_chameleon.py_docs.md)

### `boi_token`

Occurrences: 2

Context: ... self.image_start_token = (             tokenizer.boi_token if hasattr(tokenizer, "boi_token") else "<racm3:b...

[View in documentation](processing_chameleon.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...rn_mm_token_type_ids": False,         },         "common_kwargs": {             "return_tensors": "pt",         }...

[View in documentation](processing_chameleon.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...age_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.image_start_token ...

[View in documentation](processing_chameleon.py_docs.md)

### `eoi_token`

Occurrences: 2

Context: ...hardcode         self.image_end_token = tokenizer.eoi_token if hasattr(tokenizer, "eoi_token") else "<eoss>" ...

[View in documentation](processing_chameleon.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_chameleon.py_docs.md)

### `image_end_token`

Occurrences: 3

Context: ...s for start and end, so can hardcode         self.image_end_token = tokenizer.eoi_token if hasattr(tokenizer, "eoi_...

[View in documentation](processing_chameleon.py_docs.md)

### `image_end_token_id`

Occurrences: 2

Context: ...okens_to_ids(self.image_start_token)         self.image_end_token_id = tokenizer.convert_tokens_to_ids(self.image_end_...

[View in documentation](processing_chameleon.py_docs.md)

### `image_ids`

Occurrences: 2

Context: ..._tokens_to_ids(self.image_end_token)         self.image_ids = [self.image_token_id, self.image_start_token_id...

[View in documentation](processing_chameleon.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ...           prompt_strings.append(sample)          image_inputs = {}         if images is not None:             i...

[View in documentation](processing_chameleon.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor ([`ChameleonImageProcessor`]):             The im...

[View in documentation](processing_chameleon.py_docs.md)

### `image_seq_length`

Occurrences: 6

Context: ...       The tokenizer is a required input.         image_seq_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](processing_chameleon.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_chameleon.py_docs.md)

### `image_start_token`

Occurrences: 3

Context: ...vert_tokens_to_ids(self.image_token)         self.image_start_token = (             tokenizer.boi_token if hasattr(to...

[View in documentation](processing_chameleon.py_docs.md)

### `image_start_token_id`

Occurrences: 2

Context: ...vert_tokens_to_ids(self.image_token)         self.image_start_token_id = tokenizer.convert_tokens_to_ids(self.image_star...

[View in documentation](processing_chameleon.py_docs.md)

### `image_token`

Occurrences: 10

Context: ...  Sequence length of one image embedding.         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_chameleon.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...zer, "image_token") else image_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_chameleon.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_chameleon.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])          return_tensors = output_kwargs["text_...

[View in documentation](processing_chameleon.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         return_f...

[View in documentation](processing_chameleon.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_chameleon.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_chameleon.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_chameleon.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_chameleon.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...ge_seq_length + 2] * len(image_sizes)             num_image_patches = [1] * len(image_sizes)              vision_data...

[View in documentation](processing_chameleon.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...       # add 2 for BOI and EOI tokens             num_image_tokens = [self.image_seq_length + 2] * len(image_sizes) ...

[View in documentation](processing_chameleon.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_chameleon.py_docs.md)

### `one_img_tokens`

Occurrences: 2

Context: ...oken sequence         prompt_strings = []         one_img_tokens = self.image_start_token + (self.image_token * se...

[View in documentation](processing_chameleon.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...You must provide either text or images")          output_kwargs = self._merge_kwargs(             ChameleonProces...

[View in documentation](processing_chameleon.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_chameleon.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import (     MultiModalData,     ProcessingKwargs...

[View in documentation](processing_chameleon.py_docs.md)

### `prompt_strings`

Occurrences: 4

Context: ...en with the expanded image token sequence         prompt_strings = []         one_img_tokens = self.image_start_to...

[View in documentation](processing_chameleon.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_chameleon.py_docs.md)

### `return_for_text_completion`

Occurrences: 5

Context: ...ChameleonTextKwargs(TextKwargs, total=False):     return_for_text_completion: bool   class ChameleonProcessorKwargs(Processing...

[View in documentation](processing_chameleon.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ..."return_for_text_completion": False,             "return_mm_token_type_ids": False,         },         "common_kwargs": {   ...

[View in documentation](processing_chameleon.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...       },         "common_kwargs": {             "return_tensors": "pt",         },     }   class ChameleonProcess...

[View in documentation](processing_chameleon.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...pletion:                 sample += self.tokenizer.sep_token  # special Chameleon treatment to add sep for cha...

[View in documentation](processing_chameleon.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_chameleon.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(prompt_strings, **output_kwargs[...

[View in documentation](processing_chameleon.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ChameleonTextKwargs     _defaults = {         "t...

[View in documentation](processing_chameleon.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...essorMixin,     TextKwargs,     Unpack, ) from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Chame...

[View in documentation](processing_chameleon.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...            ChameleonProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_chameleon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """ Processor class for Chameleon. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_chameleon.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_chameleon.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_chameleon.py_docs.md)

