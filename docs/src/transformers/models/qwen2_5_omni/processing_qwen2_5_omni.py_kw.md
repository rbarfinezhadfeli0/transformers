# Keywords: processing_qwen2_5_omni.py

**File**: `src/transformers/models/qwen2_5_omni/processing_qwen2_5_omni.py`
**Keywords extracted**: 117

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...deosKwargs from ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput from ...video_utils...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `Optional`

Occurrences: 5

Context: ... """  import logging import re from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...rom ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput from ...video_utils import VideoInput ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack, VideosKwargs from ...tok...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack, VideosKwargs from ...tokenization_utils_...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniProcessor`

Occurrences: 5

Context: ...n_attention_mask": True,         },     }   class Qwen2_5OmniProcessor(ProcessorMixin):     r"""     Constructs a Qwen2....

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniProcessorKwargs`

Occurrences: 3

Context: ...osition_id_per_seconds: Union[int, float]   class Qwen2_5OmniProcessorKwargs(ProcessingKwargs, total=False):     videos_kwargs...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ..._utils_base import AudioInput, PreTokenizedInput, TextInput from ...video_utils import VideoInput   # Redefin...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  """          if text is None:             raise ValueError("You need to specify either a `text` input to pro...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...enizedInput, TextInput from ...video_utils import VideoInput   # Redefine kwargs for videos because Qwen-Omni ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ... import ProcessingKwargs, ProcessorMixin, Unpack, VideosKwargs from ...tokenization_utils_base import AudioInput...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 4

Context: ...e functionalities of [`Qwen2VLImageProcessor`], [`WhisperFeatureExtractor`], and [`Qwen2TokenizerFast`]. See the     [`~Qwe...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...enizerFast`]. See the     [`~Qwen2_5OmniProcessor.__call__`] and [`~Qwen2_5OmniProcessor.decode`] for more i...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e default chat template is used.     """      def __init__(         self, image_processor=None, video_proces...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `_iter`

Occurrences: 2

Context: ...hunk in `token_indices`.         """          def _iter():             i, start_idx = 0, 0  # skip bos to...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ..._indices))          return list(_iter())      def apply_chat_template(self, conversations, chat_template=None, **kwargs...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ntion_mask"] = audio_inputs.pop(                 "attention_mask"             )  # rename feature_attention_mask t...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_bos_token`

Occurrences: 3

Context: ...en = self.tokenizer.vision_eos_token         self.audio_bos_token = self.tokenizer.audio_bos_token         self.aud...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_chunk_indexes`

Occurrences: 5

Context: ...ndices, tokens_per_chunk)                         audio_chunk_indexes = self.get_chunked_index(audio_token_indices, tok...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_eos_token`

Occurrences: 3

Context: ...ken = self.tokenizer.audio_bos_token         self.audio_eos_token = self.tokenizer.audio_eos_token      def __call_...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_inputs`

Occurrences: 8

Context: ...upport "max_length" padding only here             audio_inputs = self.feature_extractor(audio, **output_kwargs["...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_kwargs`

Occurrences: 3

