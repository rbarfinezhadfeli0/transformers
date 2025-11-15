# Keywords: processing_video_llama_3.py

**File**: `src/transformers/models/video_llama_3/processing_video_llama_3.py`
**Keywords extracted**: 103

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](processing_video_llama_3.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import MultiModalData, P...

[View in documentation](processing_video_llama_3.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_video_llama_3.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_video_llama_3.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...v...

[View in documentation](processing_video_llama_3.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...t from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_video_llama_3.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_video_llama_3.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_video_llama_3.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_video_llama_3.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...video_utils ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `Union`

Occurrences: 2

Context: ...limitations under the License. from typing import Union  import numpy as np  from ...feature_extraction_u...

[View in documentation](processing_video_llama_3.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: .....utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(__name__)   class V...

[View in documentation](processing_video_llama_3.py_docs.md)

### `VideoLlama3Processor`

Occurrences: 5

Context: ...kwargs": {"return_metadata": True},     }   class VideoLlama3Processor(ProcessorMixin):     r"""     Constructs a VideoL...

[View in documentation](processing_video_llama_3.py_docs.md)

### `VideoLlama3ProcessorKwargs`

Occurrences: 5

Context: ...t   logger = logging.get_logger(__name__)   class VideoLlama3ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_video_llama_3.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...2Tokenizer`]. See the     [`~VideoLlama3Processor.__call__`] and [`~VideoLlama3Processor.decode`] for more i...

[View in documentation](processing_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...sed to convert lists of messages     """      def __init__(self, image_processor=None, tokenizer=None, video...

[View in documentation](processing_video_llama_3.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...eos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwarg...

[View in documentation](processing_video_llama_3.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_video_llama_3.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...n the output. Argument passed to the tokenizer's `batch_decode` method.             clean_up_tokenization_spaces...

[View in documentation](processing_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... The output is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_...

[View in documentation](processing_video_llama_3.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ... The video processor is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...elf, generated_outputs, skip_special_tokens=True, clean_up_tokenization_spaces=False, **kwargs     ):         """         Post-p...

[View in documentation](processing_video_llama_3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...image_token_id", None)             else tokenizer.convert_tokens_to_ids(self.image_token)         )         self.video_to...

[View in documentation](processing_video_llama_3.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ... typing import Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_video_llama_3.py_docs.md)

### `frame_compression_masks`

Occurrences: 2

Context: ... self.video_token in text[i]:                     frame_compression_masks = video_compression_masks[video_index].split(    ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `frame_prompts`

Occurrences: 2

Context: ...x in frame_compression_masks]                     frame_prompts = [                         f"Time {t:.1f}s:" + "...

[View in documentation](processing_video_llama_3.py_docs.md)

### `generated_outputs`

Occurrences: 3

Context: ...ef post_process_image_text_to_text(         self, generated_outputs, skip_special_tokens=True, clean_up_tokenization_...

[View in documentation](processing_video_llama_3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....video_utils import VideoInput   logger = logging.get_logger(__name__)   class VideoLlama3ProcessorKwargs(Proc...

[View in documentation](processing_video_llama_3.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_video_llama_3.py_docs.md)

### `get_number_of_video_patches`

Occurrences: 1

Context: ..._patches = [                 self.video_processor.get_number_of_video_patches(*video_size, videos_kwargs)                 for v...

[View in documentation](processing_video_llama_3.py_docs.md)

### `grid_thw`

Occurrences: 2

Context: ...             num_video_tokens = [                 grid_thw.prod() // merge_size**2                 for grid_...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_grid_thw`

Occurrences: 5

Context: ...rned when `videos` is not `None`.             - **image_grid_thw** -- List of image 3D grid in LLM. Returned when ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_index`

Occurrences: 4

Context: ...place          if images is not None:             image_index = 0             for i in range(len(text)):       ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ..._kwargs,             **kwargs,         )          image_inputs = videos_inputs = {}         if images is not Non...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_merge_sizes`

Occurrences: 4

Context: ..._thw = image_inputs["image_grid_thw"]             image_merge_sizes = image_inputs["image_merge_sizes"]         else:...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_pad`

Occurrences: 1

Context: ...te=None, **kwargs):         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "image_token") else ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ....decode`] for more information.     Args:         image_processor ([`VideoLlama3ImageProcessor`], *optional*):     ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """   ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_token`

Occurrences: 7

Context: ...None, chat_template=None, **kwargs):         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "imag...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...o_token") else tokenizer.video_token         self.image_token_id = (             tokenizer.image_token_id         ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_video_llama_3.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["ima...

[View in documentation](processing_video_llama_3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_i...

[View in documentation](processing_video_llama_3.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_video_llama_3.py_docs.md)

### `inputs`

Occurrences: 3

Context: ...to encode         the text. To prepare the vision inputs, this method forwards the `vision_infos` and `kwa...

[View in documentation](processing_video_llama_3.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `merge_size`

Occurrences: 7

Context: ...deo_tokens = [                 grid_thw.prod() // merge_size**2                 for grid_thw, merge_size in zi...

[View in documentation](processing_video_llama_3.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_frame_tokens`

Occurrences: 2

Context: ...index])                     )                     num_frame_tokens = [x.sum() for x in frame_compression_masks]     ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...*):                 The input sizes formatted as (num_frames, height, width) per each video.         Returns: ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...) or self.image_processor.merge_size              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ... self.image_token in text[i]:                     num_image_tokens = image_grid_thw[image_index].prod() // (image_me...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...es             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches in num_image_pa...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_video_patches`

Occurrences: 2

Context: ...         videos_kwargs.update(kwargs)             num_video_patches = [                 self.video_processor.get_numb...

[View in documentation](processing_video_llama_3.py_docs.md)

### `num_video_tokens`

Occurrences: 5

Context: ...os, **output_kwargs["videos_kwargs"])             num_video_tokens = [                 grid_thw.prod() // merge_size...

[View in documentation](processing_video_llama_3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...der the License. from typing import Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_video_llama_3.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... when `videos` is not `None`.         """         output_kwargs = self._merge_kwargs(             VideoLlama3Proc...

[View in documentation](processing_video_llama_3.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...rned when `images` is not `None`.             - **pixel_values_videos** -- Pixel values of videos to be fed to a model....

[View in documentation](processing_video_llama_3.py_docs.md)

### `post_process_image_text_to_text`

Occurrences: 1

Context: ...    return MultiModalData(**vision_data)      def post_process_image_text_to_text(         self, generated_outputs, skip_special_to...

[View in documentation](processing_video_llama_3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_video_llama_3.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_video_llama_3.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ...ds": False,         },         "videos_kwargs": {"return_metadata": True},     }   class VideoLlama3Processor(Proce...

[View in documentation](processing_video_llama_3.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "videos_kwargs": {"re...

[View in documentation](processing_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... channels-last formats are supported.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...is expected to be a tensor of shape `(batch_size, sequence_length)`                 or `(sequence_length,)`.       ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ge_text_to_text(         self, generated_outputs, skip_special_tokens=True, clean_up_tokenization_spaces=False, **kwarg...

[View in documentation](processing_video_llama_3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_video_llama_3.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_video_llama_3.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](processing_video_llama_3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_video_llama_3.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...          VideoLlama3ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_video_llama_3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Union  import numpy as np  from ...feature...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_compression_mask`

Occurrences: 1

Context: ...         video_compression_masks = videos_inputs["video_compression_mask"].split(num_video_tokens)             if not kwar...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_compression_masks`

Occurrences: 4

Context: ...s["video_merge_sizes"])             ]             video_compression_masks = videos_inputs["video_compression_mask"].split(n...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_grid_thw`

Occurrences: 2

Context: ...rned when `images` is not `None`.             - **video_grid_thw** -- List of video 3D grid in LLM. Returned when ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_index`

Occurrences: 6

Context: ...oken)          if videos is not None:             video_index = 0             for i in range(len(text)):       ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_merge_sizes`

Occurrences: 1

Context: ...p(videos_inputs["video_grid_thw"], videos_inputs["video_merge_sizes"])             ]             video_compression_ma...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_metadata`

Occurrences: 7

Context: ...ot kwargs.get("return_metadata"):                 video_metadata = videos_inputs.pop("video_metadata")            ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_pad`

Occurrences: 1

Context: ...kenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "video_token") else ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_processor`

Occurrences: 5

Context: ...       The tokenizer is a required input.         video_processor ([`VideoLlama3VideoProcessor`], *optional*):     ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_size`

Occurrences: 2

Context: ...self.video_processor.get_number_of_video_patches(*video_size, videos_kwargs)                 for video_size in...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_sizes`

Occurrences: 4

Context: ...get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_token`

Occurrences: 7

Context: ...e_token") else tokenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "vide...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_token_id`

Occurrences: 3

Context: ...s_to_ids(self.image_token)         )         self.video_token_id = (             tokenizer.video_token_id         ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...t, TextInput from ...utils import logging from ...video_utils import VideoInput   logger = logging.get_logger(_...

[View in documentation](processing_video_llama_3.py_docs.md)

### `videos_inputs`

Occurrences: 8

Context: ...      **kwargs,         )          image_inputs = videos_inputs = {}         if images is not None:             i...

[View in documentation](processing_video_llama_3.py_docs.md)

### `videos_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "videos_kwargs": {"return_metadata": True},     }   class VideoL...

[View in documentation](processing_video_llama_3.py_docs.md)

### `vision_data`

Occurrences: 4

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_video_llama_3.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ...pare the vision inputs, this method forwards the `vision_infos` and `kwargs` arguments to         VideoLlama3Ima...

[View in documentation](processing_video_llama_3.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... metadata.fps is None:                     logger.warning_once(                         "VideoLLaMA4 requires fr...

[View in documentation](processing_video_llama_3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_video_llama_3.py_docs.md)

