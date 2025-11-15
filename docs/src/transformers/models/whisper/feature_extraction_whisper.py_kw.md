# Keywords: feature_extraction_whisper.py

**File**: `src/transformers/models/whisper/feature_extraction_whisper.py`
**Keywords extracted**: 83

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorType, logging   if is_...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...STFT computation if available, otherwise a slower NumPy based one.          Args:             raw_speech ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...tractor class for Whisper """  from typing import Optional, Union  import numpy as np  from ... import is_to...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ompute the log-mel spectrogram of the audio using PyTorch's GPU-accelerated STFT implementation with batchi...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import TensorType, logging   if is_torch_available():     import to...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..."""         if device != "cpu":             raise ValueError(                 f"Got device `{device}` for feat...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...ch  logger = logging.get_logger(__name__)   class WhisperFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...ues]          return normed_input_values      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  model_input_names = ["input_features"]      def __init__(         self,         feature_size=80,         s...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `_np_extract_fbank_features`

Occurrences: 2

Context: ...           mel_scale="slaney",         )      def _np_extract_fbank_features(self, waveform_batch: np.ndarray, device: str) ->...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `_torch_extract_fbank_features`

Occurrences: 4

Context: ...pec_batch)         return log_spec_batch      def _torch_extract_fbank_features(self, waveform: np.ndarray, device: str = "cpu") ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...var_norm(         input_values: list[np.ndarray], attention_mask: list[np.ndarray], padding_value: float = 0.0    ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...as np  from ... import is_torch_available from ...audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `batched_speech`

Occurrences: 2

Context: ...aw_speech = [np.asarray([raw_speech]).T]          batched_speech = BatchFeature({"input_features": raw_speech})   ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `chunk_length`

Occurrences: 5

Context: ...to obtain the Mel Frequency coefficients.         chunk_length (`int`, *optional*, defaults to 30):             ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...     sampling_rate: Optional[int] = None,         do_normalize: Optional[bool] = None,         device: Optional[...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `extract_fbank_features`

Occurrences: 2

Context: ...get("input_features").transpose(2, 0, 1)          extract_fbank_features = (             self._torch_extract_fbank_feature...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts mel-filter bank features from raw speech using a ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `feature_size`

Occurrences: 5

Context: ...rch's `torch.stft` equivalent.      Args:         feature_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...dow_function(self.n_fft, "hann"),                 frame_length=self.n_fft,                 hop_length=self.hop_l...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...5 tolerance.         """         waveform = torch.from_numpy(waveform).to(device, torch.float32)         windo...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class WhisperFeatureExtractor(Sequenc...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `hann_window`

Occurrences: 1

Context: ....to(device, torch.float32)         window = torch.hann_window(self.n_fft, device=device)          # Note: it wo...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `hop_length`

Occurrences: 13

Context: ...d be digitalized expressed in hertz (Hz).         hop_length (`int`, *optional*, defaults to 160):            ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `input_features`

Occurrences: 15

Context: ...in the signal.     """      model_input_names = ["input_features"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `input_values`

Occurrences: 3

Context: ...var_norm     def zero_mean_unit_var_norm(         input_values: list[np.ndarray], attention_mask: list[np.ndarra...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ional, Union  import numpy as np  from ... import is_torch_available from ...audio_utils import mel_filter_bank, spect...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...    mel_filters=self.mel_filters,                 log_mel="log10",             )             log_spec = log...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `log_mel_fbank`

Occurrences: 1

Context: ...(mel_floor=...)`. It reduces             the high log_mel_fbank values for signals with hard-zero sections,      ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `log_spec`

Occurrences: 21

Context: ...      for waveform in waveform_batch:             log_spec = spectrogram(                 waveform,         ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `log_spec_batch`

Occurrences: 5

Context: ...h.org/get-started/locally/"             )         log_spec_batch = []         for waveform in waveform_batch:     ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ..._size,             min_frequency=0.0,             max_frequency=8000.0,             sampling_rate=sampling_rate, ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...l[bool] = None,         padding: Optional[str] = "max_length",         max_length: Optional[int] = None,      ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `max_val`

Occurrences: 2

Context: ...g10()         if waveform.dim() == 2:             max_val = log_spec.max(dim=2, keepdim=True)[0].max(dim=1,...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...ort is_torch_available from ...audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `mel_filters`

Occurrences: 6

Context: ...ng_rate         self.dither = dither         self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `mel_floor`

Occurrences: 1

Context: ...     Dithering has similar effect as `spectrogram(mel_floor=...)`. It reduces             the high log_mel_fb...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...ling_rate,             norm="slaney",             mel_scale="slaney",         )      def _np_extract_fbank_fe...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `mel_spec`

Occurrences: 2

Context: ...lf.mel_filters).to(device, torch.float32)         mel_spec = mel_filters.T @ magnitudes          log_spec = ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...        num_mel_filters=feature_size,             min_frequency=0.0,             max_frequency=8000.0,           ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...VAD cutoff is present in the signal.     """      model_input_names = ["input_features"]      def __init__(         s...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `n_fft`

Occurrences: 9

Context: ...r or shorter audio             sequences.         n_fft (`int`, *optional*, defaults to 400):            ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `n_samples`

Occurrences: 3

Context: ...    self.chunk_length = chunk_length         self.n_samples = chunk_length * sampling_rate         self.nb_ma...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `nb_max_frames`

Occurrences: 1

Context: ...mples = chunk_length * sampling_rate         self.nb_max_frames = self.n_samples // hop_length         self.sampl...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `normed_input_values`

Occurrences: 4

Context: ... = np.array(attention_mask, np.int32)             normed_input_values = []              for vector, length in zip(input...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `normed_slice`

Occurrences: 4

Context: ..._values, attention_mask.sum(-1)):                 normed_slice = (vector - vector[:length].mean()) / np.sqrt(vec...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...es of the input raw_speech.                 These num_frames can be used by the model to compute word level ti...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=1 + n_fft // 2,             num_mel_filters=featu...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...   num_frequency_bins=1 + n_fft // 2,             num_mel_filters=feature_size,             min_frequency=0.0,     ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...r """  from typing import Optional, Union  import numpy as np  from ... import is_torch_available from .....

[View in documentation](feature_extraction_whisper.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...loat]]],         truncation: bool = True,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `padded_inputs`

Occurrences: 16

Context: ... convert into correct format for padding          padded_inputs = self.pad(             batched_speech,          ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `padding_value`

Occurrences: 9

Context: ...           Size of the Fourier transform.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `raw_speech`

Occurrences: 24

Context: ...ndard deviation 0.0001 (assuming [-1,+1] range of raw_speech).             The value 0.0 means no dithering.  ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `raw_speech_i`

Occurrences: 2

Context: ... )             padded_inputs["num_frames"] = [len(raw_speech_i) // self.hop_length for raw_speech_i in raw_speec...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `rescaled_attention_mask`

Occurrences: 4

Context: ...from sample (48000) to feature (3000)             rescaled_attention_mask = padded_inputs["attention_mask"][:, :: self.hop_...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `return_attention_mask`

Occurrences: 10

Context: ...   padding_value=0.0,         dither=0.0,         return_attention_mask=False,  # pad inputs to max length with silence t...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `return_complex`

Occurrences: 1

Context: ...form, self.n_fft, self.hop_length, window=window, return_complex=True)         magnitudes = stft[..., :-1].abs() *...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `return_token_timestamps`

Occurrences: 4

Context: ...e,         device: Optional[str] = "cpu",         return_token_timestamps: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `sample`

Occurrences: 1

Context: ...return_attention_mask:             # rescale from sample (48000) to feature (3000)             rescaled_at...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 20

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `torch`

Occurrences: 16

Context: ...pe, logging   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Wh...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `transformers.models.wav2vec2.feature_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm`

Occurrences: 1

Context: ...spec.numpy()      @staticmethod     # Copied from transformers.models.wav2vec2.feature_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm     def zero_mean_unit_var_norm(         input_va...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""" Feature extractor class for Whisper """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ..._token_timestamps is not None:             logger.warning_once(                 f"`return_token_timestamps` is d...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `waveform_batch`

Occurrences: 2

Context: ...      )      def _np_extract_fbank_features(self, waveform_batch: np.ndarray, device: str) -> np.ndarray:         ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `which`

Occurrences: 7

Context: ...raction_sequence_utils.SequenceFeatureExtractor`] which contains     most of the main methods. Users shou...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_whisper.py_docs.md)

### `zero_mean_unit_var_norm`

Occurrences: 3

Context: ...ture_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm     def zero_mean_unit_var_norm(         input_va...

[View in documentation](feature_extraction_whisper.py_docs.md)

