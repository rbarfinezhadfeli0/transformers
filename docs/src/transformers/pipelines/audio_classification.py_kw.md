# Keywords: audio_classification.py

**File**: `src/transformers/pipelines/audio_classification.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AudioClassificationPipeline`

Occurrences: 4

Context: ...line_init_args(has_feature_extractor=True)) class AudioClassificationPipeline(Pipeline):     """     Audio classification pipel...

[View in documentation](audio_classification.py_docs.md)

### `AudioDecoder`

Occurrences: 1

Context: ...        if isinstance(inputs, torchcodec.decoders.AudioDecoder):                 _audio_samples = inputs.get_all...

[View in documentation](audio_classification.py_docs.md)

### `AutoModelForAudioClassification`

Occurrences: 1

Context: ... """     Audio classification pipeline using any `AutoModelForAudioClassification`. This pipeline predicts the class of a     raw w...

[View in documentation](audio_classification.py_docs.md)

### `AutomaticSpeechRecognitionPipeline`

Occurrences: 1

Context: ...assify the sequence(s) given as inputs. See the [`AutomaticSpeechRecognitionPipeline`] documentation for more         information.    ...

[View in documentation](audio_classification.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...bprocess.PIPE, stdout=subprocess.PIPE)     except FileNotFoundError:         raise ValueError("ffmpeg was not found b...

[View in documentation](audio_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](audio_classification.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...F                 else:                     raise ImportError(                         "torchaudio is required ...

[View in documentation](audio_classification.py_docs.md)

### `MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   def ffmp...

[View in documentation](audio_classification.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...s_torchcodec_available, logging from .base import Pipeline, build_pipeline_init_args   if is_torch_available...

[View in documentation](audio_classification.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...isinstance(inputs, np.ndarray):             raise TypeError("We expect a numpy ndarray or torch tensor as inp...

[View in documentation](audio_classification.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...PIPE)     except FileNotFoundError:         raise ValueError("ffmpeg was not found but is required to load aud...

[View in documentation](audio_classification.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._FOR_AUDIO_CLASSIFICATION_MAPPING_NAMES)      def __call__(self, inputs: np.ndarray | bytes | str | dict, **...

[View in documentation](audio_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...actor = True     _load_tokenizer = False      def __init__(self, *args, **kwargs):         # Only set defaul...

[View in documentation](audio_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...ype=self.dtype)         return processed      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](audio_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def _sanitize_parameters(self, top_k=None, function_to_apply=None, **kwarg...

[View in documentation](audio_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...ort httpx import numpy as np  from ..utils import add_end_docstrings, is_torch_available, is_torchaudio_available, is_...

[View in documentation](audio_classification.py_docs.md)

### `asr_dummy`

Occurrences: 1

Context: ...lassifier("https://huggingface.co/datasets/Narsil/asr_dummy/resolve/main/1.flac")     [{'score': 0.997, 'labe...

[View in documentation](audio_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...ec_available, logging from .base import Pipeline, build_pipeline_init_args   if is_torch_available():     from ..models.auto...

[View in documentation](audio_classification.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...  super().__init__(*args, **kwargs)          self.check_model_type(MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING_NAMES)    ...

[View in documentation](audio_classification.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...s):             inputs = ffmpeg_read(inputs, self.feature_extractor.sampling_rate)          if is_torch_available(): ...

[View in documentation](audio_classification.py_docs.md)

### `ffmpeg_command`

Occurrences: 2

Context: ... ac = "1"     format_for_conversion = "f32le"     ffmpeg_command = [         "ffmpeg",         "-i",         "pipe...

[View in documentation](audio_classification.py_docs.md)

### `ffmpeg_process`

Occurrences: 2

Context: ...quiet",         "pipe:1",     ]      try:         ffmpeg_process = subprocess.Popen(ffmpeg_command, stdin=subproce...

[View in documentation](audio_classification.py_docs.md)

### `ffmpeg_read`

Occurrences: 2

Context: ...AMES  logger = logging.get_logger(__name__)   def ffmpeg_read(bpayload: bytes, sampling_rate: int) -> np.ndarra...

[View in documentation](audio_classification.py_docs.md)

### `filename`

Occurrences: 2

Context: ...ot found but is required to load audio files from filename")     output_stream = ffmpeg_process.communicate(...

[View in documentation](audio_classification.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...co.png                 inputs = httpx.get(inputs, follow_redirects=True).content             else:                 w...

[View in documentation](audio_classification.py_docs.md)

### `format_for_conversion`

Occurrences: 2

Context: ... """     ar = f"{sampling_rate}"     ac = "1"     format_for_conversion = "f32le"     ffmpeg_command = [         "ffmpeg"...

[View in documentation](audio_classification.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   inputs = F.resample(                     torch.from_numpy(inputs) if isinstance(inputs, np.ndarray) else in...

[View in documentation](audio_classification.py_docs.md)

### `function_to_apply`

Occurrences: 12

Context: ...the number of                 labels.             function_to_apply(`str`, *optional*, defaults to "softmax"):       ...

[View in documentation](audio_classification.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ble():                     from torchaudio import functional as F                 else:                     ra...

[View in documentation](audio_classification.py_docs.md)

### `get_all_samples`

Occurrences: 1

Context: ...Decoder):                 _audio_samples = inputs.get_all_samples()                 _array = _audio_samples.data   ...

[View in documentation](audio_classification.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...IO_CLASSIFICATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   def ffmpeg_read(bpayload: bytes, samp...

[View in documentation](audio_classification.py_docs.md)

### `has_feature_extractor`

Occurrences: 1

Context: ...io   @add_end_docstrings(build_pipeline_init_args(has_feature_extractor=True)) class AudioClassificationPipeline(Pipeline...

[View in documentation](audio_classification.py_docs.md)

### `hide_banner`

Occurrences: 1

Context: ...   "-f",         format_for_conversion,         "-hide_banner",         "-loglevel",         "quiet",         "...

[View in documentation](audio_classification.py_docs.md)

### `http_huggingface_co`

Occurrences: 1

Context: ...ssible to use a local file                 # like http_huggingface_co.png                 inputs = httpx.get(inputs, fo...

[View in documentation](audio_classification.py_docs.md)

### `httpx`

Occurrences: 2

Context: ... import subprocess from typing import Any  import httpx import numpy as np  from ..utils import add_end_d...

[View in documentation](audio_classification.py_docs.md)

### `in_sampling_rate`

Occurrences: 3

Context: ...  _inputs = inputs.pop("array", None)             in_sampling_rate = inputs.pop("sampling_rate")             inputs ...

[View in documentation](audio_classification.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...py as np  from ..utils import add_end_docstrings, is_torch_available, is_torchaudio_available, is_torchcodec_available...

[View in documentation](audio_classification.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...ls import add_end_docstrings, is_torch_available, is_torchaudio_available, is_torchcodec_available, logging from .base impo...

[View in documentation](audio_classification.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ...ngs, is_torch_available, is_torchaudio_available, is_torchcodec_available, logging from .base import Pipeline, build_pipeli...

[View in documentation](audio_classification.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...         return processed      def _forward(self, model_inputs):         model_outputs = self.model(**model_inpu...

[View in documentation](audio_classification.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...ed      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         return model...

[View in documentation](audio_classification.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING_NAM...

[View in documentation](audio_classification.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...  postprocess_params["top_k"] = self.model.config.num_labels         else:             if top_k > self.model.c...

[View in documentation](audio_classification.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ocess from typing import Any  import httpx import numpy as np  from ..utils import add_end_docstrings, is...

[View in documentation](audio_classification.py_docs.md)

### `out_bytes`

Occurrences: 2

Context: ...stream = ffmpeg_process.communicate(bpayload)     out_bytes = output_stream[0]      audio = np.frombuffer(out...

[View in documentation](audio_classification.py_docs.md)

### `output_stream`

Occurrences: 2

Context: ... required to load audio files from filename")     output_stream = ffmpeg_process.communicate(bpayload)     out_by...

[View in documentation](audio_classification.py_docs.md)

### `pipeline`

Occurrences: 12

Context: ...eline(Pipeline):     """     Audio classification pipeline using any `AutoModelForAudioClassification`. This...

[View in documentation](audio_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)       This pipeline can currently be loaded from...

[View in documentation](audio_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def postprocess(self, model_outputs, top_k=5, function_to_apply="...

[View in documentation](audio_classification.py_docs.md)

### `postprocess_params`

Occurrences: 6

Context: ...=None, function_to_apply=None, **kwargs):         postprocess_params = {}          # If top_k is None, use all labels ...

[View in documentation](audio_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...       return {}, {}, postprocess_params      def preprocess(self, inputs):         if isinstance(inputs, str)...

[View in documentation](audio_classification.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...mpling_rate=self.feature_extractor.sampling_rate, return_tensors="pt"         )         if self.dtype is not None:...

[View in documentation](audio_classification.py_docs.md)

### `sample_rate`

Occurrences: 1

Context: ...{"array": _array, "sampling_rate": _audio_samples.sample_rate}          if isinstance(inputs, dict):           ...

[View in documentation](audio_classification.py_docs.md)

### `sampling_rate`

Occurrences: 15

Context: ...gger(__name__)   def ffmpeg_read(bpayload: bytes, sampling_rate: int) -> np.ndarray:     """     Helper function ...

[View in documentation](audio_classification.py_docs.md)

### `subprocess`

Occurrences: 4

Context: ...sions and # limitations under the License. import subprocess from typing import Any  import httpx import numpy...

[View in documentation](audio_classification.py_docs.md)

### `top_k`

Occurrences: 17

Context: ...elf, *args, **kwargs):         # Only set default top_k if explicitly provided         if "top_k" in kwar...

[View in documentation](audio_classification.py_docs.md)

### `torch`

Occurrences: 7

Context: ...      if is_torch_available():             import torch              if isinstance(inputs, torch.Tensor):...

[View in documentation](audio_classification.py_docs.md)

### `torchaudio`

Occurrences: 4

Context: ..._torchaudio_available():                     from torchaudio import functional as F                 else:     ...

[View in documentation](audio_classification.py_docs.md)

### `torchcodec`

Occurrences: 2

Context: ...le():             import torch             import torchcodec              if isinstance(inputs, torchcodec.dec...

[View in documentation](audio_classification.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ormats.      Example:      ```python     >>> from transformers import pipeline      >>> classifier = pipeline(mo...

[View in documentation](audio_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tations under the License. import subprocess from typing import Any  import httpx import numpy as np  from...

[View in documentation](audio_classification.py_docs.md)

