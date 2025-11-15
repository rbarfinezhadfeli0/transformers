# Keywords: processing_cohere2_vision.py

**File**: `src/transformers/models/cohere2_vision/processing_cohere2_vision.py`
**Keywords extracted**: 78

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...structs a Cohere2Vision processor which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer i...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `Cohere2VisionProcessor`

Occurrences: 4

Context: ..._token_type_ids": False,         },     }   class Cohere2VisionProcessor(ProcessorMixin):     r"""     Constructs a Cohere...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `Cohere2VisionProcessorKwargs`

Occurrences: 4

Context: ..._base import PreTokenizedInput, TextInput   class Cohere2VisionProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import MultiModalData, P...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_cohere2_vision.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Cohere2VisionProcessorKwargs(P...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):       ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 5

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...or which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer into a single processor that inherits...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class Cohere2VisionProcessorKwargs(ProcessingKw...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   """         if text is None:             raise ValueError("You have to specify text.")         elif not isi...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...unctionalities. See the [`~Cohere2VisionProcessor.__call__`] and [`~Cohere2VisionProcessor.decode`] for more...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...age_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...    return MultiModalData(**vision_data)      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `batch_num_patches`

Occurrences: 2

Context: ...es, **output_kwargs["images_kwargs"])             batch_num_patches = iter(image_inputs.pop("num_patches"))          ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `boi_token`

Occurrences: 4

Context: ...ze = self.image_processor.patch_size         self.boi_token = tokenizer.boi_token         self.eoi_token = to...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...mage_token_id          self.image_ids = tokenizer.convert_tokens_to_ids(             [                 self.image_token, ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `decode`

Occurrences: 4

Context: ...rocessor.__call__`] and [`~Cohere2VisionProcessor.decode`] for more information.     Args:         image_p...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `eoi_token`

Occurrences: 4

Context: ...self.boi_token = tokenizer.boi_token         self.eoi_token = tokenizer.eoi_token         self.image_token = ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_ids`

Occurrences: 2

Context: ...token_id = tokenizer.image_token_id          self.image_ids = tokenizer.convert_tokens_to_ids(             [ ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...args,         )          # Process images         image_inputs = {}         if images is not None:             i...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ....decode`] for more information.     Args:         image_processor ([`AutoImageProcessor`], *optional*):            ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...self.eoi_token = tokenizer.eoi_token         self.image_token = tokenizer.image_token         self.img_line_bre...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...ken = tokenizer.img_line_break_token         self.image_token_id = tokenizer.image_token_id          self.image_id...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             batch_num_patches = iter(image_inp...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `img_line_break_token`

Occurrences: 5

Context: ....image_token = tokenizer.image_token         self.img_line_break_token = tokenizer.img_line_break_token         self.ima...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `img_patches_per_tile`

Occurrences: 3

Context: ...hes = next(batch_num_patches)                     img_patches_per_tile = int(self.patch_size**2)                      im...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `img_string`

Occurrences: 5

Context: ...le = int(self.patch_size**2)                      img_string = f"{self.boi_token}"                     for idx...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          # Proce...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...        images_kwargs.update(kwargs)              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...n_per_patch = int(self.patch_size**2)             num_image_tokens = [                 2 + sum(token_per_patch + 1 f...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...       batch_num_patches = iter(image_inputs.pop("num_patches"))             processed_text = []             fo...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ense.  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...list, tuple)):             text = [text]          output_kwargs = self._merge_kwargs(             Cohere2VisionPr...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "padding_side": "left",             "padding": True,           ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...nizer, chat_template=chat_template)          self.patch_size = self.image_processor.patch_size         self.bo...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...iter(image_inputs.pop("num_patches"))             processed_text = []             for sample in text:             ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ..."left",             "padding": True,             "return_mm_token_type_ids": False,         },     }   class Cohere2VisionPr...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ambiguity with a batch of sequences).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...atchFeature(data={**text_inputs, **image_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `text_inputs`

Occurrences: 5

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding_side": "left",          ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `token_per_patch`

Occurrences: 2

Context: ...ge_size in image_sizes             ]              token_per_patch = int(self.patch_size**2)             num_image_t...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Coher...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...        Cohere2VisionProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_cohere2_vision.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_cohere2_vision.py_docs.md)

