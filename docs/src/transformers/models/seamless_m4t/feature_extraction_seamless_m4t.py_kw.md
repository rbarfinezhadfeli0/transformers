# Keywords: feature_extraction_seamless_m4t.py

**File**: `src/transformers/models/seamless_m4t/feature_extraction_seamless_m4t.py`
**Keywords extracted**: 73

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...tor class for SeamlessM4T """  from typing import Optional, Union  import numpy as np  from ...utils import ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `SeamlessM4TFeatureExtractor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class SeamlessM4TFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `TorchAudio`

Occurrences: 2

Context: ...   """         Get mel-filter bank features using TorchAudio. Note that TorchAudio requires 16-bit signed inte...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...rue,         ).T         return features      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s = ["input_features", "attention_mask"]      def __init__(         self,         feature_size=80,         s...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `_extract_fbank_features`

Occurrences: 2

Context: ...ues]          return normed_input_values      def _extract_fbank_features(         self,         waveform: np.ndarray,     ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `acceptable_types`

Occurrences: 2

Context: ...audio is supported for input to {self}")          acceptable_types = (             (torch.Tensor, np.ndarray, tuple,...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ... """      model_input_names = ["input_features", "attention_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...f is_torch_available():     import torch  from ...audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...        Stride used to reshape audios from shape (batch_size,num_frames,num_mel_bins) to             (batch_si...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `do_normalize_per_mel_bins`

Occurrences: 3

Context: ...rn_attention_mask: Optional[bool] = None,         do_normalize_per_mel_bins: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...# convert into correct format for padding         encoded_inputs = BatchFeature({"input_features": features})     ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `expand_dims`

Occurrences: 2

Context: ...             features = [                 (x - np.expand_dims(x.mean(0), 0)) / np.sqrt(np.expand_dims(x.var(0, ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `extracts`

Occurrences: 2

Context: ...ormation regarding those methods.      This class extracts mel-filter bank features from raw speech.      Ar...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ...filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...bank features from raw speech.      Args:         feature_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `fft_length`

Occurrences: 1

Context: ...ngth=400,             hop_length=160,             fft_length=512,             power=2.0,             center=Fa...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...   waveform,             self.window,             frame_length=400,             hop_length=160,             fft_...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   class SeamlessM4TFeatureExtractor(Seq...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...window,             frame_length=400,             hop_length=160,             fft_length=512,             powe...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `input_features`

Occurrences: 11

Context: ..._bins*stride).     """      model_input_names = ["input_features", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `input_values`

Occurrences: 3

Context: ...var_norm     def zero_mean_unit_var_norm(         input_values: list[np.ndarray], attention_mask: list[np.ndarra...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... else (np.ndarray, tuple, list)         )         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...lse self.return_attention_mask         )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ..., Union  import numpy as np  from ...utils import is_torch_available   if is_torch_available():     import torch  from...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...        mel_filters=self.mel_filters,             log_mel="log",             mel_floor=1.192092955078125e-0...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...l_bins,             min_frequency=20,             max_frequency=sampling_rate // 2,             sampling_rate=sam...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...   pad_to_multiple_of: Optional[int] = 2,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...e():     import torch  from ...audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `mel_filters`

Occurrences: 5

Context: ...mask = True         self.stride = stride          mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `mel_floor`

Occurrences: 1

Context: ...l_filters,             log_mel="log",             mel_floor=1.192092955078125e-07,             remove_dc_offs...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...sampling_rate,             norm=None,             mel_scale="kaldi",             triangularize_in_mel_space=T...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...   num_mel_filters=self.num_mel_bins,             min_frequency=20,             max_frequency=sampling_rate // 2,...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...frames//stride,num_mel_bins*stride).     """      model_input_names = ["input_features", "attention_mask"]      def _...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `normed_input_values`

Occurrences: 4

Context: ... = np.array(attention_mask, np.int32)             normed_input_values = []              for vector, length in zip(input...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `normed_slice`

Occurrences: 4

Context: ..._values, attention_mask.sum(-1)):                 normed_slice = (vector - vector[:length].mean()) / np.sqrt(vec...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...attention_mask")          batch_size, num_frames, num_channels = input_features.shape          remainder = num_f...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...ide used to reshape audios from shape (batch_size,num_frames,num_mel_bins) to             (batch_size,num_fram...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...       mel_filters = mel_filter_bank(             num_frequency_bins=257,             num_mel_filters=self.num_mel_bin...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `num_mel_bins`

Occurrences: 7

Context: ...d be digitalized expressed in hertz (Hz).         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...(             num_frequency_bins=257,             num_mel_filters=self.num_mel_bins,             min_frequency=20, ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...T """  from typing import Optional, Union  import numpy as np  from ...utils import is_torch_available   ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...Union[bool, str, PaddingStrategy] = True,         pad_to_multiple_of: Optional[int] = 2,         max_length: Optional[...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `padded_inputs`

Occurrences: 8

Context: ...tchFeature({"input_features": features})          padded_inputs = self.pad(             encoded_inputs,          ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `padding_value`

Occurrences: 6

Context: ...            Number of Mel-frequency bins.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `raw_speech`

Occurrences: 24

Context: ...features      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `remove_dc_offset`

Occurrences: 1

Context: ...     mel_floor=1.192092955078125e-07,             remove_dc_offset=True,         ).T         return features      de...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `return_attention_mask`

Occurrences: 9

Context: ...    self.num_mel_bins = num_mel_bins         self.return_attention_mask = True         self.stride = stride          mel_...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...= None,         truncation: bool = False,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `sampling_rate`

Occurrences: 17

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `shape`

Occurrences: 6

Context: ...):             Stride used to reshape audios from shape (batch_size,num_frames,num_mel_bins) to          ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `torch`

Occurrences: 10

Context: ...h_available   if is_torch_available():     import torch  from ...audio_utils import mel_filter_bank, spec...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2.feature_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm`

Occurrences: 1

Context: ...e, **kwargs)      @staticmethod     # Copied from transformers.models.wav2vec2.feature_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm     def zero_mean_unit_var_norm(         input_va...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `triangularize_in_mel_space`

Occurrences: 1

Context: ...=None,             mel_scale="kaldi",             triangularize_in_mel_space=True,         )          self.mel_filters = mel_f...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Feature extractor class for SeamlessM4T """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

### `zero_mean_unit_var_norm`

Occurrences: 2

Context: ...ture_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm     def zero_mean_unit_var_norm(         input_va...

[View in documentation](feature_extraction_seamless_m4t.py_docs.md)