Context: ...768 * 28 * 28,             },         },         "audio_kwargs": {             "sampling_rate": 16000,          ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_lengths`

Occurrences: 6

Context: ...ttention_mask"].sum(-1) - 1) // 2 + 1             audio_lengths = iter((input_lengths - 2) // 2 + 1)         else...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_placeholder`

Occurrences: 3

Context: ...     sample = sample.replace(self.audio_token, "<|audio_placeholder|>" * next(audio_lengths), 1)                 elif...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_seq_length`

Occurrences: 2

Context: ...o_chunk_indexes):                                 audio_seq_length = audio_chunk_indexes[j][1] - audio_chunk_indexes...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_token`

Occurrences: 6

Context: ...e_token = self.tokenizer.image_token         self.audio_token = self.tokenizer.audio_token         self.video_t...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `audio_token_indices`

Occurrences: 2

Context: ...                    else:                         audio_token_indices = np.arange(next(audio_lengths))                 ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `broadcast_to`

Occurrences: 1

Context: ...                         video_token_indices = np.broadcast_to(                             video_token_indices,...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `chat_template`

Occurrences: 6

Context: ...tional*):             The text tokenizer.         chat_template (`Optional[str]`, *optional*):             The Ji...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `class`

Occurrences: 5

Context: ...nd # limitations under the License. """ Processor class for Qwen2.5Omni. """  import logging import re fr...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `curr_video_grid_thw`

Occurrences: 4

Context: ...ange(next(audio_lengths))                         curr_video_grid_thw = next(video_grid_thw)                         he...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `current_chunk`

Occurrences: 3

Context: ...i, start_idx = 0, 0  # skip bos token             current_chunk = 1             while i < len(token_indices):  # ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `feature_attention_mask`

Occurrences: 4

Context: ...kwargs["audio_kwargs"])             audio_inputs["feature_attention_mask"] = audio_inputs.pop(                 "attention_...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...ional*):             The video processor.         feature_extractor ([`WhisperFeatureExtractor`], *optional*):       ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `get_chunked_index`

Occurrences: 3

Context: ...                       video_chunk_indexes = self.get_chunked_index(video_token_indices, tokens_per_chunk)           ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_grid_thw`

Occurrences: 6

Context: ...es, **output_kwargs["images_kwargs"])             image_grid_thw = iter(images_inputs["image_grid_thw"])         e...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_placeholder`

Occurrences: 2

Context: ...     sample = sample.replace(self.image_token, "<|image_placeholder|>" * image_seq_length, 1)                 elif sp...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ... self.feature_extractor.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...al_token == self.image_token:                     image_seq_length = next(image_grid_thw).prod() // merge_length_ima...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...enizer, chat_template=chat_template)         self.image_token = self.tokenizer.image_token         self.audio_t...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `images_inputs`

Occurrences: 4

Context: ...r([])          if images is not None:             images_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = iter(images_input...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          seconds...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...vent conflicts later on             audio_inputs["input_features"] = audio_inputs.pop(                 "input_feat...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `input_lengths`

Occurrences: 2

Context: ...eatures to prevent conflicts later on             input_lengths = (audio_inputs["feature_attention_mask"].sum(-1)...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `is_batched`

Occurrences: 3

Context: ...ersations, chat_template=None, **kwargs):         is_batched = False         if isinstance(conversations[0], d...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `logging`

Occurrences: 2

Context: ... """ Processor class for Qwen2.5Omni. """  import logging import re from typing import Optional, Union  imp...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ... "shortest_edge": 128 * 28 * 28,                 "longest_edge": 768 * 28 * 28,             },         },       ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `max_frames`

Occurrences: 1

Context: ...: int     merge_size: int     min_frames: int     max_frames: int     use_audio_in_video: bool     seconds_per...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...  "sampling_rate": 16000,             "padding": "max_length",             "return_attention_mask": True,     ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...deosKwargs, total=False):     min_pixels: int     max_pixels: int     patch_size: int     temporal_patch_size:...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `merge_length_image`

Occurrences: 2

Context: ...,     ):         # Extend mm token length         merge_length_image = self.image_processor.merge_size**2         merg...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `merge_length_video`

Occurrences: 2

Context: ...mage = self.image_processor.merge_size**2         merge_length_video = self.video_processor.merge_size**2          pro...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `merge_size`

Occurrences: 5

Context: ... patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int     ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `min_frames`

Occurrences: 1

Context: ... temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int     use_audio_in_video: ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ..._OmniVideosKwargs(VideosKwargs, total=False):     min_pixels: int     max_pixels: int     patch_size: int     ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ..., chat_template, **kwargs)      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort re from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `output_kwargs`

Occurrences: 10

Context: ...cify either a `text` input to process.")          output_kwargs = self._merge_kwargs(             Qwen2_5OmniProc...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...gs": {             "padding": False,             "padding_side": "left",         },         "videos_kwargs": {  ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...lse):     min_pixels: int     max_pixels: int     patch_size: int     temporal_patch_size: int     merge_size:...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `placeholder_string`

Occurrences: 5

Context: ...dices, tokens_per_chunk)                          placeholder_string = self.vision_bos_token + self.audio_bos_token   ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `position_id_per_seconds`

Occurrences: 9

Context: ...o_in_video: bool     seconds_per_chunk: float     position_id_per_seconds: Union[int, float]   class Qwen2_5OmniProcessorKw...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...deo = self.video_processor.merge_size**2          processed_text = []         for sample in text:             posi...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack, ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `replace_multimodal_special_tokens`

Occurrences: 2

