# Keywords: feature_extraction_audio_spectrogram_transformer.py

**File**: `src/transformers/models/audio_spectrogram_transformer/feature_extraction_audio_spectrogram_transformer.py`
**Keywords extracted**: 66

---

## Keyword Index

### `ASTFeatureExtractor`

Occurrences: 3

Context: ...h   logger = logging.get_logger(__name__)   class ASTFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `AudioSet`

Occurrences: 2

Context: ... used to normalize the log-Mel features. Uses the AudioSet mean by default.         std (`float`, *optional*...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorType, is_speech_availa...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... Spectrogram Transformer. """  from typing import Optional, Union  import numpy as np  from ...audio_utils i...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import TensorType, is_speech_available, is_torch_available, logging...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `TorchAudio`

Occurrences: 3

Context: ...ts mel-filter bank features from raw speech using TorchAudio if installed or using numpy     otherwise, pads/t...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...            Whether or not [`~ASTFeatureExtractor.__call__`] should return `attention_mask`.     """      mo...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mes = ["input_values", "attention_mask"]      def __init__(         self,         feature_size=1,         sa...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `_extract_fbank_features`

Occurrences: 2

Context: ...ow_function(400, "hann", periodic=False)      def _extract_fbank_features(         self,         waveform: np.ndarray,     ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ... [`~ASTFeatureExtractor.__call__`] should return `attention_mask`.     """      model_input_names = ["input_values...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...h to pad/truncate the extracted features.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts mel-filter bank features from raw speech using To...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...a mean and standard deviation.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `fft_length`

Occurrences: 1

Context: ...,                 hop_length=160,                 fft_length=512,                 power=2.0,                 c...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...orm,                 self.window,                 frame_length=400,                 hop_length=160,             ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ..._speech_available():             waveform = torch.from_numpy(waveform).unsqueeze(0)             fbank = ta_kal...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class ASTFeatureExtractor(SequenceFea...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...                frame_length=400,                 hop_length=160,                 fft_length=512,             ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `input_values`

Occurrences: 11

Context: ...tention_mask`.     """      model_input_names = ["input_values", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `is_speech_available`

Occurrences: 4

Context: ...ort BatchFeature from ...utils import TensorType, is_speech_available, is_torch_available, logging   if is_speech_avail...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... ...utils import TensorType, is_speech_available, is_torch_available, logging   if is_speech_available():     import t...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...    mel_filters=self.mel_filters,                 log_mel="log",                 mel_floor=1.19209295507812...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...                min_frequency=20,                 max_frequency=sampling_rate // 2,                 sampling_rate...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...            Number of Mel-frequency bins.         max_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `mel_filters`

Occurrences: 5

Context: ...        if not is_speech_available():             mel_filters = mel_filter_bank(                 num_frequency_...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `mel_floor`

Occurrences: 1

Context: ...s,                 log_mel="log",                 mel_floor=1.192092955078125e-07,                 remove_dc_...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ..._rate,                 norm=None,                 mel_scale="kaldi",                 triangularize_in_mel_spa...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...um_mel_filters=self.num_mel_bins,                 min_frequency=20,                 max_frequency=sampling_rate /...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...__`] should return `attention_mask`.     """      model_input_names = ["input_values", "attention_mask"]      def __i...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `n_frames`

Occurrences: 2

Context: ...         fbank = torch.from_numpy(fbank)          n_frames = fbank.shape[0]         difference = max_length ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `normalize`

Occurrences: 5

Context: ...efaults to `True`):             Whether or not to normalize the log-Mel features using `mean` and `std`.     ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...   mel_filters = mel_filter_bank(                 num_frequency_bins=257,                 num_mel_filters=self.num_mel...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `num_mel_bins`

Occurrences: 7

Context: ...d be digitalized expressed in hertz (Hz).         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...          num_frequency_bins=257,                 num_mel_filters=self.num_mel_bins,                 min_frequency=...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `numpy`

Occurrences: 5

Context: .... """  from typing import Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `pad_module`

Occurrences: 2

Context: ...difference         if difference > 0:             pad_module = torch.nn.ZeroPad2d((0, 0, 0, difference))      ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `padded_inputs`

Occurrences: 7

Context: ...ech]          # convert into BatchFeature         padded_inputs = BatchFeature({"input_values": features})       ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ...um_mel_bins=128,         max_length=1024,         padding_value=0.0,         do_normalize=True,         mean=-4.2...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `raw_speech`

Occurrences: 21

Context: ...std * 2)      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `remove_dc_offset`

Occurrences: 1

Context: ... mel_floor=1.192092955078125e-07,                 remove_dc_offset=True,             ).T              fbank = torch....

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...tandard deviation             by default.         return_attention_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...     sampling_rate: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `sample_frequency`

Occurrences: 1

Context: ....fbank(                 waveform,                 sample_frequency=self.sampling_rate,                 window_type="...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `sampling_rate`

Occurrences: 18

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `ta_kaldi`

Occurrences: 2

Context: ...able():     import torchaudio.compliance.kaldi as ta_kaldi  if is_torch_available():     import torch   logg...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `torch`

Occurrences: 5

Context: ... as ta_kaldi  if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class A...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `torchaudio.compliance.kaldi`

Occurrences: 1

Context: ...e, logging   if is_speech_available():     import torchaudio.compliance.kaldi as ta_kaldi  if is_torch_available():     import ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `triangularize_in_mel_space`

Occurrences: 1

Context: ...               mel_scale="kaldi",                 triangularize_in_mel_space=True,             )              self.mel_filters...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...lass for Audio Spectrogram Transformer. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `window_type`

Occurrences: 1

Context: ...ple_frequency=self.sampling_rate,                 window_type="hanning",                 num_mel_bins=self.num_...

[View in documentation](feature_extraction_audio_spectrogram_transformer.py_docs.md)

