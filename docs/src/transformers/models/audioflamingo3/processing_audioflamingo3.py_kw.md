# Keywords: processing_audioflamingo3.py

**File**: `src/transformers/models/audioflamingo3/processing_audioflamingo3.py`
**Keywords extracted**: 87

---

## Keyword Index

### `AudioFlamingo3Processor`

Occurrences: 5

Context: ... "padding_side": "left",         },     }   class AudioFlamingo3Processor(ProcessorMixin):     r"""     Constructs an Audio...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `AudioFlamingo3ProcessorKwargs`

Occurrences: 4

Context: ...N_PROMPT = "Transcribe the input speech."   class AudioFlamingo3ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `AudioInput`

Occurrences: 3

Context: ...n  import numpy as np  from ...audio_utils import AudioInput, make_list_of_audio from ...feature_extraction_ut...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `BatchFeature`

Occurrences: 6

Context: ..._of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...                Input audio or batch of audios as NumPy arrays. If provided, there must be as many `text`...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `Optional`

Occurrences: 6

Context: ... under the License.  import re from typing import Optional, Union  import numpy as np  from ...audio_utils i...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...rgs):         """         Forward arguments to [`~PreTrainedTokenizer.batch_decode`] and optionally remove the assistan...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Te...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       the chat template loader; NumPy arrays and PyTorch tensors are forwarded directly.             promp...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import TextInput from ...utils import is_torch_available, logging ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...)                 else:                     raise TypeError("Each prompt must be a string or `None`.")       ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...     if return_tensors != "pt":             raise ValueError(f"{self.__class__.__name__} only supports `return...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 4

Context: ...o3Processor`] offers all the functionalities of [`WhisperFeatureExtractor`] and     [`Qwen2TokenizerFast`]. See the [`~Audi...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...kenizerFast`]. See the [`~AudioFlamingo3Processor.__call__`] for more information.      Args:         featur...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  tokenizer_class = "Qwen2TokenizerFast"      def __init__(         self,         feature_extractor,        ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `_strip_assistant_prefix_and_quotes`

Occurrences: 2

Context: ...     if strip_prefix:             decoded = [self._strip_assistant_prefix_and_quotes(text) for text in decoded]         return decoded...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ersations,             tokenize=True,             add_generation_prompt=True,             return_dict=True,             *...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...arguments forwarded to [`~AudioFlamingo3Processor.apply_chat_template`] (for example                 `text_kwargs`, `au...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `apply_transcription_request`

Occurrences: 1

Context: ... + fea_names + ["input_features_mask"]))      def apply_transcription_request(         self,         audio: Union[str, list[str...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...: A dictionary with tokenized text (`input_ids`, `attention_mask`) and             audio features (`input_features...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_el`

Occurrences: 3

Context: ...at_chunks: list[np.ndarray] = []              for audio_el in audio:                 n_samples = int(audio_e...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_inputs`

Occurrences: 5

Context: ...provide a string, or a list of strings")          audio_inputs = {}         if audio is not None:             au...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_item`

Occurrences: 4

Context: ...                        {"type": "audio", "path": audio_item}                         if isinstance(audio_item...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_items`

Occurrences: 7

Context: ..."          if isinstance(audio, str):             audio_items: list[Union[str, np.ndarray]] = [audio]         e...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_kwargs`

Occurrences: 9

Context: ...             "padding": True,         },         "audio_kwargs": {             "sampling_rate": 16000,          ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_lenghts`

Occurrences: 2

Context: ...mpute sequence lengths token counting             audio_lenghts = torch.stack([s.sum() for s in torch.split(paddi...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_length`

Occurrences: 2

Context: ... # expand audio tokens in text             for i, audio_length in enumerate(audio_tokens_lengths):              ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_token`

Occurrences: 7

Context: ...t chat             template will be used.         audio_token (`Optional[str]`, *optional*, defaults to `"<soun...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ...      self.audio_token = audio_token         self.audio_token_id = tokenizer.convert_tokens_to_ids(audio_token)   ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_tokens_lengths`

Occurrences: 2

Context: ... // 2 + 1  # After conv2 downsampling             audio_tokens_lengths = (conv_output_lengths - 2) // 2 + 1  # After avg...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...audio_utils import AudioInput, make_list_of_audio from ...fea...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...ct=True,             **kwargs,         )      def batch_decode(self, *args, strip_prefix=False, **kwargs):      ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...h.Tensor) else el for el in audio_items]          batch_size = len(audio_items)         if batch_size == 0:   ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `call_kwargs`

Occurrences: 3

Context: ...        # Merge defaults with user kwargs         call_kwargs = self._merge_kwargs(             AudioFlamingo3P...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`Optional[str]`, *optional*):             The Ji...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `chunk_length`

Occurrences: 3

Context: ...             "sampling_rate": 16000,             "chunk_length": 30.0,             "return_attention_mask": True...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...     "padding": "max_length",         },         "common_kwargs": {             "return_tensors": "pt",          ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `conv_output_lengths`

Occurrences: 2

Context: ...g_mask.sum(-1), per_sample_windows)])             conv_output_lengths = (audio_lenghts - 1) // 2 + 1  # After conv2 dow...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...dio_token         self.audio_token_id = tokenizer.convert_tokens_to_ids(audio_token)         super().__init__(feature_ext...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `fea_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         fea_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ils import AudioInput, make_list_of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...call__`] for more information.      Args:         feature_extractor ([`WhisperFeatureExtractor`]):             The fe...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `feature_extractor_class`

Occurrences: 1

Context: ...tributes = ["feature_extractor", "tokenizer"]     feature_extractor_class = "WhisperFeatureExtractor"     tokenizer_class =...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `flat_chunks`

Occurrences: 3

Context: ...   per_sample_windows: list[int] = []             flat_chunks: list[np.ndarray] = []              for audio_el ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)  MAX_AUDIO_LEN = 10 * 60  # 10 minutes ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          text_kw...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...attention_mask`) and             audio features (`input_features`, `input_features_mask`).         """          # ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `input_features_mask`

Occurrences: 3

Context: ...nd             audio features (`input_features`, `input_features_mask`).         """          # Merge defaults with use...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...atchFeature`]: A dictionary with tokenized text (`input_ids`, `attention_mask`) and             audio feature...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ..._utils_base import TextInput from ...utils import is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `make_list_of_audio`

Occurrences: 3

Context: ...mpy as np  from ...audio_utils import AudioInput, make_list_of_audio from ...feature_extraction_utils import BatchFeat...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...rn_attention_mask": True,             "padding": "max_length",         },         "common_kwargs": {          ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `max_windows`

Occurrences: 3

Context: ...ate"] * audio_kwargs["chunk_length"])             max_windows = int(MAX_AUDIO_LEN // audio_kwargs["chunk_length...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...ensor_type=return_tensors)      @property     def model_input_names(self) -> list[str]:         tok_names = self.toke...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `n_samples`

Occurrences: 4

Context: ...           for audio_el in audio:                 n_samples = int(audio_el.shape[0])                 n_win = ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `n_win`

Occurrences: 6

Context: ..._samples = int(audio_el.shape[0])                 n_win = max(1, (n_samples + window_size - 1) // window_...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ort re from typing import Optional, Union  import numpy as np  from ...audio_utils import AudioInput, mak...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `output_labels`

Occurrences: 3

Context: ...      audio: Optional[AudioInput] = None,         output_labels: Optional[bool] = False,         **kwargs: Unpack...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... -100             labels[labels == self.tokenizer.pad_token_id] = -100             data["labels"] = labels      ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...xtractor(flat_chunks, **audio_kwargs)             padding_mask = audio_inputs.pop("attention_mask")             ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...             "return_tensors": "pt",             "padding_side": "left",         },     }   class AudioFlamingo3...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `per_sample_windows`

Occurrences: 3

Context: ...LEN // audio_kwargs["chunk_length"])              per_sample_windows: list[int] = []             flat_chunks: list[np....

[View in documentation](processing_audioflamingo3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `prompt_text`

Occurrences: 2

Context: ...                         {"type": "text", "text": prompt_text},                         {"type": "audio", "path...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...0,             "chunk_length": 30.0,             "return_attention_mask": True,             "padding": "max_length",     ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_dict=True,             **kwargs,         )      def ba...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...       },         "common_kwargs": {             "return_tensors": "pt",             "padding_side": "left",      ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...        },         "audio_kwargs": {             "sampling_rate": 16000,             "chunk_length": 30.0,       ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `strip_prefix`

Occurrences: 3

Context: ...rgs,         )      def batch_decode(self, *args, strip_prefix=False, **kwargs):         """         Forward arg...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... = labels          return BatchFeature(data=data, tensor_type=return_tensors)      @property     def model_inpu...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...   text[i] = expanded          # Tokenize         text_inputs = self.tokenizer(text, **text_kwargs)          da...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": True,         },      ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `time_cap`

Occurrences: 2

Context: ...per_sample_windows.append(n_win)                  time_cap = min(n_samples, n_win * window_size)            ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `tok_names`

Occurrences: 2

Context: ...def model_input_names(self) -> list[str]:         tok_names = self.tokenizer.model_input_names         fea_na...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import TextInput from ...utils import is_torch_av...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...e_extractor_class = "WhisperFeatureExtractor"     tokenizer_class = "Qwen2TokenizerFast"      def __init__(        ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...       AudioFlamingo3ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `torch`

Occurrences: 6

Context: ...le, logging   if is_torch_available():     import torch   logger = logging.get_logger(__name__)  MAX_AUDI...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `typing`

Occurrences: 1

Context: ... # limitations under the License.  import re from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_audioflamingo3.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...ber of chunks per sample, and flatten             window_size = int(audio_kwargs["sampling_rate"] * audio_kwarg...

[View in documentation](processing_audioflamingo3.py_docs.md)

