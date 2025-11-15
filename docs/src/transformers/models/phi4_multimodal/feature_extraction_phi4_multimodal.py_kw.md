# Keywords: feature_extraction_phi4_multimodal.py

**File**: `src/transformers/models/phi4_multimodal/feature_extraction_phi4_multimodal.py`
**Keywords extracted**: 82

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import AudioInput, mel_filter_bank from ...feature_extraction_seque...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `BatchFeature`

Occurrences: 6

Context: ...reExtractor from ...image_processing_utils import BatchFeature from ...utils import TensorType, is_torch_availab...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...ct_fbank_features(         self, waveform: "torch.FloatTensor", audio_lengths: "torch.Tensor", device: str = "c...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...STFT computation if available, otherwise a slower NumPy based one.          Args:             raw_speech ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `Optional`

Occurrences: 8

Context: ... class for Phi4Multimodal """  from typing import Optional, Union  import numpy as np  from ...audio_utils i...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `Phi4MultimodalFeatureExtractor`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   class Phi4MultimodalFeatureExtractor(SequenceFeatureExtractor):     model_input_names ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `PyTorch`

Occurrences: 8

Context: ...or several audio sequence(s). Implementation uses PyTorch for         the STFT computation if available, ot...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...image_processing_utils import BatchFeatur...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ng_utils import BatchFeature from ...utils import TensorType, is_torch_available, logging   if is_torch_availa...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...            mel_scale="kaldi",         )      def __call__(         self,         raw_speech: AudioInput,   ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...io_embed_sizes", "audio_attention_mask"]      def __init__(         self,         feature_size: int = 80,   ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `_compute_audio_embed_size`

Occurrences: 2

Context: ...udio_feat_stride         audio_embed_sizes = self._compute_audio_embed_size(feature_lengths)          feature_attention_mask ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `_torch_extract_fbank_features`

Occurrences: 2

Context: ...puts.audio_lengths          input_features = self._torch_extract_fbank_features(input_features, audio_lengths, device)          f...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_attention_mask`

Occurrences: 3

Context: ... = ["audio_input_features", "audio_embed_sizes", "audio_attention_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_compression_rate`

Occurrences: 5

Context: ...0.97,         padding_value: float = 0.0,         audio_compression_rate: int = 8,         audio_downsample_rate: int = 1,...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_downsample_rate`

Occurrences: 5

Context: ...         audio_compression_rate: int = 8,         audio_downsample_rate: int = 1,         audio_feat_stride: int = 1,    ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_embed_sizes`

Occurrences: 4

Context: ...    model_input_names = ["audio_input_features", "audio_embed_sizes", "audio_attention_mask"]      def __init__(     ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_feat_stride`

Occurrences: 4

Context: ...,         audio_downsample_rate: int = 1,         audio_feat_stride: int = 1,         mel_min_frequency: float = 0,  ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_frames`

Occurrences: 3

Context: ...log_spec      def _compute_audio_embed_size(self, audio_frames):         integer = audio_frames // self.audio_co...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_input_features`

Occurrences: 5

Context: ...uenceFeatureExtractor):     model_input_names = ["audio_input_features", "audio_embed_sizes", "audio_attention_mask"]   ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_lengths`

Occurrences: 14

Context: ...eature_length, feature_size).                 - **audio_lengths** -- Length of each audio sample in the batch, sh...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `audio_utils`

Occurrences: 2

Context: ...port Optional, Union  import numpy as np  from ...audio_utils import AudioInput, mel_filter_bank from ...featur...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `batch_idxs_down`

Occurrences: 3

Context: ...f to_mask_batch_idxs.numel() > 0:                 batch_idxs_down = (audio_lengths[to_mask_batch_idxs] - self.win_l...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `batch_idxs_up`

Occurrences: 3

Context: ...in_length) // self.hop_length + 1                 batch_idxs_up = (audio_lengths[to_mask_batch_idxs] // self.hop_...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...atures extracted from the raw audio input, shape (batch_size, max_feature_length, feature_size).              ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `batched_speech`

Occurrences: 2

Context: ...# convert into correct format for padding         batched_speech = BatchFeature(data={"audio_input_features": raw_...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `feature_attention_mask`

Occurrences: 5

Context: ...ompute_audio_embed_size(feature_lengths)          feature_attention_mask = (             torch.arange(0, feature_lengths.m...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ..._utils import AudioInput, mel_filter_bank from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...image_pro...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `feature_lengths`

Occurrences: 8

Context: ...s(input_features, audio_lengths, device)          feature_lengths = (audio_lengths - self.win_length) // self.hop_l...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ...n_mask"]      def __init__(         self,         feature_size: int = 80,         sampling_rate: int = 16000,   ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `fft_window`

Occurrences: 2

Context: ...ram of the batched waveforms.         """         fft_window = torch.hamming_window(self.win_length, periodic=...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `frames_prev`

Occurrences: 4

Context: ...mphasis first order filter on fft windows         frames_prev = torch.roll(frames, 1, dims=-1)         frames_p...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...gular mel filter bank         mel_filters = torch.from_numpy(self.mel_filters).to(device, torch.float32)      ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class Phi4MultimodalFeatureExtractor(...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `hamming_window`

Occurrences: 1

Context: ...waveforms.         """         fft_window = torch.hamming_window(self.win_length, periodic=False, device=device, d...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `hop_length`

Occurrences: 7

Context: ...= 80,         sampling_rate: int = 16000,         hop_length: int = 160,         n_fft: int = 512,         win...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...image_processing_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `input_features`

Occurrences: 4

Context: ...           return_tensors="pt",         )         input_features = padded_inputs.audio_input_features.squeeze(-1) ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `is_batched_sequence`

Occurrences: 3

Context: ...        raw_speech = raw_speech.mean(-1)          is_batched_sequence = isinstance(raw_speech, (list, tuple))         i...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `is_batched_torch`

Occurrences: 3

Context: ...tensor(speech) for speech in raw_speech]          is_batched_torch = isinstance(raw_speech, torch.Tensor) and len(ra...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ort BatchFeature from ...utils import TensorType, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `log_spec`

Occurrences: 4

Context: ...lf.mel_filters).to(device, torch.float32)         log_spec = torch.clamp(spec_power @ mel_filters, min=1.0) ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ... = frames[to_mask_batch_idxs, offset_idx:max_idx].masked_fill_(mask, 0)                 frames[to_mask_batch_idx...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `masked_frames`

Occurrences: 2

Context: ...).expand(-1, -1, self.win_length)                 masked_frames = frames[to_mask_batch_idxs, offset_idx:max_idx]....

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `max_audio_length`

Occurrences: 2

Context: ...veform (torch.FloatTensor` of shape `(batch_size, max_audio_length)`):                 The batched waveforms.       ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `max_feature_length`

Occurrences: 3

Context: ...cted from the raw audio input, shape (batch_size, max_feature_length, feature_size).                 - **audio_lengths...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...     min_frequency=mel_min_frequency,             max_frequency=mel_max_frequency,             sampling_rate=self...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `max_idx`

Occurrences: 4

Context: ...ffset_idx = batch_idxs_down.min()                 max_idx = batch_idxs_up.max()                  mask = tor...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...      padding: Optional[str] = "longest",         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...mpy as np  from ...audio_utils import AudioInput, mel_filter_bank from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `mel_filters`

Occurrences: 4

Context: ...dio_feat_stride = audio_feat_stride          self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `mel_max_frequency`

Occurrences: 2

Context: ... 1,         mel_min_frequency: float = 0,         mel_max_frequency: float = 7690,         **kwargs,     ):         s...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `mel_min_frequency`

Occurrences: 2

Context: ... = 1,         audio_feat_stride: int = 1,         mel_min_frequency: float = 0,         mel_max_frequency: float = 76...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...     triangularize_in_mel_space=True,             mel_scale="kaldi",         )      def __call__(         sel...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...   num_mel_filters=self.feature_size,             min_frequency=mel_min_frequency,             max_frequency=mel_...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...alFeatureExtractor(SequenceFeatureExtractor):     model_input_names = ["audio_input_features", "audio_embed_sizes", "...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `n_fft`

Occurrences: 5

Context: ...t = 16000,         hop_length: int = 160,         n_fft: int = 512,         win_length: int = 400,       ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=self.n_fft // 2 + 1,             num_mel_filters=...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...m_frequency_bins=self.n_fft // 2 + 1,             num_mel_filters=self.feature_size,             min_frequency=mel_...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...l """  from typing import Optional, Union  import numpy as np  from ...audio_utils import AudioInput, mel...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `offset_idx`

Occurrences: 6

Context: ...tch_idxs] // self.hop_length) - 1                 offset_idx = batch_idxs_down.min()                 max_idx =...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...     sampling_rate: Optional[int] = None,         pad_to_multiple_of: Optional[int] = None,         padding: Optional[...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `padded_inputs`

Occurrences: 3

Context: ..._speech, "audio_lengths": audio_lengths})         padded_inputs = self.pad(             batched_speech,          ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...= 400,         preemphasis: float = 0.97,         padding_value: float = 0.0,         audio_compression_rate: int...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `raw_speech`

Occurrences: 24

Context: ...       )      def __call__(         self,         raw_speech: AudioInput,         sampling_rate: Optional[int]...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ... Optional[Union[str, TensorType]] = None,         return_attention_mask: Optional[bool] = True,         device: Optional[...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...= None,         truncation: bool = False,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `sampling_rate`

Occurrences: 15

Context: ...    self,         feature_size: int = 80,         sampling_rate: int = 16000,         hop_length: int = 160,     ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `spec_power`

Occurrences: 2

Context: ...h.complex64)          spec = torch.abs(S)         spec_power = spec**2          # apply triangular mel filter ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `spectogram_batch`

Occurrences: 1

Context: ...O; @eustlb, move this to audio_utils in a general spectogram_batch function that handles torch and numpy     def _to...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_mask          return BatchFeature(data=data, tensor_type=return_tensors)      # TODO; @eustlb, move this t...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `to_mask_batch_idxs`

Occurrences: 7

Context: ...            # concerned batch indices             to_mask_batch_idxs = torch.arange(batch_size)[audio_lengths != audio...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `torch`

Occurrences: 30

Context: ...le, logging   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class P...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `triangularize_in_mel_space`

Occurrences: 1

Context: ...    sampling_rate=self.sampling_rate,             triangularize_in_mel_space=True,             mel_scale="kaldi",         )   ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """ Processor class for Phi4Multimodal """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

### `win_length`

Occurrences: 9

Context: ...gth: int = 160,         n_fft: int = 512,         win_length: int = 400,         preemphasis: float = 0.97,   ...

[View in documentation](feature_extraction_phi4_multimodal.py_docs.md)

