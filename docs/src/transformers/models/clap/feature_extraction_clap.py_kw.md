# Keywords: feature_extraction_clap.py

**File**: `src/transformers/models/clap/feature_extraction_clap.py`
**Keywords extracted**: 89

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorType, logging from ......

[View in documentation](feature_extraction_clap.py_docs.md)

### `ClapFeatureExtractor`

Occurrences: 2

Context: ...(__name__)   @requires(backends=("torch",)) class ClapFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_clap.py_docs.md)

### `MelSpectrogram`

Occurrences: 1

Context: ...from               calling `torchaudio.transforms.MelSpectrogram().mel_scale.fb`. These filters are used when `tru...

[View in documentation](feature_extraction_clap.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...er = True             else:                 raise NotImplementedError(f"data_truncating {truncation} not implemented") ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...able values are:                 - `'pt'`: Return PyTorch `torch.np.array` objects.                 - `'np'...

[View in documentation](feature_extraction_clap.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_clap.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import TensorType, logging from ...utils.import_utils import requir...

[View in documentation](feature_extraction_clap.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_clap.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...ne, :]          return input_mel, longer      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_clap.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_features", "is_longer"]      def __init__(         self,         feature_size=64,         s...

[View in documentation](feature_extraction_clap.py_docs.md)

### `_get_input_mel`

Occurrences: 2

Context: ...back], axis=0)         return mel_fusion      def _get_input_mel(self, waveform: np.ndarray, max_length, truncatio...

[View in documentation](feature_extraction_clap.py_docs.md)

### `_np_extract_fbank_features`

Occurrences: 5

Context: ...l_filters_slaney"]         return output      def _np_extract_fbank_features(self, waveform: np.ndarray, mel_filters: Optional...

[View in documentation](feature_extraction_clap.py_docs.md)

### `_random_mel_fusion`

Occurrences: 4

Context: ...e available:                 - `fusion` will use `_random_mel_fusion`, which stacks 3 random crops from the mel spectr...

[View in documentation](feature_extraction_clap.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...   mel, size=[chunk_frames, 64], mode="bilinear", align_corners=False         )         mel_shrink = mel_shrink[0...

[View in documentation](feature_extraction_clap.py_docs.md)

### `array_split`

Occurrences: 1

Context: ... total_frames, chunk_frames):         ranges = np.array_split(list(range(0, total_frames - chunk_frames + 1)), ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `audio_utils`

Occurrences: 2

Context: ..., Union  import numpy as np import torch  from ...audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_clap.py_docs.md)

### `calling`

Occurrences: 1

Context: ...chaudio` which can be obtained from               calling `torchaudio.transforms.MelSpectrogram().mel_scale...

[View in documentation](feature_extraction_clap.py_docs.md)

### `chunk_frames`

Occurrences: 9

Context: ...  def _random_mel_fusion(self, mel, total_frames, chunk_frames):         ranges = np.array_split(list(range(0, t...

[View in documentation](feature_extraction_clap.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...max_length - waveform.shape[0]), mode="constant", constant_values=0)              if truncation == "fusion":       ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...None:             input_features = input_features.convert_to_tensors(return_tensors)          return input_features   ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](feature_extraction_clap.py_docs.md)

### `data_truncating`

Occurrences: 1

Context: ...else:                 raise NotImplementedError(f"data_truncating {truncation} not implemented")          else:    ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts mel-filter bank features from raw speech using a ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_clap.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_clap.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...ut = copy.deepcopy(self.__dict__)         output["feature_extractor_type"] = self.__class__.__name__         if "mel_filte...

[View in documentation](feature_extraction_clap.py_docs.md)

### `feature_fusion`

Occurrences: 1

Context: ...en stacked together. They will later be used for `feature_fusion`.             - `truncation="rand_trunc"` and the...

[View in documentation](feature_extraction_clap.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ...rch's `torch.stft` equivalent.      Args:         feature_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `fft_window_size`

Occurrences: 7

Context: ...n seconds. This is used to pad the audio.         fft_window_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...nction(self.fft_window_size, "hann"),             frame_length=self.fft_window_size,             hop_length=self...

[View in documentation](feature_extraction_clap.py_docs.md)

### `frequency_max`

Occurrences: 6

Context: ...ll not be computed for values below this.         frequency_max (`float`, *optional*, defaults to 14000):        ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `frequency_min`

Occurrences: 6

Context: ...tention masks corresponding to the input.         frequency_min (`float`, *optional*, defaults to 0):            ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   @requires(backends=("torch",)) class ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `hop_length`

Occurrences: 9

Context: ...tor does not have the same sampling rate.         hop_length (`int`,*optional*, defaults to 480):             ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `idx_back`

Occurrences: 3

Context: ... idx_middle = np.random.choice(ranges[1])         idx_back = np.random.choice(ranges[2])          mel_chunk_...

[View in documentation](feature_extraction_clap.py_docs.md)

### `idx_front`

Occurrences: 3

Context: ...    # randomly choose index for each part         idx_front = np.random.choice(ranges[0])         idx_middle ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `idx_middle`

Occurrences: 3

Context: ...  idx_front = np.random.choice(ranges[0])         idx_middle = np.random.choice(ranges[1])         idx_back = ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ......utils import TensorType, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](feature_extraction_clap.py_docs.md)

### `input_features`

Occurrences: 8

Context: ...dio is padded.     """      model_input_names = ["input_features", "is_longer"]      def __init__(         self,  ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `input_mel`

Occurrences: 18

Context: ... waveform[idx : idx + max_length]                 input_mel = self._np_extract_fbank_features(waveform, self....

[View in documentation](feature_extraction_clap.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_clap.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_clap.py_docs.md)

### `is_longer`

Occurrences: 10

Context: ... """      model_input_names = ["input_features", "is_longer"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_clap.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...             mel_filters=mel_filters,             log_mel="dB",         )         return log_mel_spectrogra...

[View in documentation](feature_extraction_clap.py_docs.md)

### `log_mel_spectrogram`

Occurrences: 2

Context: ...ation mode is not `"fusion"`.         """         log_mel_spectrogram = spectrogram(             waveform,             ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `max_frequency`

Occurrences: 2

Context: ...         min_frequency=frequency_min,             max_frequency=frequency_max,             sampling_rate=sampling...

[View in documentation](feature_extraction_clap.py_docs.md)

### `max_length`

Occurrences: 21

Context: ...he audio is repeated, and then padded to fit the `max_length`.                 - `repeat`: the audio is repeat...

[View in documentation](feature_extraction_clap.py_docs.md)

### `max_length_s`

Occurrences: 5

Context: ... step of `hop_length` between each frame.         max_length_s (`int`, *optional*, defaults to 10):             ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_chunk_back`

Occurrences: 2

Context: ...dx_middle : idx_middle + chunk_frames, :]         mel_chunk_back = mel[idx_back : idx_back + chunk_frames, :]     ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_chunk_front`

Occurrences: 2

Context: ...  idx_back = np.random.choice(ranges[2])          mel_chunk_front = mel[idx_front : idx_front + chunk_frames, :]   ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_chunk_middle`

Occurrences: 2

Context: ...[idx_front : idx_front + chunk_frames, :]         mel_chunk_middle = mel[idx_middle : idx_middle + chunk_frames, :] ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_filter_bank`

Occurrences: 3

Context: ...py as np import torch  from ...audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_filteres_slaney`

Occurrences: 1

Context: ...        is set to `"fusion"`.             - `self.mel_filteres_slaney` : they correspond to the default parameters of `...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_filters`

Occurrences: 9

Context: ...  self.frequency_max = frequency_max         self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_filters_slaney`

Occurrences: 5

Context: ...          mel_scale="htk",         )         self.mel_filters_slaney = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_fusion`

Occurrences: 2

Context: ...    mel_shrink = mel_shrink[0][0].numpy()         mel_fusion = np.stack([mel_shrink, mel_chunk_front, mel_chun...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_scale`

Occurrences: 3

Context: ...sampling_rate,             norm=None,             mel_scale="htk",         )         self.mel_filters_slaney ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `mel_shrink`

Occurrences: 4

Context: ...   mel = torch.tensor(mel[None, None, :])         mel_shrink = torch.nn.functional.interpolate(             me...

[View in documentation](feature_extraction_clap.py_docs.md)

### `min_frequency`

Occurrences: 2

Context: ...        num_mel_filters=feature_size,             min_frequency=frequency_min,             max_frequency=frequenc...

[View in documentation](feature_extraction_clap.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...       - `pad`: the audio is padded.     """      model_input_names = ["input_features", "is_longer"]      def __init...

[View in documentation](feature_extraction_clap.py_docs.md)

### `n_mels`

Occurrences: 1

Context: ...sponds to the number of mel filters             (`n_mels`).         sampling_rate (`int`, *optional*, defa...

[View in documentation](feature_extraction_clap.py_docs.md)

### `n_repeat`

Occurrences: 4

Context: ...      if padding == "repeat":                     n_repeat = int(max_length / len(waveform))                ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `nb_frequency_bins`

Occurrences: 3

Context: ...lf.fft_window_size = fft_window_size         self.nb_frequency_bins = (fft_window_size >> 1) + 1         self.hop_len...

[View in documentation](feature_extraction_clap.py_docs.md)

### `nb_max_samples`

Occurrences: 2

Context: ...    self.max_length_s = max_length_s         self.nb_max_samples = max_length_s * sampling_rate         self.sampl...

[View in documentation](feature_extraction_clap.py_docs.md)

### `num_frequency_bins`

Occurrences: 2

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=self.nb_frequency_bins,             num_mel_filte...

[View in documentation](feature_extraction_clap.py_docs.md)

### `num_mel_filters`

Occurrences: 2

Context: ...requency_bins=self.nb_frequency_bins,             num_mel_filters=feature_size,             min_frequency=frequency...

[View in documentation](feature_extraction_clap.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...y from typing import Any, Optional, Union  import numpy as np import torch  from ...audio_utils import me...

[View in documentation](feature_extraction_clap.py_docs.md)

### `padded_inputs`

Occurrences: 2

Context: ... spectrogram, truncate and pad if needed.         padded_inputs = [             self._get_input_mel(waveform, max...

[View in documentation](feature_extraction_clap.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ...rm is computed on windows of 400 samples.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `power_to_db`

Occurrences: 1

Context: ...For more details see the             `audio_utils.power_to_db` function         truncation (`str`, *optional*, ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `rand_idx`

Occurrences: 2

Context: ...andomly select one audio to be longer             rand_idx = np.random.randint(0, len(input_mel))           ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `rand_trunc`

Occurrences: 5

Context: ...btained from the padded audio.                 - `rand_trunc` will select a random crop of the mel spectrogram...

[View in documentation](feature_extraction_clap.py_docs.md)

### `raw_speech`

Occurrences: 21

Context: ..., longer      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_clap.py_docs.md)

### `requires`

Occurrences: 2

Context: ...orType, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)   @requir...

[View in documentation](feature_extraction_clap.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...the audio. Should correspond to silences.         return_attention_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...     sampling_rate: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `sampling_rate`

Occurrences: 21

Context: ...er of mel filters             (`n_mels`).         sampling_rate (`int`, *optional*, defaults to 48000):          ...

[View in documentation](feature_extraction_clap.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...           mel_scale="slaney",         )      def to_dict(self) -> dict[str, Any]:         """         Seri...

[View in documentation](feature_extraction_clap.py_docs.md)

### `top_db`

Occurrences: 4

Context: ...ll not be computed for values above this.         top_db (`float`, *optional*):             The highest de...

[View in documentation](feature_extraction_clap.py_docs.md)

### `torch`

Occurrences: 6

Context: ...t Any, Optional, Union  import numpy as np import torch  from ...audio_utils import mel_filter_bank, spec...

[View in documentation](feature_extraction_clap.py_docs.md)

### `total_frames`

Occurrences: 5

Context: ...ctrogram.T      def _random_mel_fusion(self, mel, total_frames, chunk_frames):         ranges = np.array_split(l...

[View in documentation](feature_extraction_clap.py_docs.md)

### `typing`

Occurrences: 1

Context: ...re extractor class for CLAP."""  import copy from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](feature_extraction_clap.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_clap.py_docs.md)

