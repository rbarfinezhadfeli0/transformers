# Keywords: processing_csm.py

**File**: `src/transformers/models/csm/processing_csm.py`
**Keywords extracted**: 113

---

## Keyword Index

### `AudioInput`

Occurrences: 3

Context: ...mport soundfile as sf  from ...audio_utils import AudioInput, make_list_of_audio from ...feature_extraction_ut...

[View in documentation](processing_csm.py_docs.md)

### `AudioKwargs`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_csm.py_docs.md)

### `AudioProcessor`

Occurrences: 1

Context: ...    ):         # TODO: @eustlb, this should be in AudioProcessor         if not is_soundfile_available():         ...

[View in documentation](processing_csm.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ..._of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils import AudioKwargs, Proc...

[View in documentation](processing_csm.py_docs.md)

### `CsmAudioKwargs`

Occurrences: 2

Context: ..._base import PreTokenizedInput, TextInput   class CsmAudioKwargs(AudioKwargs, total=False):     encoded_length_kwa...

[View in documentation](processing_csm.py_docs.md)

### `CsmProcessor`

Occurrences: 5

Context: ..._kwargs": {"return_tensors": "pt"},     }   class CsmProcessor(ProcessorMixin):     r"""     Constructs a Csm pr...

[View in documentation](processing_csm.py_docs.md)

### `CsmProcessorKwargs`

Occurrences: 5

Context: ...d_length_kwargs: Optional[dict[str, Any]]   class CsmProcessorKwargs(ProcessingKwargs, total=False):     audio_kwargs:...

[View in documentation](processing_csm.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 5

Context: ...r"""     Constructs a Csm processor which wraps [`EncodecFeatureExtractor`] and     [`PretrainedTokenizerFast`] into a sing...

[View in documentation](processing_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Sesame and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_csm.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...f not is_soundfile_available():             raise ImportError("Please install `soundfile` to save audio files."...

[View in documentation](processing_csm.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...atch of audio to be prepared. Each audio can be a NumPy array or PyTorch                 tensor.         ...

[View in documentation](processing_csm.py_docs.md)

### `Path`

Occurrences: 5

Context: ...der the License.  import math from pathlib import Path from typing import Any, Optional, Union  import n...

[View in documentation](processing_csm.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class CsmAudioKwargs(AudioKwargs, to...

[View in documentation](processing_csm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...tractor is a required input.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`]):             The to...

[View in documentation](processing_csm.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...nput.         tokenizer ([`PreTrainedTokenizer`, `PreTrainedTokenizerFast`]):             The tokenizer is a required input...

[View in documentation](processing_csm.py_docs.md)

### `PretrainedTokenizerFast`

Occurrences: 1

Context: ...which wraps [`EncodecFeatureExtractor`] and     [`PretrainedTokenizerFast`] into a single processor that inherits both the ...

[View in documentation](processing_csm.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ture from ...processing_utils import AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_csm.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ssing_utils import AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_csm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...o be prepared. Each audio can be a NumPy array or PyTorch                 tensor.             text (`str`, ...

[View in documentation](processing_csm.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ls.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_csm.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput   class CsmAudioKwargs(AudioKwargs, total=False):...

[View in documentation](processing_csm.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ... Path)) for p in saving_path)):             raise ValueError("Invalid input path. Please provide a string, or ...

[View in documentation](processing_csm.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...okenizer functionalities. See the [`~CsmProcessor.__call__`] for more     information.     The preferred way...

[View in documentation](processing_csm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...chat into a tokenizable string.      """      def __init__(         self,         feature_extractor,        ...

[View in documentation](processing_csm.py_docs.md)

### `_get_encoded_length`

Occurrences: 2

Context: ...emplate=chat_template)      @staticmethod     def _get_encoded_length(audio_length, kernel_sizes=None, strides=None, di...

[View in documentation](processing_csm.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...             "padding_side": "left",             "add_special_tokens": False,         },         "audio_kwargs": {    ...

[View in documentation](processing_csm.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...urned when `audio` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_csm.py_docs.md)

### `audio_array`

Occurrences: 2

Context: ...list = [                 self._get_encoded_length(audio_array.shape[-1], **encoded_length_kwargs) for audio_arr...

[View in documentation](processing_csm.py_docs.md)

### `audio_eos`

Occurrences: 2

Context: ...What are you working on?<|end_of_text|><|AUDIO|><|audio_eos|><|begin_of_text|>[1]I'm figuring out my budget.<...

[View in documentation](processing_csm.py_docs.md)

### `audio_eos_token`

Occurrences: 5

Context: ...udio_token_id          if not hasattr(tokenizer, "audio_eos_token"):             self.audio_eos_token = "<|audio_eo...

[View in documentation](processing_csm.py_docs.md)

### `audio_eos_token_id`

Occurrences: 4

Context: ...udio_eos_token = "<|audio_eos|>"             self.audio_eos_token_id = tokenizer.convert_tokens_to_ids(self.audio_eos_...

[View in documentation](processing_csm.py_docs.md)

### `audio_frame_idxs`

Occurrences: 4

Context: ...fs, dim=0)          if output_labels:             audio_frame_idxs = (data["input_ids"] == self.audio_token_id).nonz...

[View in documentation](processing_csm.py_docs.md)

### `audio_inputs`

Occurrences: 3

Context: ...                   offset += n_audio              audio_inputs = self.feature_extractor(concatenated_audio, **au...

[View in documentation](processing_csm.py_docs.md)

### `audio_kwargs`

Occurrences: 11

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     audio_kwargs: CsmAudioKwargs     _defaults = {         "text_k...

[View in documentation](processing_csm.py_docs.md)

### `audio_length`

Occurrences: 3

Context: ...e)      @staticmethod     def _get_encoded_length(audio_length, kernel_sizes=None, strides=None, dilations=None,...

[View in documentation](processing_csm.py_docs.md)

### `audio_token`

Occurrences: 9

Context: ...e=None,     ):         if not hasattr(tokenizer, "audio_token"):             self.audio_token = "<|AUDIO|>"    ...

[View in documentation](processing_csm.py_docs.md)

### `audio_token_id`

Occurrences: 7

Context: ...  self.audio_token = "<|AUDIO|>"             self.audio_token_id = tokenizer.convert_tokens_to_ids(self.audio_toke...

[View in documentation](processing_csm.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ..._available():     import soundfile as sf  from ...audio_utils import AudioInput, make_list_of_audio from ...fea...

[View in documentation](processing_csm.py_docs.md)

### `audio_value`

Occurrences: 5

Context: ...rate = audio_kwargs["sampling_rate"]          for audio_value, p in zip(audio, saving_path):             if isi...

[View in documentation](processing_csm.py_docs.md)

### `begin_of_text`

Occurrences: 2

Context: ...csm-1b")          processor(             text=["<|begin_of_text|>[0]What are you working on?<|end_of_text|><|AUDI...

[View in documentation](processing_csm.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_csm.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...      "sampling_rate": 24000,         },         "common_kwargs": {"return_tensors": "pt"},     }   class CsmProc...

[View in documentation](processing_csm.py_docs.md)

### `concatenated_audio`

Occurrences: 4

Context: ...t supported by the feature extractor              concatenated_audio, input_values_cutoffs = [], []             offset...

[View in documentation](processing_csm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...IO|>"             self.audio_token_id = tokenizer.convert_tokens_to_ids(self.audio_token)         else:             self....

[View in documentation](processing_csm.py_docs.md)

### `cur_length`

Occurrences: 9

Context: ...r to use causal convolutions.         """         cur_length = audio_length          if kernel_sizes is None o...

[View in documentation](processing_csm.py_docs.md)

### `cut_idxs`

Occurrences: 5

Context: ...tack the audio cut idxs             max_len = max(cut_idxs.shape[-1] for cut_idxs in input_values_cutoffs)  ...

[View in documentation](processing_csm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...rom transformers import CsmProcessor         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](processing_csm.py_docs.md)

### `depth_decoder_labels_ratio`

Occurrences: 4

Context: ...   output_labels: Optional[bool] = False,         depth_decoder_labels_ratio: Optional[float] = 1.0,         **kwargs: Unpack[...

[View in documentation](processing_csm.py_docs.md)

### `effective_kernel_size`

Occurrences: 2

Context: ...ip(kernel_sizes, strides, dilations):             effective_kernel_size = (kernel_size - 1) * dilation + 1             pa...

[View in documentation](processing_csm.py_docs.md)

### `encoded_length_kwargs`

Occurrences: 5

Context: ...ass CsmAudioKwargs(AudioKwargs, total=False):     encoded_length_kwargs: Optional[dict[str, Any]]   class CsmProcessorKwa...

[View in documentation](processing_csm.py_docs.md)

### `end_of_text`

Occurrences: 2

Context: ...t=["<|begin_of_text|>[0]What are you working on?<|end_of_text|><|AUDIO|><|audio_eos|><|begin_of_text|>[1]I'm fi...

[View in documentation](processing_csm.py_docs.md)

### `expanded_audio_token`

Occurrences: 2

Context: ...audio_tokens_list_copy.pop(0)                     expanded_audio_token = self.audio_token * num_audio_tokens            ...

[View in documentation](processing_csm.py_docs.md)

### `expanded_text`

Occurrences: 3

Context: ...or the corresponding number of frames             expanded_text = []             for sample in text:             ...

[View in documentation](processing_csm.py_docs.md)

### `extra_padding`

Occurrences: 3

Context: ... stride + kernel_size - padding_total             extra_padding = ideal_length - cur_length              if use_c...

[View in documentation](processing_csm.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ils import AudioInput, make_list_of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_csm.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...s a 24kHz audio :)         ```      Args:         feature_extractor ([`EncodecFeatureExtractor`]):             The fe...

[View in documentation](processing_csm.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_csm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...udio"]["array"]          processor = CsmProcessor.from_pretrained("sesame/csm-1b")          processor(             ...

[View in documentation](processing_csm.py_docs.md)

### `ideal_length`

Occurrences: 2

Context: ...   n_frames = math.ceil(n_frames) - 1             ideal_length = n_frames * stride + kernel_size - padding_total...

[View in documentation](processing_csm.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          text_kw...

[View in documentation](processing_csm.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_csm.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...turned when `text` is not `None`.             - **input_values** -- List of audio values to be fed to a model. R...

[View in documentation](processing_csm.py_docs.md)

### `input_values_cutoffs`

Occurrences: 9

Context: ...eature extractor              concatenated_audio, input_values_cutoffs = [], []             offset = 0             for n...

[View in documentation](processing_csm.py_docs.md)

### `is_soundfile_available`

Occurrences: 3

Context: ..., Union  import numpy as np  from ...utils import is_soundfile_available, is_torch_available   if is_torch_available():   ...

[View in documentation](processing_csm.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_csm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... np  from ...utils import is_soundfile_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](processing_csm.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ... None:             return cur_length          for kernel_size, stride, dilation in zip(kernel_sizes, strides, d...

[View in documentation](processing_csm.py_docs.md)

### `kernel_sizes`

Occurrences: 5

Context: ...      "encoded_length_kwargs": {                 "kernel_sizes": [7, 3, 1, 8, 3, 1, 10, 3, 1, 12, 3, 1, 16, 3, 4...

[View in documentation](processing_csm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ... import CsmProcessor         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/d...

[View in documentation](processing_csm.py_docs.md)

### `make_list_of_audio`

Occurrences: 3

Context: ...ile as sf  from ...audio_utils import AudioInput, make_list_of_audio from ...feature_extraction_utils import BatchFeat...

[View in documentation](processing_csm.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from pathlib import Path from typing import Any, ...

[View in documentation](processing_csm.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...   # pad and stack the audio cut idxs             max_len = max(cut_idxs.shape[-1] for cut_idxs in input_va...

[View in documentation](processing_csm.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_csm.py_docs.md)

### `n_audio`

Occurrences: 9

Context: ...t.count(self.audio_token) for t in text]          n_audio = 0         if audio is not None:             aud...

[View in documentation](processing_csm.py_docs.md)

### `n_audio_frames`

Occurrences: 3

Context: ...s"] == self.audio_token_id).nonzero()             n_audio_frames = audio_frame_idxs.shape[0]              if depth...

[View in documentation](processing_csm.py_docs.md)

### `n_audio_in_text`

Occurrences: 5

Context: ... provide a string, or a list of strings")         n_audio_in_text = [t.count(self.audio_token) for t in text]      ...

[View in documentation](processing_csm.py_docs.md)

### `n_frames`

Occurrences: 4

Context: ...left = padding_total - padding_right              n_frames = (cur_length - effective_kernel_size + padding_t...

[View in documentation](processing_csm.py_docs.md)

### `num_audio_tokens`

Occurrences: 2

Context: ...e self.audio_token in sample:                     num_audio_tokens = num_audio_tokens_list_copy.pop(0)              ...

[View in documentation](processing_csm.py_docs.md)

### `num_audio_tokens_list`

Occurrences: 2

Context: ...args.pop("encoded_length_kwargs", {})             num_audio_tokens_list = [                 self._get_encoded_length(audi...

[View in documentation](processing_csm.py_docs.md)

### `num_audio_tokens_list_copy`

Occurrences: 2

Context: ...or audio_array in audio             ]             num_audio_tokens_list_copy = num_audio_tokens_list.copy()              # exp...

[View in documentation](processing_csm.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...h from typing import Any, Optional, Union  import numpy as np  from ...utils import is_soundfile_availabl...

[View in documentation](processing_csm.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ...udio and saving paths must be the same")          output_kwargs = self._merge_kwargs(             CsmProcessorKwa...

[View in documentation](processing_csm.py_docs.md)

### `output_labels`

Occurrences: 4

Context: ...      audio: Optional[AudioInput] = None,         output_labels: Optional[bool] = False,         depth_decoder_la...

[View in documentation](processing_csm.py_docs.md)

### `padding_left`

Occurrences: 3

Context: ...   padding_right = padding_total // 2             padding_left = padding_total - padding_right              n_fr...

[View in documentation](processing_csm.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...io, **audio_kwargs)             audio_inputs.pop("padding_mask", None)  # not applicable here             data.u...

[View in documentation](processing_csm.py_docs.md)

### `padding_right`

Occurrences: 6

Context: ... padding_total = kernel_size - stride             padding_right = padding_total // 2             padding_left = p...

[View in documentation](processing_csm.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...rgs": {             "padding": True,             "padding_side": "left",             "add_special_tokens": False...

[View in documentation](processing_csm.py_docs.md)

### `padding_total`

Occurrences: 6

Context: ...ze = (kernel_size - 1) * dilation + 1             padding_total = kernel_size - stride             padding_right ...

[View in documentation](processing_csm.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... limitations under the License.  import math from pathlib import Path from typing import Any, Optional, Uni...

[View in documentation](processing_csm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import AudioKwargs, ProcessingKwargs, ProcessorMi...

[View in documentation](processing_csm.py_docs.md)

### `rand_idxs`

Occurrences: 2

Context: ...epth_decoder_labels_ratio <= 1.0:                 rand_idxs = torch.randperm(n_audio_frames)[: int(n_audio_fr...

[View in documentation](processing_csm.py_docs.md)

### `replace_str`

Occurrences: 3

Context: ...]             for sample in text:                 replace_str = []                 while self.audio_token in sa...

[View in documentation](processing_csm.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_csm.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...te": 24000,         },         "common_kwargs": {"return_tensors": "pt"},     }   class CsmProcessor(ProcessorMixi...

[View in documentation](processing_csm.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...e_causal_conv": True,             },             "sampling_rate": 24000,         },         "common_kwargs": {"re...

[View in documentation](processing_csm.py_docs.md)

### `save_audio`

Occurrences: 1

Context: ...// stride + 1          return cur_length      def save_audio(         self,         audio: AudioInput,        ...

[View in documentation](processing_csm.py_docs.md)

### `saving_path`

Occurrences: 8

Context: ...         self,         audio: AudioInput,         saving_path: Union[str, Path, list[Union[str, Path]]],       ...

[View in documentation](processing_csm.py_docs.md)

### `skip_frames_idxs`

Occurrences: 4

Context: ...1 - depth_decoder_labels_ratio))]                 skip_frames_idxs = audio_frame_idxs[rand_idxs]             else:  ...

[View in documentation](processing_csm.py_docs.md)

### `soundfile`

Occurrences: 2

Context: ...rt torch  if is_soundfile_available():     import soundfile as sf  from ...audio_utils import AudioInput, mak...

[View in documentation](processing_csm.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... = labels          return BatchFeature(data=data, tensor_type=return_tensors)      @property     def model_inpu...

[View in documentation](processing_csm.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...kwargs: CsmAudioKwargs     _defaults = {         "text_kwargs": {             "padding": True,             "pad...

[View in documentation](processing_csm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput   class CsmAu...

[View in documentation](processing_csm.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...args(             CsmProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_csm.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         featur...

[View in documentation](processing_csm.py_docs.md)

### `torch`

Occurrences: 12

Context: ...h_available   if is_torch_available():     import torch  if is_soundfile_available():     import soundfil...

[View in documentation](processing_csm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...age example below.         ```python         from transformers import CsmProcessor         from datasets import ...

[View in documentation](processing_csm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  import math from pathlib import Path from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](processing_csm.py_docs.md)

### `use_causal_conv`

Occurrences: 5

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],                 "use_causal_conv": True,             },             "sampling_rate...

[View in documentation](processing_csm.py_docs.md)

