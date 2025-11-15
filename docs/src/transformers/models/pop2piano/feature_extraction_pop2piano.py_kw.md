# Keywords: feature_extraction_pop2piano.py

**File**: `src/transformers/models/pop2piano/feature_extraction_pop2piano.py`
**Keywords extracted**: 121

---

## Keyword Index

### `BatchFeature`

Occurrences: 7

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import (     TensorType,     is_ess...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `MelSpectrogram`

Occurrences: 1

Context: ...uence: np.ndarray):         """         Generates MelSpectrogram.          Args:             sequence (`numpy.ndar...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `Optional`

Occurrences: 5

Context: ... Pop2Piano"""  import warnings from typing import Optional, Union  import numpy import numpy as np  from ......

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `Pop2PianoFeatureExtractor`

Occurrences: 2

Context: ...=("essentia", "librosa", "scipy", "torch")) class Pop2PianoFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...able values are:                 - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ls import BatchFeature from ...utils import (     TensorType,     is_essentia_available,     is_librosa_availa...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...None and len(audio.shape) != 1:             raise ValueError(                 f"Expected `audio` to be a singl...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...=return_tensors)          return outputs      def __call__(         self,         audio: Union[np.ndarray, l...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...", "beatsteps", "extrapolated_beatstep"]      def __init__(         self,         sampling_rate: int = 22050...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `_pad`

Occurrences: 3

Context: ...turn padded_batch, extrapolated_beatstep      def _pad(self, features: np.ndarray, add_zero_line=True): ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `a_max`

Occurrences: 1

Context: ...mel_specs = np.log(np.clip(mel_specs, a_min=1e-6, a_max=None))              input_features = np.transpose...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `a_min`

Occurrences: 1

Context: ...        log_mel_specs = np.log(np.clip(mel_specs, a_min=1e-6, a_max=None))              input_features = ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `add_zero_line`

Occurrences: 4

Context: ...eatstep      def _pad(self, features: np.ndarray, add_zero_line=True):         features_shapes = [each_feature.sh...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...pes)][1]) - features_shapes[i][1]                 attention_mask = np.ones(features_shapes[i][:2], dtype=np.int64)...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `attention_mask_`

Occurrences: 1

Context: ...sk:                     processed_features_dict[f"attention_mask_{feature_name}"] = attention_mask          # If we...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `attention_mask_beatsteps`

Occurrences: 2

Context: ...:             `BatchFeature` with attention_mask, attention_mask_beatsteps and attention_mask_extrapolated_beatstep added   ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `attention_mask_extrapolated_beatstep`

Occurrences: 2

Context: ...with attention_mask, attention_mask_beatsteps and attention_mask_extrapolated_beatstep added             to it:             - **attentio...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `attention_mask_padding`

Occurrences: 3

Context: ... (0, features_pad_value), (0, 0))                 attention_mask_padding = (feature_padding[0], feature_padding[1])       ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `attention_masks`

Occurrences: 5

Context: ...ature.shape for each_feature in features]         attention_masks, padded_features = [], []         for i, each_fea...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `audio_length`

Occurrences: 1

Context: ...gs:             audio (`numpy.ndarray` of shape `(audio_length, )` ):                 Raw audio waveform to be p...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `audio_n_sr`

Occurrences: 1

Context: ...eived {sampling_rate}, expected [audio_1_sr, ..., audio_n_sr]."                 )             return_attention...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ..., Union  import numpy import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram from ...featu...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `batch_beatsteps`

Occurrences: 3

Context: ...urn_attention_mask          batch_input_features, batch_beatsteps, batch_ext_beatstep = [], [], []         for sing...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `batch_ext_beatstep`

Occurrences: 3

Context: ...k          batch_input_features, batch_beatsteps, batch_ext_beatstep = [], [], []         for single_raw_audio, single...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `batch_input_features`

Occurrences: 3

Context: ..._mask is None else return_attention_mask          batch_input_features, batch_beatsteps, batch_ext_beatstep = [], [], []...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...    - **attention_mask** numpy.ndarray of shape `(batch_size, max_input_features_seq_length)` --              ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `beat_times`

Occurrences: 17

