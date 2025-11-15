# Keywords: feature_extraction_parakeet.py

**File**: `src/transformers/models/parakeet/feature_extraction_parakeet.py`
**Keywords extracted**: 73

---

## Keyword Index

### `BatchFeature`

Occurrences: 4

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorType, is_librosa_avail...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...STFT computation if available, otherwise a slower NumPy based one.          Args:             raw_speech ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...limitations under the License. from typing import Optional, Union  import numpy as np import torch  from ......

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `ParakeetFeatureExtractor`

Occurrences: 2

Context: ...   @requires(backends=("torch", "librosa")) class ParakeetFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...l one or several sequence(s). Implementation uses PyTorch for         the STFT computation if available, ot...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...ble values are:                  - `'tf'`: Return TensorFlow `tf.constant` objects.                 - `'pt'`: ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import TensorType, is_librosa_available, logging from ...utils.impo...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...ermute(0, 2, 1)          return mel_spec      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s = ["input_features", "attention_mask"]      def __init__(         self,         feature_size=80,         s...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `_torch_extract_fbank_features`

Occurrences: 3

Context: ...rom_numpy(mel_filters).to(torch.float32)      def _torch_extract_fbank_features(self, waveform, device="cpu"):         # spectrog...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ... """      model_input_names = ["input_features", "attention_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `audio_lengths`

Occurrences: 5

Context: ... [raw_speech[:, None].to(torch.float32)]          audio_lengths = [len(speech) for speech in raw_speech]         ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ....log(mel_spec + LOG_ZERO_GUARD_VALUE)          # (batch_size, num_mel_filters, num_frames) -> (batch_size, num...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `batched_speech`

Occurrences: 2

Context: ... = [len(speech) for speech in raw_speech]         batched_speech = BatchFeature({"input_features": raw_speech, "au...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...     sampling_rate: Optional[int] = None,         do_normalize: Optional[bool] = None,         device: Optional[...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts mel-filter bank features from raw speech using a ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ..., Union  import numpy as np import torch  from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ...rch's `torch.stft` equivalent.      Args:         feature_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `features_lengths`

Occurrences: 4

Context: ...ct_fbank_features(input_features, device)         features_lengths = torch.floor_divide(             padded_inputs.a...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `floor_divide`

Occurrences: 1

Context: ...eatures, device)         features_lengths = torch.floor_divide(             padded_inputs.audio_lengths + self.n...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...laney"         )         self.mel_filters = torch.from_numpy(mel_filters).to(torch.float32)      def _torch_ex...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... LOG_ZERO_GUARD_VALUE = 2**-24   logger = logging.get_logger(__name__)   @requires(backends=("torch", "librosa...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `hann_window`

Occurrences: 1

Context: ...u"):         # spectrogram         window = torch.hann_window(self.win_length, periodic=False, device=device)  ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `hop_length`

Occurrences: 7

Context: ...d be digitalized expressed in hertz (Hz).         hop_length (`int`, *optional*, defaults to 160):            ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...Type, is_librosa_available, logging from ...utils.import_utils import requires   if is_librosa_available():     ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `input_features`

Occurrences: 21

Context: ...d to silences.     """      model_input_names = ["input_features", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `input_features_masked`

Occurrences: 3

Context: ...      mask = attention_mask.unsqueeze(-1)         input_features_masked = input_features * mask         mean = input_feat...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `is_batched_sequence`

Occurrences: 3

Context: ...        raw_speech = raw_speech.mean(-1)          is_batched_sequence = isinstance(raw_speech, (list, tuple))         i...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `is_batched_torch`

Occurrences: 3

Context: ...tensor(speech) for speech in raw_speech]          is_batched_torch = isinstance(raw_speech, torch.Tensor) and len(ra...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...ort BatchFeature from ...utils import TensorType, is_librosa_available, logging from ...utils.import_utils import requir...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `librosa`

Occurrences: 5

Context: ... requires   if is_librosa_available():     import librosa   EPSILON = 1e-5 LOG_ZERO_GUARD_VALUE = 2**-24   ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...    )             input_features = input_features.masked_fill(~timemask, 0.0)          input_features = self._t...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...e,         #     min_frequency=0.0,         #     max_frequency=sampling_rate / 2,         #     sampling_rate=sa...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...      padding: Optional[str] = "longest",         max_length: Optional[int] = None,         sampling_rate: Opt...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...brosa to compute the mel filters         # indeed mel_filter_bank uses np.float64 (while librosa uses np.float32), ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `mel_filters`

Occurrences: 7

Context: ...t32), giving numerical differences         # self.mel_filters = mel_filter_bank(         #     num_frequency_bi...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ..._rate,         #     norm="slaney",         #     mel_scale="slaney",         # )         mel_filters = libro...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `mel_spec`

Occurrences: 6

Context: ...mel_filters = self.mel_filters.to(device)         mel_spec = mel_filters @ magnitudes         mel_spec = tor...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...#     num_mel_filters=feature_size,         #     min_frequency=0.0,         #     max_frequency=sampling_rate / ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...udio. Should correspond to silences.     """      model_input_names = ["input_features", "attention_mask"]      def _...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `n_fft`

Occurrences: 10

Context: ...to obtain the Mel Frequency coefficients.         n_fft (`int`, *optional*, defaults to 512):            ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `n_mels`

Occurrences: 1

Context: ...s.mel(             sr=sampling_rate, n_fft=n_fft, n_mels=feature_size, fmin=0.0, fmax=sampling_rate / 2, n...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...D_VALUE)          # (batch_size, num_mel_filters, num_frames) -> (batch_size, num_frames, num_mel_filters)    ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...self.mel_filters = mel_filter_bank(         #     num_frequency_bins=n_fft // 2 + 1,         #     num_mel_filters=fea...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `num_mel_filters`

Occurrences: 3

Context: ... num_frequency_bins=n_fft // 2 + 1,         #     num_mel_filters=feature_size,         #     min_frequency=0.0,   ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...cense. from typing import Optional, Union  import numpy as np import torch  from ...feature_extraction_se...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `pad_mode`

Occurrences: 1

Context: ...dow,             return_complex=True,             pad_mode="constant",         )         # Let's math origin...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...oat]]],         truncation: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `padded_inputs`

Occurrences: 4

Context: ...speech, "audio_lengths": audio_lengths})          padded_inputs = self.pad(             batched_speech,          ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...ficient. 0.0 means no preemphasis filter.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `raw_speech`

Occurrences: 25

Context: ...mel_spec      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_librosa_available():     import librosa  ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ... Optional[Union[str, TensorType]] = None,         return_attention_mask: Optional[bool] = None,         padding: Optional...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `return_complex`

Occurrences: 1

Context: ...in_length,             window=window,             return_complex=True,             pad_mode="constant",         ) ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `return_token_timestamps`

Occurrences: 2

Context: ...e,         device: Optional[str] = "cpu",         return_token_timestamps: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `sampling_rate`

Occurrences: 19

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...mask": attention_mask,             },             tensor_type=return_tensors,         )   __all__ = ["ParakeetF...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `torch`

Occurrences: 23

Context: ...import Optional, Union  import numpy as np import torch  from ...feature_extraction_sequence_utils import...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import numpy as np import...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `view_as_real`

Occurrences: 1

Context: ...= torch.abs(stft) ** 2         magnitudes = torch.view_as_real(stft)         magnitudes = torch.sqrt(magnitudes....

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `which`

Occurrences: 6

Context: ...raction_sequence_utils.SequenceFeatureExtractor`] which contains     most of the main methods. Users shou...

[View in documentation](feature_extraction_parakeet.py_docs.md)

### `win_length`

Occurrences: 7

Context: ...           Size of the Fourier transform.         win_length (`int`, *optional*, defaults to 400):            ...

[View in documentation](feature_extraction_parakeet.py_docs.md)

