# Keywords: processing_qwen2_5_vl.py

**File**: `src/transformers/models/qwen2_5_vl/processing_qwen2_5_vl.py`
**Keywords extracted**: 97

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import MultiModalData, P...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...video_utils import VideoInput ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLProcessor`

Occurrences: 5

Context: ...kwargs": {"return_metadata": True},     }   class Qwen2_5_VLProcessor(ProcessorMixin):     r"""     Constructs a Qwen2....

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLProcessorKwargs`

Occurrences: 5

Context: ...put from ...video_utils import VideoInput   class Qwen2_5_VLProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...video_utils import VideoInput   class Qwe...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...p in fps]             else:                 raise ValueError(                     f"The length of fps ({len(fp...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...enizedInput, TextInput from ...video_utils import VideoInput   class Qwen2_5_VLProcessorKwargs(ProcessingKwarg...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...kenizerFast`]. See the     [`~Qwen2_5_VLProcessor.__call__`] and [`~Qwen2_5_VLProcessor.decode`] for more in...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(self, image_processor=None, tokenizer=None, video...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...eos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwarg...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...n the output. Argument passed to the tokenizer's `batch_decode` method.             clean_up_tokenization_spaces...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... The output is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ... The video processor is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...elf, generated_outputs, skip_special_tokens=True, clean_up_tokenization_spaces=False, **kwargs     ):         """         Post-p...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...image_token_id", None)             else tokenizer.convert_tokens_to_ids(self.image_token)         )         self.video_to...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...ef post_process_image_text_to_text(         self, generated_outputs, skip_special_tokens=True, clean_up_tokenization_...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `get_number_of_video_patches`

Occurrences: 1

Context: ..._patches = [                 self.video_processor.get_number_of_video_patches(*video_size, videos_kwargs)                 for v...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 4

Context: ...rned when `videos` is not `None`.             - **image_grid_thw** -- List of image 3D grid in LLM. Returned when ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ..._kwargs,             **kwargs,         )          image_inputs = videos_inputs = {}         if images is not Non...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_pad`

Occurrences: 1

Context: ...te=None, **kwargs):         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "image_token") else ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ....decode`] for more information.     Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """   ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_token`

Occurrences: 7

Context: ...None, chat_template=None, **kwargs):         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "imag...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...o_token") else tokenizer.video_token         self.image_token_id = (             tokenizer.image_token_id         ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["ima...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_i...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `merge_length`

Occurrences: 4

Context: ...-place         if images is not None:             merge_length = self.image_processor.merge_size**2             ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `merge_size`

Occurrences: 7

Context: ...:             merge_length = self.image_processor.merge_size**2             index = 0             for i in ran...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `names_from_processor`

Occurrences: 2

Context: ... = self.video_processor.model_input_names         names_from_processor = list(             dict.fromkeys(tokenizer_input...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...*):                 The input sizes formatted as (num_frames, height, width) per each video.         Returns: ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...) or self.image_processor.merge_size              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ... self.image_token in text[i]:                     num_image_tokens = image_grid_thw[index].prod() // merge_length   ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...es             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches in num_image_pa...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `num_video_patches`

Occurrences: 2

Context: ...         videos_kwargs.update(kwargs)             num_video_patches = [                 self.video_processor.get_numb...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `num_video_tokens`

Occurrences: 5

Context: ... self.video_token in text[i]:                     num_video_tokens = video_grid_thw[index].prod() // merge_length   ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ense.  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... when `videos` is not `None`.         """         output_kwargs = self._merge_kwargs(             Qwen2_5_VLProce...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...rned when `images` is not `None`.             - **pixel_values_videos** -- Pixel values of videos to be fed to a model....

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...    return MultiModalData(**vision_data)      def post_process_image_text_to_text(         self, generated_outputs, skip_special_to...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ...ds": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Qwen2_5_VLProcessor(Proces...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "videos_kwargs": {"re...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... channels-last formats are supported.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `sampled_fps`

Occurrences: 1

Context: ...ts["video_metadata"]              fps = [metadata.sampled_fps for metadata in video_metadata]              if i...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `second_per_grid_ts`

Occurrences: 6

Context: ...rned when `videos` is not `None`.             - **second_per_grid_ts** -- List of video seconds per time grid. Returne...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_length,)`.       ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ge_text_to_text(         self, generated_outputs, skip_special_tokens=True, clean_up_tokenization_spaces=False, **kwarg...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 2

Context: ...       second_per_grid_ts = [self.video_processor.temporal_patch_size / fps] * len(video_grid_thw)             elif has...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...s"].pop("return_mm_token_type_ids", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...video...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...           Qwen2_5_VLProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 8

Context: ...rned when `images` is not `None`.             - **video_grid_thw** -- List of video 3D grid in LLM. Returned when ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_metadata`

Occurrences: 5

Context: ...ot kwargs.get("return_metadata"):                 video_metadata = videos_inputs.pop("video_metadata")            ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_pad`

Occurrences: 1

Context: ...kenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "video_token") else ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_processor`

Occurrences: 9

Context: ...       The tokenizer is a required input.         video_processor ([`Qwen2_5_VLVideoProcessor`], *optional*):      ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_processor_input_names`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         video_processor_input_names = self.video_processor.model_input_names         ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_size`

Occurrences: 2

Context: ...self.video_processor.get_number_of_video_patches(*video_size, videos_kwargs)                 for video_size in...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_sizes`

Occurrences: 4

Context: ...get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_token`

Occurrences: 7

Context: ...e_token") else tokenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "vide...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_token_id`

Occurrences: 3

Context: ...s_to_ids(self.image_token)         )         self.video_token_id = (             tokenizer.video_token_id         ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._base import PreTokenizedInput, TextInput from ...video_utils import VideoInput   class Qwen2_5_VLProcessorKwar...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `videos_inputs`

Occurrences: 7

Context: ...      **kwargs,         )          image_inputs = videos_inputs = {}         if images is not None:             i...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `videos_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Qwen2_...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `vision_data`

Occurrences: 4

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ...pare the vision inputs, this method forwards the `vision_infos` and `kwargs` arguments to         Qwen2VLImagePr...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_qwen2_5_vl.py_docs.md)