Context: ...one or audio is not None:             text = self.replace_multimodal_special_tokens(                 text,                 audio_leng...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...            "padding": "max_length",             "return_attention_mask": True,         },     }   class Qwen2_5OmniProce...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...udio_inputs},             tensor_type=kwargs.get("return_tensors"),         )      def replace_multimodal_special_...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...        },         "audio_kwargs": {             "sampling_rate": 16000,             "padding": "max_length",    ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `second_per_grid_ts`

Occurrences: 3

Context: ...thw = videos_inputs["video_grid_thw"]             second_per_grid_ts = [self.video_processor.temporal_patch_size / fps...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `seconds_per_chunk`

Occurrences: 8

Context: ... max_frames: int     use_audio_in_video: bool     seconds_per_chunk: float     position_id_per_seconds: Union[int, fl...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...o": False,             "size": {                 "shortest_edge": 128 * 28 * 28,                 "longest_edge": ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `special_token`

Occurrences: 4

Context: ...ions.sort(key=lambda x: x[0])              for _, special_token in positions:                 if special_token ==...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...e in text:             positions = []             special_tokens = [re.escape(tok) for tok in [self.audio_token, s...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `start_idx`

Occurrences: 4

Context: ...         """          def _iter():             i, start_idx = 0, 0  # skip bos token             current_chun...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `t_ntoken_per_chunk`

Occurrences: 3

Context: ...he token values fall within successive ranges of `t_ntoken_per_chunk`.          For example, if `t_ntoken_per_chunk` i...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `temporal_patch_size`

Occurrences: 2

Context: ...: int     max_pixels: int     patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ts, **videos_inputs, **audio_inputs},             tensor_type=kwargs.get("return_tensors"),         )      def ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...n2_5_OmniVideosKwargs      _defaults = {         "text_kwargs": {             "padding": False,             "pa...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `texts_inputs`

Occurrences: 2

Context: ...r_chunk=seconds_per_chunk,             )          texts_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `token_indices`

Occurrences: 6

Context: ...n processed_text      def get_chunked_index(self, token_indices: np.ndarray, tokens_per_chunk: int) -> list[tuple...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...rgs, ProcessorMixin, Unpack, VideosKwargs from ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput f...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...          Qwen2_5OmniProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         featur...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `tokens_per_chunk`

Occurrences: 5

Context: ...                       )                          tokens_per_chunk = int(position_id_per_seconds * seconds_per_chunk...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r Qwen2.5Omni. """  import logging import re from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `use_audio_in_video`

Occurrences: 8

Context: ...: int     min_frames: int     max_frames: int     use_audio_in_video: bool     seconds_per_chunk: float     position_i...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_chunk_indexes`

Occurrences: 5

Context: ...onds * seconds_per_chunk)                         video_chunk_indexes = self.get_chunked_index(video_token_indices, tok...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_grid_thw`

Occurrences: 10

Context: ...args["videos_kwargs"].get("fps", 2.0)             video_grid_thw = videos_inputs["video_grid_thw"]             sec...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_placeholder`

Occurrences: 3

Context: ...     sample = sample.replace(self.video_token, "<|video_placeholder|>" * video_seq_length, 1)                     els...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_processor`

Occurrences: 9

Context: ...ional*):             The image processor.         video_processor ([`Qwen2VLVideoProcessor`], *optional*):         ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_processor_input_names`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         video_processor_input_names = self.video_processor.model_input_names         ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_second_per_grid`

Occurrences: 8

Context: ... * len(video_grid_thw)             videos_inputs["video_second_per_grid"] = second_per_grid_ts              video_grid_th...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_seq_length`

Occurrences: 4

Context: ...f not use_audio_in_video:                         video_seq_length = next(video_grid_thw).prod() // merge_length_vid...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_token`

Occurrences: 7

Context: ...o_token = self.tokenizer.audio_token         self.video_token = self.tokenizer.video_token         self.vision_...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_token_indices`

Occurrences: 7

Context: ...ideo_processor.merge_size                         video_token_indices = np.arange(curr_video_grid_thw[0]).reshape(-1, 1...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ... AudioInput, PreTokenizedInput, TextInput from ...video_utils import VideoInput   # Redefine kwargs for videos ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `videos_inputs`

Occurrences: 5

Context: ...r([])          if videos is not None:             videos_inputs = self.video_processor(videos=videos, **output_kw...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `videos_kwargs`

Occurrences: 7

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     videos_kwargs: Qwen2_5_OmniVideosKwargs      _defaults = {     ...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `vision_bos_token`

Occurrences: 4

Context: ...o_token = self.tokenizer.video_token         self.vision_bos_token = self.tokenizer.vision_bos_token         self.vi...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `vision_eos_token`

Occurrences: 4

Context: ...en = self.tokenizer.vision_bos_token         self.vision_eos_token = self.tokenizer.vision_eos_token         self.au...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ... vision inputs,         this method forwards the `vision_infos` and `kwargs` arguments to Qwen2VLImageProcessor'...

[View in documentation](processing_qwen2_5_omni.py_docs.md)

