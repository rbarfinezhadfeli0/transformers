# Keywords: feature_extraction_speech_to_text.py

**File**: `src/transformers/models/speech_to_text/feature_extraction_speech_to_text.py`
**Keywords extracted**: 72

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...tor class for Speech2Text """  from typing import Optional, Union  import numpy as np  from ...audio_utils i...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `PaddingStrategy`

Occurrences: 4

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, is_speech_available, logging   if is...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `Speech2TextFeatureExtractor`

Occurrences: 3

Context: ...di  logger = logging.get_logger(__name__)   class Speech2TextFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, is_speech_available, logging   if is_speech_avai...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `TorchAudio`

Occurrences: 3

Context: ...ts mel-filter bank features from raw speech using TorchAudio if installed or using numpy     otherwise, and ap...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...n zip(input_features, lengths)         ]      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s = ["input_features", "attention_mask"]      def __init__(         self,         feature_size=80,         s...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `_extract_fbank_features`

Occurrences: 2

Context: ...w_function(400, "povey", periodic=False)      def _extract_fbank_features(         self,         waveform: np.ndarray,     ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ... """      model_input_names = ["input_features", "attention_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs   _...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `do_ceptral_normalize`

Occurrences: 5

Context: ...when VAD cutoff is present in the signal.         do_ceptral_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...# convert into correct format for padding         encoded_inputs = BatchFeature({"input_features": features})     ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts mel-filter bank features from raw speech using To...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ...filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...ion to the extracted features.      Args:         feature_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `fft_length`

Occurrences: 1

Context: ...,                 hop_length=160,                 fft_length=512,                 power=2.0,                 c...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...orm,                 self.window,                 frame_length=400,                 hop_length=160,             ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ..._speech_available():             waveform = torch.from_numpy(waveform).unsqueeze(0)             features = ta_...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...io.compliance.kaldi as ta_kaldi  logger = logging.get_logger(__name__)   class Speech2TextFeatureExtractor(Seq...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...                frame_length=400,                 hop_length=160,                 fft_length=512,             ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...cted features.     """      model_input_names = ["input_features", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `input_length`

Occurrences: 5

Context: ...ef utterance_cmvn(         x: np.ndarray,         input_length: int,         normalize_means: Optional[bool] = T...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `is_speech_available`

Occurrences: 4

Context: ...from ...utils import PaddingStrategy, TensorType, is_speech_available, logging   if is_speech_available():     import t...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...    mel_filters=self.mel_filters,                 log_mel="log",                 mel_floor=1.19209295507812...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `log_mel_fbank`

Occurrences: 1

Context: ...imilar effect as `mel_floor`. It reduces the high log_mel_fbank             values for signals with hard-zero sec...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...                min_frequency=20,                 max_frequency=sampling_rate // 2,                 sampling_rate...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...nion[bool, str, PaddingStrategy] = False,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `mel_filters`

Occurrences: 5

Context: ...        if not is_speech_available():             mel_filters = mel_filter_bank(                 num_frequency_...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `mel_floor`

Occurrences: 2

Context: ...ing.             Dithering has similar effect as `mel_floor`. It reduces the high log_mel_fbank             v...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ..._rate,                 norm=None,                 mel_scale="kaldi",                 triangularize_in_mel_spa...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...um_mel_filters=self.num_mel_bins,                 min_frequency=20,                 max_frequency=sampling_rate /...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ce normalize the extracted features.     """      model_input_names = ["input_features", "attention_mask"]      def _...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `normalize`

Occurrences: 5

Context: ... `True`):             Whether or not to zero-mean normalize the extracted features.         normalize_vars (`...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `normalize_means`

Occurrences: 7

Context: ...ance normalization to extracted features.         normalize_means (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `normalize_vars`

Occurrences: 7

Context: ...ro-mean normalize the extracted features.         normalize_vars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...   mel_filters = mel_filter_bank(                 num_frequency_bins=257,                 num_mel_filters=self.num_mel...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `num_mel_bins`

Occurrences: 7

Context: ...d be digitalized expressed in hertz (Hz).         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...          num_frequency_bins=257,                 num_mel_filters=self.num_mel_bins,                 min_frequency=...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...t """  from typing import Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...= None,         truncation: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `padded_inputs`

Occurrences: 10

Context: ...tchFeature({"input_features": features})          padded_inputs = self.pad(             encoded_inputs,          ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `padding_value`

Occurrences: 8

Context: ...            Number of Mel-frequency bins.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `raw_speech`

Occurrences: 21

Context: ...       ]      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `remove_dc_offset`

Occurrences: 1

Context: ... mel_floor=1.192092955078125e-07,                 remove_dc_offset=True,             ).T         return features    ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ...self.normalize_vars = normalize_vars         self.return_attention_mask = True          if not is_speech_available():    ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `sample_frequency`

Occurrences: 1

Context: ...  num_mel_bins=self.num_mel_bins,                 sample_frequency=self.sampling_rate,             )             fea...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 18

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `ta_kaldi`

Occurrences: 2

Context: ...t torch     import torchaudio.compliance.kaldi as ta_kaldi  logger = logging.get_logger(__name__)   class Sp...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `torch`

Occurrences: 3

Context: ...e, logging   if is_speech_available():     import torch     import torchaudio.compliance.kaldi as ta_kald...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `torchaudio.compliance.kaldi`

Occurrences: 1

Context: ...s_speech_available():     import torch     import torchaudio.compliance.kaldi as ta_kaldi  logger = logging.get_logger(__name__...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `triangularize_in_mel_space`

Occurrences: 1

Context: ...               mel_scale="kaldi",                 triangularize_in_mel_space=True,             )              self.mel_filters...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Feature extractor class for Speech2Text """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `utterance_cmvn`

Occurrences: 2

Context: ...       return features      @staticmethod     def utterance_cmvn(         x: np.ndarray,         input_length: int...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_speech_to_text.py_docs.md)

