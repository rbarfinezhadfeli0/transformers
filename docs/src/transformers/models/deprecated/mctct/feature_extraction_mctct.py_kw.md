# Keywords: feature_extraction_mctct.py

**File**: `src/transformers/models/deprecated/mctct/feature_extraction_mctct.py`
**Keywords extracted**: 76

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...xtractor from ....feature_extraction_utils import BatchFeature from ....file_utils import PaddingStrategy, Tenso...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `Flashlight`

Occurrences: 3

Context: ...hose methods. This     code has been adapted from Flashlight's C++ code. For more information about the implem...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `MCTCTFeatureExtractor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class MCTCTFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...tractor class for M-CTC-T """  from typing import Optional, Union  import numpy as np  from ....audio_utils ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `PaddingStrategy`

Occurrences: 4

Context: ...ls import BatchFeature from ....file_utils import PaddingStrategy, TensorType from ....utils import logging   logge...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ...from ....feature_extraction_sequence_utils import SequenceFeatureExtractor from ....feature_extraction_utils import BatchFea...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ature from ....file_utils import PaddingStrategy, TensorType from ....utils import logging   logger = logging....

[View in documentation](feature_extraction_mctct.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...or x, n in zip(input_features, lengths)]      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s = ["input_features", "attention_mask"]      def __init__(         self,         feature_size=80,         s...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `_extract_mfsc_features`

Occurrences: 2

Context: ...    self.n_freqs = (self.n_fft // 2) + 1      def _extract_mfsc_features(self, one_waveform: np.ndarray) -> np.ndarray:   ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `_normalize_one`

Occurrences: 2

Context: ...        )         return msfc_features.T      def _normalize_one(self, x, input_length, padding_value):         # ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ... """      model_input_names = ["input_features", "attention_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...ort Optional, Union  import numpy as np  from ....audio_utils import mel_filter_bank, optimal_fft_length, spect...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...# convert into correct format for padding         encoded_inputs = BatchFeature({"input_features": features})     ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...fft_length, spectrogram, window_function from ....feature_extraction_sequence_utils import SequenceFeatureExtractor from ....feature_...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ce_utils import SequenceFeatureExtractor from ....feature_extraction_utils import BatchFeature from ....file_utils import Pa...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `feature_size`

Occurrences: 7

Context: ...by-step in the implementation.      Args:         feature_size (`int`, defaults to 80):             The feature ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `fft_length`

Occurrences: 1

Context: ...       hop_length=self.sample_stride,             fft_length=self.n_fft,             center=False,            ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `file_utils`

Occurrences: 3

Context: ...ure_extraction_utils import BatchFeature from ....file_utils import PaddingStrategy, TensorType from ....utils...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...nal_scale,             window=window,             frame_length=self.sample_size,             hop_length=self.sam...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `frame_signal_scale`

Occurrences: 5

Context: ... be accessible via `torch.{win_function}`         frame_signal_scale (`float`, defaults to 32768.0):             Const...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class MCTCTFeatureExtractor(SequenceF...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `hamming_window`

Occurrences: 3

Context: ...window         win_function (`str`, defaults to `"hamming_window"`):             Name for the window function used...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ... that is used to fill the padding values.         hop_length (`int`, defaults to 10):             Number of au...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...cted features.     """      model_input_names = ["input_features", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `input_length`

Occurrences: 5

Context: ... msfc_features.T      def _normalize_one(self, x, input_length, padding_value):         # make sure we normalize...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...            mel_floor=self.mel_floor,             log_mel="log",         )         return msfc_features.T  ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PaddingStrategy, TensorType from ....utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ..._size,             min_frequency=0.0,             max_frequency=self.sampling_rate / 2.0,             sampling_ra...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...nion[bool, str, PaddingStrategy] = False,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...  import numpy as np  from ....audio_utils import mel_filter_bank, optimal_fft_length, spectrogram, window_function...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `mel_filters`

Occurrences: 1

Context: ...  preemphasis=self.preemphasis_coeff,             mel_filters=fbanks,             mel_floor=self.mel_floor,    ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `mel_floor`

Occurrences: 6

Context: ...lied in applying Pre-emphasis before DFT.         mel_floor (`float` defaults to 1.0):             Minimum va...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `mel_frequency`

Occurrences: 1

Context: ... of the extracted features. This is the number of mel_frequency         sampling_rate (`int`, defaults to 16000):...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...   num_mel_filters=self.feature_size,             min_frequency=0.0,             max_frequency=self.sampling_rate...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ce normalize the extracted features.     """      model_input_names = ["input_features", "attention_mask"]      def _...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `msfc_features`

Occurrences: 2

Context: ...pling_rate=self.sampling_rate,         )          msfc_features = spectrogram(             one_waveform * self.fr...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `n_fft`

Occurrences: 3

Context: ... hop_length * sampling_rate // 1000          self.n_fft = optimal_fft_length(self.sample_size)         se...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `n_freqs`

Occurrences: 2

Context: ...optimal_fft_length(self.sample_size)         self.n_freqs = (self.n_fft // 2) + 1      def _extract_mfsc_fe...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `normalize`

Occurrences: 5

Context: ... `True`):             Whether or not to zero-mean normalize the extracted features.         normalize_vars (`...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `normalize_means`

Occurrences: 6

Context: ...    Minimum value of mel frequency banks.         normalize_means (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `normalize_vars`

Occurrences: 6

Context: ...ro-mean normalize the extracted features.         normalize_vars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...n)          fbanks = mel_filter_bank(             num_frequency_bins=self.n_freqs,             num_mel_filters=self.fe...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...     num_frequency_bins=self.n_freqs,             num_mel_filters=self.feature_size,             min_frequency=0.0,...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...T """  from typing import Optional, Union  import numpy as np  from ....audio_utils import mel_filter_ban...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `one_waveform`

Occurrences: 4

Context: ...t // 2) + 1      def _extract_mfsc_features(self, one_waveform: np.ndarray) -> np.ndarray:         """         E...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `optimal_fft_length`

Occurrences: 2

Context: ... np  from ....audio_utils import mel_filter_bank, optimal_fft_length, spectrogram, window_function from ....feature_ex...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...= None,         truncation: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_attention_m...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `padded_inputs`

Occurrences: 10

Context: ...tchFeature({"input_features": features})          padded_inputs = self.pad(             encoded_inputs,          ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `padding_value`

Occurrences: 10

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, defaults to 0.0):             The value...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `preemphasis_coeff`

Occurrences: 5

Context: ... creating the frames before applying DFT.         preemphasis_coeff (`float`, defaults to 0.97):             Constant...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `raw_speech`

Occurrences: 21

Context: ...engths)]      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `return_attention_mask`

Occurrences: 6

Context: ..._means=True,         normalize_vars=True,         return_attention_mask=False,         **kwargs,     ):         super()._...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rn_attention_mask: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `sample_size`

Occurrences: 5

Context: ...ention_mask = return_attention_mask          self.sample_size = win_length * sampling_rate // 1000         self...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `sample_stride`

Occurrences: 2

Context: ...= win_length * sampling_rate // 1000         self.sample_stride = hop_length * sampling_rate // 1000          sel...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `sampling_rate`

Occurrences: 21

Context: ...ures. This is the number of mel_frequency         sampling_rate (`int`, defaults to 16000):             The sampl...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""" Feature extractor class for M-CTC-T """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `win_function`

Occurrences: 8

Context: ... 25):             Number of ms per window         win_function (`str`, defaults to `"hamming_window"`):         ...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `win_length`

Occurrences: 5

Context: ...se referred to as "shift" in many papers.         win_length (`int`, defaults to 25):             Number of ms...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `window_function`

Occurrences: 3

Context: ...mel_filter_bank, optimal_fft_length, spectrogram, window_function from ....feature_extraction_sequence_utils import...

[View in documentation](feature_extraction_mctct.py_docs.md)

### `window_length`

Occurrences: 2

Context: ...ing_window":             window = window_function(window_length=self.sample_size, name=self.win_function, periodi...

[View in documentation](feature_extraction_mctct.py_docs.md)

