# Keywords: processing_deepseek_vl_hybrid.py

**File**: `src/transformers/models/deepseek_vl_hybrid/processing_deepseek_vl_hybrid.py`
**Keywords extracted**: 53

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...Union  from ...image_processing_utils_fast import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridProcessor`

Occurrences: 5

Context: ..._kwargs": {"return_tensors": "pt"},     }   class DeepseekVLHybridProcessor(ProcessorMixin):     r"""     Constructs a Deepse...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridProcessorKwargs`

Occurrences: 3

Context: ..._base import PreTokenizedInput, TextInput   class DeepseekVLHybridProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...st import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 6

Context: ...ities of [`DeepseekVLHybridImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~DeepseekVLHybridProcessor.__cal...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...imitations under the License.  from typing import Optional, Union  from ...image_processing_utils_fast impor...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class DeepseekVLHybridProcessorKwarg...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...ards all its arguments to LlamaTokenizerFast's [`~PreTrainedTokenizer.batch_decode`]. Please         refer to the docst...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class DeepseekVLHybridProcessorKwargs(Processin...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ext is None and images is None:             raise ValueError("You must specify either text or images.")       ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...rFast`]. See the     [`~DeepseekVLHybridProcessor.__call__`] and [`~DeepseekVLHybridProcessor.decode`] for m...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...isual content in text sequences.     """      def __init__(         self,         image_processor,         t...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...          return BatchFeature(data=data)      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "text_kwargs": {"padding": False},         "common_kwargs": {"return_tensors": "pt"},     }   class Deepsee...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `decode`

Occurrences: 4

Context: ...essor.__call__`] and [`~DeepseekVLHybridProcessor.decode`] for more information.      Args:         image_...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `deepseek_vl_hybrid`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_pixel_values`

Occurrences: 2

Context: ...lues"] = inputs["pixel_values"]             data["high_res_pixel_values"] = inputs["high_res_pixel_values"]          retu...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...nse.  from typing import Optional, Union  from ...image_processing_utils_fast import BatchFeature from ...image_utils import Im...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`DeepseekVLHybridImageProcessor`]):            ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...        num_image_tokens=576,     ):         self.image_token = tokenizer.image_token         self.num_image_to...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...processing_utils_fast import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])             data["pixel_values"] = inputs["pix...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...essorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )         if text is None and i...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not             `None`).       ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `modular_deepseek_vl_hybrid`

Occurrences: 2

Context: ...d from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do NOT edit this file manuall...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ...     in a chat into a tokenizable string.         num_image_tokens (`int`, *optional*, defaults to 576):            ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `one_img_tokens`

Occurrences: 2

Context: ...of strings")          prompt_strings = []         one_img_tokens = self.image_token * self.num_image_tokens       ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             DeepseekVLHybri...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...text` is not             `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...provide a string, or a list of strings")          prompt_strings = []         one_img_tokens = self.image_token * ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ld be attended to by the model (when             `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...": {"padding": False},         "common_kwargs": {"return_tensors": "pt"},     }   class DeepseekVLHybridProcessor(...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {"padding": False},         "common_kwargs": {"...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class Deeps...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             DeepseekVLHybridProcessorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )   ...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  from ...image_processing_...

[View in documentation](processing_deepseek_vl_hybrid.py_docs.md)

