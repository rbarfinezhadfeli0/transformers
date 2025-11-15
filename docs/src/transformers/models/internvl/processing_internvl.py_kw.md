# Keywords: processing_internvl.py

**File**: `src/transformers/models/internvl/processing_internvl.py`
**Keywords extracted**: 114

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...  Constructs a InternVL processor which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer i...

[View in documentation](processing_internvl.py_docs.md)

### `AutoVideoProcessor`

Occurrences: 1

Context: ...r is a required input.         video_processor ([`AutoVideoProcessor`], *optional*):             The video processor i...

[View in documentation](processing_internvl.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...umpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput, concatenat...

[View in documentation](processing_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_internvl.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, concatenate_list, make_flat_list_of_images from ...

[View in documentation](processing_internvl.py_docs.md)

### `InternVLProcessor`

Occurrences: 4

Context: ... "return_tensors": "pt",         },     }   class InternVLProcessor(ProcessorMixin):     r"""     Constructs a Intern...

[View in documentation](processing_internvl.py_docs.md)

### `InternVLProcessorKwargs`

Occurrences: 4

Context: ...put from ...video_utils import VideoInput   class InternVLProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_internvl.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...at_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_internvl.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_internvl.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](processing_internvl.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...video_utils import VideoInput ...

[View in documentation](processing_internvl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):       ...

[View in documentation](processing_internvl.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](processing_internvl.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...or which wraps a [`AutoImageProcessor`] and     [`PretrainedTokenizerFast`] tokenizer into a single processor that inherits...

[View in documentation](processing_internvl.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...s from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_internvl.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_internvl.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_internvl.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...rch             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_internvl.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...video_utils import VideoInput   class Int...

[View in documentation](processing_internvl.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...   """         if text is None:             raise ValueError("You have to specify text.")          output_kwar...

