# Keywords: feature_extraction_musicgen_melody.py

**File**: `src/transformers/models/musicgen_melody/feature_extraction_musicgen_melody.py`
**Keywords extracted**: 74

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorType, is_torch_availab...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `MusicgenMelody`

Occurrences: 1

Context: ...uenceFeatureExtractor):     r"""     Constructs a MusicgenMelody feature extractor.      This feature extractor in...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `MusicgenMelodyFeatureExtractor`

Occurrences: 2

Context: ...me__)   @requires(backends=("torchaudio",)) class MusicgenMelodyFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `PaddingStrategy`

Occurrences: 1

Context: ...>              padding (`bool`, `str` or [`~utils.PaddingStrategy`], *optional*, defaults to `True`):              ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import TensorType, is_torch_available, is_torchaudio_available, log...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...wav = wav.squeeze(1)          return wav      def __call__(         self,         audio: Union[np.ndarray, l...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  model_input_names = ["input_features"]      def __init__(         self,         feature_size=12,         s...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `_extract_stem_indices`

Occurrences: 2

Context: ...dx, value=1)          return norm_chroma      def _extract_stem_indices(self, audio, sampling_rate=None):         """    ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `_torch_extract_fbank_features`

Occurrences: 2

Context: ...        self.stem_indices = stem_indices      def _torch_extract_fbank_features(self, waveform: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...          <Tip>              For Whisper models, `attention_mask` should always be passed for batched inference, t...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `audio`

Occurrences: 51

Context: ...ds.      This class extracts chroma features from audio processed by [Demucs](https://github.com/adefosse...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `audio_length`

Occurrences: 5

Context: ...` of shape `(batch_size, num_stems, channel_size, audio_length)`):                 The output of the Demucs mode...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...audio_utils import chroma_filter_bank from ...feature_extract...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...rgs:             audio (`torch.Tensor` of shape `(batch_size, num_stems, channel_size, audio_length)`):       ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `batched_speech`

Occurrences: 2

Context: ...[stereo.mean(dim=0) for stereo in audio]          batched_speech = BatchFeature({"input_features": audio})        ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `channel_size`

Occurrences: 3

Context: ...(`torch.Tensor` of shape `(batch_size, num_stems, channel_size, audio_length)`):                 The output of t...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `chroma_filter_bank`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import chroma_filter_bank from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `chroma_filters`

Occurrences: 4

Context: ...  self.sampling_rate = sampling_rate         self.chroma_filters = torch.from_numpy(             chroma_filter_ban...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `chunk_length`

Occurrences: 5

Context: ...to obtain the Mel Frequency coefficients.         chunk_length (`int`, *optional*, defaults to 30):             ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs    ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts chroma features from audio processed by [Demucs](...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ... ...audio_utils import chroma_filter_bank from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...ut = copy.deepcopy(self.__dict__)         output["feature_extractor_type"] = self.__class__.__name__         if "mel_filte...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...ectly from raw audio waveform.      Args:         feature_size (`int`, *optional*, defaults to 12):             ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...sampling_rate         self.chroma_filters = torch.from_numpy(             chroma_filter_bank(sampling_rate=sam...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ilable():     import torchaudio  logger = logging.get_logger(__name__)   @requires(backends=("torchaudio",)) c...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `hop_length`

Occurrences: 7

Context: ...d be digitalized expressed in hertz (Hz).         hop_length (`int`, *optional*, defaults to 4096):           ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...e, is_torchaudio_available, logging from ...utils.import_utils import requires   if is_torch_available():     im...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `input_features`

Occurrences: 6

Context: ...ts are passed.     """      model_input_names = ["input_features"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `is_batched`

Occurrences: 7

Context: ...5, lowpass_filter_width=24             )          is_batched = isinstance(audio, (np.ndarray, torch.Tensor)) a...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort BatchFeature from ...utils import TensorType, is_torch_available, is_torchaudio_available, logging from ...utils.i...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...m ...utils import TensorType, is_torch_available, is_torchaudio_available, logging from ...utils.import_utils import requir...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `lowpass_filter_width`

Occurrences: 2

Context: ...sampling_rate, self.sampling_rate, rolloff=0.945, lowpass_filter_width=24             )          # [batch_size, 1, audio...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `max_length`

Occurrences: 9

Context: ...e,         padding: Optional[str] = True,         max_length: Optional[int] = None,         sampling_rate: Opt...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `mel_filters`

Occurrences: 2

Context: ...ctor_type"] = self.__class__.__name__         if "mel_filters" in output:             del output["mel_filters"]...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `model_doc`

Occurrences: 2

Context: ... https://huggingface.co/docs/transformers/main/en/model_doc/musicgen_melody"             )             audio ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...xtract if demucs outputs are passed.     """      model_input_names = ["input_features"]      def __init__(         s...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `musicgen_melody`

Occurrences: 2

Context: ...uggingface.co/docs/transformers/main/en/model_doc/musicgen_melody"             )             audio = self._extract_...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `n_fft`

Occurrences: 10

Context: ...r or shorter audio             sequences.         n_fft (`int`, *optional*, defaults to 16384):          ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `n_samples`

Occurrences: 2

Context: ...    self.chunk_length = chunk_length         self.n_samples = chunk_length * sampling_rate         self.sampl...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `norm_chroma`

Occurrences: 7

Context: ...spec)          # normalise with max value         norm_chroma = torch.nn.functional.normalize(raw_chroma, p=flo...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `num_chroma`

Occurrences: 4

Context: ...           Size of the Fourier transform.         num_chroma (`int`, *optional*, defaults to 12):             ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  chroma_filter_bank(sampling_rate=sampling_rate, num_frequency_bins=n_fft, tuning=0, num_chroma=num_chroma)         )...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `num_stems`

Occurrences: 3

Context: ...     audio (`torch.Tensor` of shape `(batch_size, num_stems, channel_size, audio_length)`):                 T...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...y from typing import Any, Optional, Union  import numpy as np  from ...audio_utils import chroma_filter_b...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...loat]]],         truncation: bool = True,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `padded_inputs`

Occurrences: 8

Context: ... BatchFeature({"input_features": audio})          padded_inputs = self.pad(             batched_speech,          ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ...            Number of chroma bins to use.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `raw_chroma`

Occurrences: 2

Context: ...      # sum along the frequency dimension         raw_chroma = torch.einsum("cf, ...ft->...ct", self.chroma_fi...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_torch_available():     import torch  if i...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `return_attention_mask`

Occurrences: 9

Context: ...     Padding value used to pad the audio.         return_attention_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `sampling_rate`

Occurrences: 32

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 32000):          ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `stem_indices`

Occurrences: 5

Context: ...tle             bugs.              </Tip>         stem_indices (`list[int]`, *optional*, defaults to `[3, 2]`): ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...n_tensors)          return padded_inputs      def to_dict(self) -> dict[str, Any]:         """         Seri...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `torch`

Occurrences: 28

Context: ...rt requires   if is_torch_available():     import torch  if is_torchaudio_available():     import torchau...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `torchaudio`

Occurrences: 6

Context: ...t torch  if is_torchaudio_available():     import torchaudio  logger = logging.get_logger(__name__)   @require...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r class for Musicgen Melody """  import copy from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...     if sampling_rate is None:             logger.warning_once(                 f"It is strongly recommended to ...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `wav_length`

Occurrences: 3

Context: ... if wav length is not long enough, pad it         wav_length = waveform.shape[-1]         if wav_length < self...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

### `win_length`

Occurrences: 1

Context: ....transforms.Spectrogram(             n_fft=n_fft, win_length=n_fft, hop_length=hop_length, power=2, center=Tru...

[View in documentation](feature_extraction_musicgen_melody.py_docs.md)

