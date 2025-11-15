# Keywords: processing_qwen3_omni_moe.py

**File**: `src/transformers/models/qwen3_omni_moe/processing_qwen3_omni_moe.py`
**Keywords extracted**: 118

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import AudioInput from ...feature_extraction_utils import BatchFeat...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...udioInput from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...s under the License. import re from typing import Optional, Union  import numpy as np  from ...audio_utils i...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, VideosKwargs from ...tokenizatio...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, VideosKwargs from ...tokenization_utils_base imp...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeProcessor`

Occurrences: 5

Context: ...hs // 100) * 13     return output_lengths   class Qwen3OmniMoeProcessor(ProcessorMixin):     r"""     Constructs a Qwen2....

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeProcessorKwargs`

Occurrences: 2

Context: ...osition_id_per_seconds: Union[int, float]   class Qwen3OmniMoeProcessorKwargs(ProcessingKwargs, total=False):     videos_kwargs...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...deosKwargs from ...tokenization_utils_base import TextInput from ...video_utils import VideoInput, make_batch...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  """          if text is None:             raise ValueError("You need to specify either a `text` input to pro...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ..._base import TextInput from ...video_utils import VideoInput, make_batched_videos   # Redefine kwargs for vide...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ...ng_utils import ProcessingKwargs, ProcessorMixin, VideosKwargs from ...tokenization_utils_base import TextInput ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 4

Context: ...e functionalities of [`Qwen2VLImageProcessor`], [`WhisperFeatureExtractor`], and [`Qwen2TokenizerFast`]. See the     [`~Qwe...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...nizerFast`]. See the     [`~Qwen3OmniMoeProcessor.__call__`] and [`~Qwen3OmniMoeProcessor.decode`] for more ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e default chat template is used.     """      def __init__(         self, image_processor=None, video_proces...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...urn_attention_mask": True,         },     }   def _get_feat_extract_output_lengths(input_lengths):     """     Computes the output l...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `_iter`

Occurrences: 2

Context: ...hunk in `token_indices`.         """          def _iter():             i, start_idx = 0, 0  # skip bos to...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ..._indices))          return list(_iter())      def apply_chat_template(self, conversations, chat_template=None, **kwargs...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ntion_mask"] = audio_inputs.pop(                 "attention_mask"             )  # rename feature_attention_mask t...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_bos_token`

Occurrences: 3

Context: ...en = self.tokenizer.vision_eos_token         self.audio_bos_token = self.tokenizer.audio_bos_token         self.aud...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_data_index`

Occurrences: 6

Context: ...     )                          video_data_index, audio_data_index = 0, 0                         placeholder_string...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_eos_token`

Occurrences: 3

Context: ...ken = self.tokenizer.audio_bos_token         self.audio_eos_token = self.tokenizer.audio_eos_token      def __call_...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_inputs`

Occurrences: 8

Context: ..., 1.0)          if audio is not None:             audio_inputs = self.feature_extractor(audio, **output_kwargs["...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_kwargs`

Occurrences: 2

Context: ...768 * 32 * 32,             },         },         "audio_kwargs": {             "sampling_rate": 16000,          ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_lengths`

Occurrences: 6

Context: ...eatures to prevent conflicts later on             audio_lengths = iter(_get_feat_extract_output_lengths(audio_inp...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_placeholder`

Occurrences: 4

Context: ...     sample = sample.replace(self.audio_token, "<|audio_placeholder|>" * next(audio_lengths), 1)                 elif...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_token`

Occurrences: 6

Context: ...e_token = self.tokenizer.image_token         self.audio_token = self.tokenizer.audio_token         self.video_t...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_token_indices`

Occurrences: 5

Context: ...                    else:                         audio_token_indices = np.arange(next(audio_lengths))                 ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...audio_utils import AudioInput from ...feature_extraction_util...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `broadcast_to`

Occurrences: 1

Context: ...                         video_token_indices = np.broadcast_to(                             video_token_indices,...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `chat_template`

Occurrences: 6

Context: ...tional*):             The text tokenizer.         chat_template (`Optional[str]`, *optional*):             The Ji...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `class`

Occurrences: 4

Context: ...g omni # and does not use them in video processor class class Qwen3OmniMoeVideosKwargs(VideosKwargs, tota...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `curr_video_grid_thw`

Occurrences: 4

Context: ...ange(next(audio_lengths))                         curr_video_grid_thw = next(video_grid_thw)                         he...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `current_chunk`

Occurrences: 3

Context: ...i, start_idx = 0, 0  # skip bos token             current_chunk = 1             while i < len(token_indices):  # ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `feat_lengths`

Occurrences: 2

Context: ...    input_lengths_leave = input_lengths % 100     feat_lengths = (input_lengths_leave - 1) // 2 + 1     output_l...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `feature_attention_mask`

Occurrences: 4

Context: ...kwargs["audio_kwargs"])             audio_inputs["feature_attention_mask"] = audio_inputs.pop(                 "attention_...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...np  from ...audio_utils import AudioInput from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...ional*):             The video processor.         feature_extractor ([`WhisperFeatureExtractor`], *optional*):       ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `get_chunked_index`

Occurrences: 1

Context: ...nd(sample)         return processed_text      def get_chunked_index(self, token_indices: np.ndarray, tokens_per_chunk...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 6

Context: ...es, **output_kwargs["images_kwargs"])             image_grid_thw = iter(images_inputs["image_grid_thw"])         e...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_placeholder`

Occurrences: 2

Context: ...     sample = sample.replace(self.image_token, "<|image_placeholder|>" * image_seq_length, 1)                 elif sp...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ... self.feature_extractor.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...al_token == self.image_token:                     image_seq_length = next(image_grid_thw).prod() // merge_length_ima...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...enizer, chat_template=chat_template)         self.image_token = self.tokenizer.image_token         self.audio_t...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `images_inputs`

Occurrences: 4

Context: ...r([])          if images is not None:             images_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = iter(images_input...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          seconds...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...vent conflicts later on             audio_inputs["input_features"] = audio_inputs.pop(                 "input_feat...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `input_lengths`

Occurrences: 3

Context: ...  },     }   def _get_feat_extract_output_lengths(input_lengths):     """     Computes the output length of the c...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `input_lengths_leave`

Occurrences: 2

Context: ...e output length of the audio encoder     """      input_lengths_leave = input_lengths % 100     feat_lengths = (input_l...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ... "shortest_edge": 128 * 32 * 32,                 "longest_edge": 768 * 32 * 32,             },         },       ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `make_batched_videos`

Occurrences: 2

Context: ... TextInput from ...video_utils import VideoInput, make_batched_videos   # Redefine kwargs for videos because Qwen-Omni ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `max_frames`

Occurrences: 1

Context: ...: int     merge_size: int     min_frames: int     max_frames: int     use_audio_in_video: bool     seconds_per...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...deosKwargs, total=False):     min_pixels: int     max_pixels: int     patch_size: int     temporal_patch_size:...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `merge_length_image`

Occurrences: 2

Context: ...,     ):         # Extend mm token length         merge_length_image = self.image_processor.merge_size**2         merg...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `merge_length_video`

Occurrences: 2

Context: ...mage = self.image_processor.merge_size**2         merge_length_video = self.video_processor.merge_size**2          pro...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `merge_size`

Occurrences: 5

Context: ... patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int     ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `min_frames`

Occurrences: 1

Context: ... temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int     use_audio_in_video: ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...niMoeVideosKwargs(VideosKwargs, total=False):     min_pixels: int     max_pixels: int     patch_size: int     ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ..., chat_template, **kwargs)      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort re from typing import Optional, Union  import numpy as np  from ...audio_utils import AudioInput from...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ...cify either a `text` input to process.")          output_kwargs = self._merge_kwargs(             Qwen3OmniMoePro...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ..._lengths = (input_lengths_leave - 1) // 2 + 1     output_lengths = ((feat_lengths - 1) // 2 + 1 - 1) // 2 + 1 + (i...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...gs": {             "padding": False,             "padding_side": "left",         },         "videos_kwargs": {  ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...lse):     min_pixels: int     max_pixels: int     patch_size: int     temporal_patch_size: int     merge_size:...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `placeholder_string`

Occurrences: 7

Context: ..., audio_data_index = 0, 0                         placeholder_string = self.vision_bos_token + self.audio_bos_token   ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `position_id_per_seconds`

Occurrences: 8

Context: ...o_in_video: bool     seconds_per_chunk: float     position_id_per_seconds: Union[int, float]   class Qwen3OmniMoeProcessorK...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...deo = self.video_processor.merge_size**2          processed_text = []         for sample in text:             posi...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, VideosKw...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `replace_multimodal_special_tokens`

Occurrences: 2

Context: ...):             text = [text]          text = self.replace_multimodal_special_tokens(             text,             audio_lengths,    ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ue,             "truncation": False,             "return_attention_mask": True,         },     }   def _get_feat_extract_...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...udio_inputs},             tensor_type=kwargs.get("return_tensors"),         )      def replace_multimodal_special_...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...        },         "audio_kwargs": {             "sampling_rate": 16000,             "padding": True,            ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `seconds_per_chunk`

Occurrences: 7

Context: ... max_frames: int     use_audio_in_video: bool     seconds_per_chunk: float     position_id_per_seconds: Union[int, fl...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...o": False,             "size": {                 "shortest_edge": 128 * 32 * 32,                 "longest_edge": ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `special_token`

Occurrences: 4

Context: ...ions.sort(key=lambda x: x[0])              for _, special_token in positions:                 if special_token ==...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...e in text:             positions = []             special_tokens = [re.escape(tok) for tok in [self.audio_token, s...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `start_idx`

Occurrences: 4

Context: ...         """          def _iter():             i, start_idx = 0, 0  # skip bos token             current_chun...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `t_ntoken_per_chunk`

Occurrences: 3

Context: ...he token values fall within successive ranges of `t_ntoken_per_chunk`.          For example, if `t_ntoken_per_chunk` i...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 2

Context: ...: int     max_pixels: int     patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ts, **videos_inputs, **audio_inputs},             tensor_type=kwargs.get("return_tensors"),         )      def ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...en3OmniMoeVideosKwargs     _defaults = {         "text_kwargs": {             "padding": False,             "pa...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `texts_inputs`

Occurrences: 2

Context: ...s_per_chunk=seconds_per_chunk,         )          texts_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `token_indices`

Occurrences: 6

Context: ...n processed_text      def get_chunked_index(self, token_indices: np.ndarray, tokens_per_chunk: int) -> list[tuple...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ssingKwargs, ProcessorMixin, VideosKwargs from ...tokenization_utils_base import TextInput from ...video_utils import Video...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...         Qwen3OmniMoeProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         featur...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `tokens_per_chunk`

Occurrences: 2

Context: ...et_chunked_index(self, token_indices: np.ndarray, tokens_per_chunk: int) -> list[tuple[int, int]]:         """      ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...d # limitations under the License. import re from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `use_audio_in_video`

Occurrences: 8

Context: ...: int     min_frames: int     max_frames: int     use_audio_in_video: bool     seconds_per_chunk: float     position_i...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_data_index`

Occurrences: 6

Context: ...                       )                          video_data_index, audio_data_index = 0, 0                         ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 7

Context: ...or i in range(len(fps))             ]             video_grid_thw = iter(videos_inputs["video_grid_thw"])          ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_placeholder`

Occurrences: 4

Context: ...     sample = sample.replace(self.video_token, "<|video_placeholder|>" * video_seq_length, 1)                     els...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_processor`

Occurrences: 9

Context: ...ional*):             The image processor.         video_processor ([`Qwen2VLVideoProcessor`], *optional*):         ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_processor_input_names`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         video_processor_input_names = self.video_processor.model_input_names         ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_second_per_grid`

Occurrences: 9

Context: ... = [fps] * len(videos)             videos_inputs["video_second_per_grid"] = [                 self.video_processor.tempor...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_seq_length`

Occurrences: 2

Context: ...f not use_audio_in_video:                         video_seq_length = next(video_grid_thw).prod() // merge_length_vid...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_token`

Occurrences: 7

Context: ...o_token = self.tokenizer.audio_token         self.video_token = self.tokenizer.video_token         self.vision_...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_token_indices`

Occurrences: 10

Context: ...ideo_processor.merge_size                         video_token_indices = np.arange(curr_video_grid_thw[0]).reshape(-1, 1...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ....tokenization_utils_base import TextInput from ...video_utils import VideoInput, make_batched_videos   # Redefi...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `videos_inputs`

Occurrences: 6

Context: ... videos = make_batched_videos(videos)             videos_inputs = self.video_processor(videos=videos, **output_kw...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `videos_kwargs`

Occurrences: 7

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     videos_kwargs: Qwen3OmniMoeVideosKwargs     _defaults = {      ...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `vision_bos_token`

Occurrences: 4

Context: ...o_token = self.tokenizer.video_token         self.vision_bos_token = self.tokenizer.vision_bos_token         self.vi...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `vision_eos_token`

Occurrences: 4

Context: ...en = self.tokenizer.vision_bos_token         self.vision_eos_token = self.tokenizer.vision_eos_token         self.au...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ... vision inputs,         this method forwards the `vision_infos` and `kwargs` arguments to Qwen2VLImageProcessor'...

[View in documentation](processing_qwen3_omni_moe.py_docs.md)