Context: ...RhythmExtractor2013` algorithm which extracts the beat_times, beat positions and estimates their confidence as...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `beat_times_function`

Occurrences: 2

Context: ...       requires_backends(self, ["scipy"])         beat_times_function = scipy.interpolate.interp1d(             np.aran...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `bounds_error`

Occurrences: 1

Context: ..._times.size),             beat_times,             bounds_error=False,             fill_value="extrapolate",     ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `constant_values`

Occurrences: 3

Context: ...]),),                 "constant",                 constant_values=0,             )             padded_batch.append(...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `each`

Occurrences: 5

Context: ... defaults to 1024):             Step size between each window of the waveform, in samples.         min_f...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `each_feature`

Occurrences: 7

Context: ..., add_zero_line=True):         features_shapes = [each_feature.shape for each_feature in features]         atten...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `each_padded_feature`

Occurrences: 4

Context: ... = ((0, 0), (0, features_pad_value))              each_padded_feature = np.pad(each_feature, feature_padding, "constant...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...num_steps):             start_idx = i             end_idx = min(i + num_steps, num_target_steps)           ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `end_sample`

Occurrences: 7

Context: ...step[start_idx] * self.sampling_rate)             end_sample = int(extrapolated_beatstep[end_idx] * self.sampl...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `essentia`

Occurrences: 6

Context: ...requires   if is_essentia_available():     import essentia     import essentia.standard  if is_librosa_avail...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `essentia.standard`

Occurrences: 2

Context: ...entia_available():     import essentia     import essentia.standard  if is_librosa_available():     import librosa  i...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `essentia_beat_intervals`

Occurrences: 3

Context: ...)         bpm, beat_times, confidence, estimates, essentia_beat_intervals = essentia_tracker(audio)          return bpm, be...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `essentia_tracker`

Occurrences: 2

Context: ...    requires_backends(self, ["essentia"])         essentia_tracker = essentia.standard.RhythmExtractor2013(method="m...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `ext_beats`

Occurrences: 2

Context: ...     fill_value="extrapolate",         )          ext_beats = beat_times_function(             np.linspace(0,...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `extract_rhythm`

Occurrences: 2

Context: ...ray(mel_specs)          return mel_specs      def extract_rhythm(self, audio: np.ndarray):         """         Thi...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `extracts`

Occurrences: 3

Context: ...ormation regarding those methods.      This class extracts rhythm and preprocesses the audio before it is pa...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `extrapolated_beatstep`

Occurrences: 10

Context: ...el_input_names = ["input_features", "beatsteps", "extrapolated_beatstep"]      def __init__(         self,         sampli...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `extrapolated_beatsteps`

Occurrences: 1

Context: ...ated and to get beatsteps. Later we calculate     extrapolated_beatsteps from it to be used in tokenizer. On the other han...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...utils import mel_filter_bank, spectrogram from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import (     Te...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `feature_name`

Occurrences: 5

Context: ...         processed_features_dict = {}         for feature_name, feature_value in inputs.items():             if ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `feature_padding`

Occurrences: 5

Context: ...es_shapes[i][:2], dtype=np.int64)                 feature_padding = ((0, 0), (0, features_pad_value), (0, 0))      ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `feature_size`

Occurrences: 8

Context: ... will be used in the log-mel spectrogram.         feature_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `feature_value`

Occurrences: 3

Context: ...ssed_features_dict = {}         for feature_name, feature_value in inputs.items():             if feature_name ==...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `features_pad_value`

Occurrences: 4

Context: ... if len(each_feature.shape) == 3:                 features_pad_value = max([*zip(*features_shapes)][1]) - features_sha...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `features_shapes`

Occurrences: 8

Context: ...eatures: np.ndarray, add_zero_line=True):         features_shapes = [each_feature.shape for each_feature in feature...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...imes,             bounds_error=False,             fill_value="extrapolate",         )          ext_beats = bea...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...               window=window,                     frame_length=self.window_size,                     hop_length=...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import scipy   logger = logging.get_logger(__name__)   @requires(backends=("essentia", "libr...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ...o which the Fourier transform is applied.         hop_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.import_utils import requires   if is_essentia_available():    ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `input_features`

Occurrences: 11

Context: ...each sequence.     """      model_input_names = ["input_features", "beatsteps", "extrapolated_beatstep"]      def ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `interpolate_beat_times`

Occurrences: 3

Context: ...ence, estimates, essentia_beat_intervals      def interpolate_beat_times(         self, beat_times: numpy.ndarray, steps_p...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `is_batched`

Occurrences: 7

Context: ...      self,         inputs: BatchFeature,         is_batched: bool,         return_attention_mask: bool,      ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `is_essentia_available`

Occurrences: 2

Context: ...eature from ...utils import (     TensorType,     is_essentia_available,     is_librosa_available,     is_scipy_available...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ... (     TensorType,     is_essentia_available,     is_librosa_available,     is_scipy_available,     logging,     require...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...essentia_available,     is_librosa_available,     is_scipy_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `kaiser_best`

Occurrences: 1

Context: ....sampling_rate,                         res_type="kaiser_best",                     )                 else:    ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `librosa`

Occurrences: 4

Context: ...a.standard  if is_librosa_available():     import librosa  if is_scipy_available():     import scipy   logg...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `log_mel_specs`

Occurrences: 2

Context: ...ly np.log to get log mel-spectrograms             log_mel_specs = np.log(np.clip(mel_specs, a_min=1e-6, a_max=Non...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `max_beatsteps_seq_length`

Occurrences: 1

Context: ..._beatsteps** numpy.ndarray of shape `(batch_size, max_beatsteps_seq_length)`             - **attention_mask_extrapolated_bea...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `max_extrapolated_beatstep_seq_length`

Occurrences: 1

Context: ...umpy.ndarray of shape `(batch_size,               max_extrapolated_beatstep_seq_length)`         """          processed_features_dict = ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `max_feature_length`

Occurrences: 4

Context: ... 1         )          sample_indices = []         max_feature_length = 0         for i in range(0, num_target_steps, n...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...    min_frequency=self.min_frequency,             max_frequency=float(self.sampling_rate // 2),             sampl...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `max_input_features_seq_length`

Occurrences: 1

Context: ...ntion_mask** numpy.ndarray of shape `(batch_size, max_input_features_seq_length)` --                 Example :                   ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...py import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram from ...feature_extraction_sequence_...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `mel_filters`

Occurrences: 3

Context: ...ize         self.num_bars = num_bars         self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...sampling_rate,             norm=None,             mel_scale="htk",         )      def mel_spectrogram(self, s...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `mel_specs`

Occurrences: 7

Context: ...spectrogram will be computed.         """         mel_specs = []         for seq in sequence:             win...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `mel_spectrogram`

Occurrences: 2

Context: ...,             mel_scale="htk",         )      def mel_spectrogram(self, sequence: np.ndarray):         """         ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `min_frequency`

Occurrences: 6

Context: ... each window of the waveform, in samples.         min_frequency (`float`, *optional*, defaults to 10.0):         ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ines interval between each sequence.     """      model_input_names = ["input_features", "beatsteps", "extrapolated_b...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `n_extend`

Occurrences: 6

Context: ...es: numpy.ndarray, steps_per_beat: numpy.ndarray, n_extend: numpy.ndarray     ):         """         This me...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `num_bars`

Occurrences: 6

Context: ...ture dimension of the extracted features.         num_bars (`int`, *optional*, defaults to 2):             D...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=(self.window_size // 2) + 1,             num_mel_...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...ncy_bins=(self.window_size // 2) + 1,             num_mel_filters=self.feature_size,             min_frequency=self...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `num_steps`

Occurrences: 3

Context: ...       beatstep = beatstep - beatstep[0]          num_steps = self.num_bars * 4         num_target_steps = le...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `num_target_steps`

Occurrences: 3

Context: ...0]          num_steps = self.num_bars * 4         num_target_steps = len(beatstep)         extrapolated_beatstep = s...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `numpy`

Occurrences: 15

Context: ...rnings from typing import Optional, Union  import numpy import numpy as np  from ...audio_utils import me...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `orig_sr`

Occurrences: 1

Context: ...        single_raw_audio,                         orig_sr=single_sampling_rate,                         tar...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `padded_batch`

Occurrences: 5

Context: ...eature_length, end_sample - start_sample)         padded_batch = []         for start_sample, end_sample in samp...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `padded_feature`

Occurrences: 2

Context: ...ture = audio[start_sample:end_sample]             padded_feature = np.pad(                 feature,               ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `padded_feature_values`

Occurrences: 4

Context: ...feature_name == "input_features":                 padded_feature_values, attention_mask = self._pad(feature_value, add_ze...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `padded_features`

Occurrences: 5

Context: ...ach_feature in features]         attention_masks, padded_features = [], []         for i, each_feature in enumerate...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `padding_value`

Occurrences: 8

Context: ...mpling rate that we forward to the model.         padding_value (`int`, *optional*, defaults to 0):             P...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `preprocess_mel`

Occurrences: 2

Context: ...end)         )          return ext_beats      def preprocess_mel(self, audio: np.ndarray, beatstep: np.ndarray):  ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `processed_features_dict`

Occurrences: 8

Context: ...olated_beatstep_seq_length)`         """          processed_features_dict = {}         for feature_name, feature_value in i...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `raw_audios`

Occurrences: 1

Context: ...ch audio separately when you are passing multiple raw_audios at the same time. "                     f"Receive...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `requires`

Occurrences: 2

Context: ...res_backends, ) from ...utils.import_utils import requires   if is_essentia_available():     import essentia...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `requires_backends`

Occurrences: 4

Context: ...ailable,     is_scipy_available,     logging,     requires_backends, ) from ...utils.import_utils import requires   i...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `res_type`

Occurrences: 1

Context: ...et_sr=self.sampling_rate,                         res_type="kaiser_best",                     )             ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `return_attention_mask`

Occurrences: 15

Context: ...: BatchFeature,         is_batched: bool,         return_attention_mask: bool,         return_tensors: Optional[Union[str...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...ool,         return_attention_mask: bool,         return_tensors: Optional[Union[str, TensorType]] = None,     ): ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `sample_indices`

Occurrences: 3

Context: ...nd=(self.num_bars + 1) * 4 + 1         )          sample_indices = []         max_feature_length = 0         for i...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `sampling_rate`

Occurrences: 32

Context: ...zer. On the other hand audio is resampled to self.sampling_rate     and preprocessed and then log mel spectogram ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `scipy`

Occurrences: 6

Context: ...port librosa  if is_scipy_available():     import scipy   logger = logging.get_logger(__name__)   @requir...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `single_raw_audio`

Occurrences: 5

Context: ...teps, batch_ext_beatstep = [], [], []         for single_raw_audio, single_sampling_rate in zip(audio, sampling_rate...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `single_sampling_rate`

Occurrences: 7

Context: ...atstep = [], [], []         for single_raw_audio, single_sampling_rate in zip(audio, sampling_rate):             bpm, be...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...ange(0, num_target_steps, num_steps):             start_idx = i             end_idx = min(i + num_steps, num_...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `start_sample`

Occurrences: 7

Context: ... min(i + num_steps, num_target_steps)             start_sample = int(extrapolated_beatstep[start_idx] * self.sam...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `steps_per_beat`

Occurrences: 8

Context: ...t_times(         self, beat_times: numpy.ndarray, steps_per_beat: numpy.ndarray, n_extend: numpy.ndarray     ):   ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `target_sr`

Occurrences: 1

Context: ..._sr=single_sampling_rate,                         target_sr=self.sampling_rate,                         res_t...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...  outputs = BatchFeature(processed_features_dict, tensor_type=return_tensors)          return outputs      def ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `that`

Occurrences: 5

Context: ...ssed and then log mel spectogram is computed from that to be used in our transformer model.      Args:  ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ctor class for Pop2Piano"""  import warnings from typing import Optional, Union  import numpy import numpy...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `warnings`

Occurrences: 2

Context: ..."Feature extractor class for Pop2Piano"""  import warnings from typing import Optional, Union  import numpy ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `window_size`

Occurrences: 7

Context: ...the audio. Should correspond to silences.         window_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

### `zero_array_len`

Occurrences: 3

Context: ...te each examples using zero array                 zero_array_len = max([*zip(*features_shapes)][1])               ...

[View in documentation](feature_extraction_pop2piano.py_docs.md)