[View in documentation](processing_internvl.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...enizedInput, TextInput from ...video_utils import VideoInput   class InternVLProcessorKwargs(ProcessingKwargs,...

[View in documentation](processing_internvl.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...zer functionalities. See the [`~InternVLProcessor.__call__`] and [`~InternVLProcessor.decode`] for more info...

[View in documentation](processing_internvl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... chat into a tokenizable string.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_internvl.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...eos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](processing_internvl.py_docs.md)

### `_insert_media_placeholders`

Occurrences: 2

Context: ..., chat_template=chat_template, **kwargs)      def _insert_media_placeholders(         self,         text: list[str],         i...

[View in documentation](processing_internvl.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](processing_internvl.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_internvl.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...eo_inputs.pop("pixel_values_videos")              batch_size, num_frames, *_ = video_pixel_values.shape       ...

[View in documentation](processing_internvl.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...tch_size) ** 2 * (config.scale_factor**2)         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_internvl.py_docs.md)

### `concatenate_list`

Occurrences: 2

Context: ...tchFeature from ...image_utils import ImageInput, concatenate_list, make_flat_list_of_images from ...processing_util...

[View in documentation](processing_internvl.py_docs.md)

### `context_image_token`

Occurrences: 1

Context: ...age_token_id         self.image_token = tokenizer.context_image_token         self.video_token = tokenizer.video_token ...

[View in documentation](processing_internvl.py_docs.md)

### `context_image_token_id`

Occurrences: 1

Context: ...deo_token         self.image_token_id = tokenizer.context_image_token_id         self.image_ids = [self.image_token_id, se...

[View in documentation](processing_internvl.py_docs.md)

### `crop_to_patches`

Occurrences: 3

Context: ...       },         "images_kwargs": {             "crop_to_patches": True,         },         "videos_kwargs": {    ...

[View in documentation](processing_internvl.py_docs.md)

### `current_patch_index`

Occurrences: 3

Context: ...e flexible for future updates                     current_patch_index = video_patch_indices[video_index]               ...

[View in documentation](processing_internvl.py_docs.md)

### `end_image_token`

Occurrences: 4

Context: ..._token = tokenizer.start_image_token         self.end_image_token = tokenizer.end_image_token         self.start_im...

[View in documentation](processing_internvl.py_docs.md)

### `end_image_token_id`

Occurrences: 3

Context: ..._id = tokenizer.start_image_token_id         self.end_image_token_id = tokenizer.end_image_token_id         self.image...

[View in documentation](processing_internvl.py_docs.md)

### `end_index`

Occurrences: 4

Context: ... 1] if image_index > 0 else 0                     end_index = image_num_patches_indices[image_index]         ...

[View in documentation](processing_internvl.py_docs.md)

### `end_patch_index`

Occurrences: 3

Context: ...eo_patch_indices[video_index]                     end_patch_index = video_patch_indices[video_index + 1]           ...

[View in documentation](processing_internvl.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t None:             images = self.image_processor.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](processing_internvl.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](processing_internvl.py_docs.md)

### `image_ids`

Occurrences: 2

Context: ...d = tokenizer.context_image_token_id         self.image_ids = [self.image_token_id, self.start_image_token_id...

[View in documentation](processing_internvl.py_docs.md)

### `image_index`

Occurrences: 9

Context: ...ng track of the patches used.         """         image_index = 0         video_index = 0         processed_tex...

[View in documentation](processing_internvl.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ...es = make_flat_list_of_images(images)             image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](processing_internvl.py_docs.md)

### `image_num_patches`

Occurrences: 6

Context: ...pixel_values,         video_pixel_values,         image_num_patches: list[int],         video_num_patches: list[int],...

[View in documentation](processing_internvl.py_docs.md)

### `image_num_patches_indices`

Occurrences: 6

Context: ...t],         video_num_patches: list[int],         image_num_patches_indices: np.ndarray,         video_num_patches_indices: n...

[View in documentation](processing_internvl.py_docs.md)

### `image_pixel_values`

Occurrences: 5

Context: ...s(         self,         text: list[str],         image_pixel_values,         video_pixel_values,         image_num_pa...

[View in documentation](processing_internvl.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_internvl.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ....decode`] for more information.     Args:         image_processor ([`AutoImageProcessor`], *optional*):            ...

[View in documentation](processing_internvl.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_internvl.py_docs.md)

### `image_seq_length`

Occurrences: 8

Context: ... The video processor is a required input.         image_seq_length (`int`, *optional*, defaults to 256):            ...

[View in documentation](processing_internvl.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...t so that:             image_seq_length = (config.image_size // config.patch_size) ** 2 * (config.scale_factor...

[View in documentation](processing_internvl.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](processing_internvl.py_docs.md)

### `image_token`

Occurrences: 7

Context: ...en_id = tokenizer.end_image_token_id         self.image_token = tokenizer.context_image_token         self.vide...

[View in documentation](processing_internvl.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ....video_token = tokenizer.video_token         self.image_token_id = tokenizer.context_image_token_id         self.i...

[View in documentation](processing_internvl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput, concatenate_list, make_flat_li...

[View in documentation](processing_internvl.py_docs.md)

### `image_video_patches`

Occurrences: 7

Context: ...deo_index = 0         processed_text = []         image_video_patches = []         replace_strings = []         # Suppo...

[View in documentation](processing_internvl.py_docs.md)

### `image_videos_inputs`

Occurrences: 3

Context: ...alues = video_pixel_values.flatten(0, 1)          image_videos_inputs = {}         if images is not None or videos is n...

[View in documentation](processing_internvl.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "images_kwargs": {             "crop_to_patches": True,         ...

[View in documentation](processing_internvl.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if not ...

[View in documentation](processing_internvl.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_internvl.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_internvl.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ....image_utils import ImageInput, concatenate_list, make_flat_list_of_images from ...processing_utils import MultiModalData, P...

[View in documentation](processing_internvl.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](processing_internvl.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_internvl.py_docs.md)

### `multi_page`

Occurrences: 1

Context: ...s which depends on the `format`, `box`, `color`, `multi_page` and         `crop_to_patches` arguments. To prep...

[View in documentation](processing_internvl.py_docs.md)

### `new_prompt`

Occurrences: 15

Context: ...e prompts         for prompt in text:             new_prompt = prompt             while self.image_token in ne...

[View in documentation](processing_internvl.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ...p("pixel_values_videos")              batch_size, num_frames, *_ = video_pixel_values.shape             num_fr...

[View in documentation](processing_internvl.py_docs.md)

### `num_frames_per_video`

Occurrences: 4

Context: ...frames, *_ = video_pixel_values.shape             num_frames_per_video = np.full(batch_size, num_frames)             num...

[View in documentation](processing_internvl.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...        images_kwargs.update(kwargs)              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](processing_internvl.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...       # Add 2 for BOI and EOI tokens             num_image_tokens = [2 + (self.image_seq_length * num_patches) for ...

[View in documentation](processing_internvl.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...orrect number of image tokens                     num_patches = list(video_num_patches[current_patch_index:end_...

[View in documentation](processing_internvl.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ense.  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Batc...

[View in documentation](processing_internvl.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... ValueError("You have to specify text.")          output_kwargs = self._merge_kwargs(             InternVLProcess...

[View in documentation](processing_internvl.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "padding_side": "left",             "return_mm_token_type_ids":...

[View in documentation](processing_internvl.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...  image_seq_length = (config.image_size // config.patch_size) ** 2 * (config.scale_factor**2)         chat_tem...

[View in documentation](processing_internvl.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_internvl.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...           video_pixel_values = video_inputs.pop("pixel_values_videos")              batch_size, num_frames, *_ = video...

[View in documentation](processing_internvl.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...  image_index = 0         video_index = 0         processed_text = []         image_video_patches = []         rep...

[View in documentation](processing_internvl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...oncatenate_list, make_flat_list_of_images from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](processing_internvl.py_docs.md)

### `replace_str`

Occurrences: 2

Context: ...le "<placeholder>" in new_prompt:                 replace_str = replace_strings.pop(0)                 new_prom...

[View in documentation](processing_internvl.py_docs.md)

### `replace_strings`

Occurrences: 4

Context: ...ext = []         image_video_patches = []         replace_strings = []         # Support interleaved image and vide...

[View in documentation](processing_internvl.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_internvl.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...             "padding_side": "left",             "return_mm_token_type_ids": False,         },         "images_kwargs": {   ...

[View in documentation](processing_internvl.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...       },         "videos_kwargs": {             "return_tensors": "pt",         },     }   class InternVLProcesso...

[View in documentation](processing_internvl.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...g.image_size // config.patch_size) ** 2 * (config.scale_factor**2)         chat_template (`str`, *optional*): A ...

[View in documentation](processing_internvl.py_docs.md)

### `start_image_token`

Occurrences: 4

Context: ....image_seq_length = image_seq_length         self.start_image_token = tokenizer.start_image_token         self.end_im...

[View in documentation](processing_internvl.py_docs.md)

### `start_image_token_id`

Occurrences: 3

Context: ...ge_token = tokenizer.end_image_token         self.start_image_token_id = tokenizer.start_image_token_id         self.end...

[View in documentation](processing_internvl.py_docs.md)

### `start_index`

Occurrences: 4

Context: ...sponding to the current image                     start_index = image_num_patches_indices[image_index - 1] if i...

[View in documentation](processing_internvl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ture(data={**text_inputs, **image_videos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](processing_internvl.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...s"].pop("return_mm_token_type_ids", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_internvl.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding_side": "left",          ...

[View in documentation](processing_internvl.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...video...

[View in documentation](processing_internvl.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             InternVLProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_internvl.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...inputs to `pixel_values` before returning         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](processing_internvl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_internvl.py_docs.md)

### `video_index`

Occurrences: 7

Context: ...used.         """         image_index = 0         video_index = 0         processed_text = []         image_vid...

[View in documentation](processing_internvl.py_docs.md)

### `video_inputs`

Occurrences: 2

Context: ...args = output_kwargs["videos_kwargs"]             video_inputs = self.video_processor(videos=videos, **video_kwa...

[View in documentation](processing_internvl.py_docs.md)

### `video_kwargs`

Occurrences: 2

Context: ...y([0])         if videos is not None:             video_kwargs = output_kwargs["videos_kwargs"]             vide...

[View in documentation](processing_internvl.py_docs.md)

### `video_num_patches`

Occurrences: 6

Context: ...es,         image_num_patches: list[int],         video_num_patches: list[int],         image_num_patches_indices: np...

[View in documentation](processing_internvl.py_docs.md)

### `video_num_patches_indices`

Occurrences: 8

Context: ...   image_num_patches_indices: np.ndarray,         video_num_patches_indices: np.ndarray,         video_patch_indices: np.ndar...

[View in documentation](processing_internvl.py_docs.md)

### `video_patch_indices`

Occurrences: 8

Context: ...   video_num_patches_indices: np.ndarray,         video_patch_indices: np.ndarray,     ):         """         Processes...

[View in documentation](processing_internvl.py_docs.md)

### `video_pixel_values`

Occurrences: 8

Context: ...t: list[str],         image_pixel_values,         video_pixel_values,         image_num_patches: list[int],         vi...

[View in documentation](processing_internvl.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...       The tokenizer is a required input.         video_processor ([`AutoVideoProcessor`], *optional*):            ...

[View in documentation](processing_internvl.py_docs.md)

### `video_prompt`

Occurrences: 2

Context: ...patch_index:end_patch_index])                     video_prompt = "\n".join(                         f"Frame{i + ...

[View in documentation](processing_internvl.py_docs.md)

### `video_token`

Occurrences: 6

Context: ...oken = tokenizer.context_image_token         self.video_token = tokenizer.video_token         self.image_token_...

[View in documentation](processing_internvl.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._base import PreTokenizedInput, TextInput from ...video_utils import VideoInput   class InternVLProcessorKwargs...

[View in documentation](processing_internvl.py_docs.md)

### `videos_kwargs`

Occurrences: 2

Context: ...     "crop_to_patches": True,         },         "videos_kwargs": {             "return_tensors": "pt",         }...

[View in documentation](processing_internvl.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](processing_internvl.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](processing_internvl.py_docs.md)

