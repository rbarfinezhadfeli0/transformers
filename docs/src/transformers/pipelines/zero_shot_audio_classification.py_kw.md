# Keywords: zero_shot_audio_classification.py

**File**: `src/transformers/pipelines/zero_shot_audio_classification.py`
**Keywords extracted**: 45

---

## Keyword Index

### `ClapModel`

Occurrences: 1

Context: ...   Zero shot audio classification pipeline using `ClapModel`. This pipeline predicts the class of an audio wh...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...assification import ffmpeg_read from .base import Pipeline, build_pipeline_init_args   logger = logging.get_...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... isinstance(audio, np.ndarray):             raise TypeError("We expect a numpy ndarray as input")         if ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `UserDict`

Occurrences: 2

Context: ...ations under the License. from collections import UserDict from typing import Any  import httpx import numpy...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      if len(audio.shape) != 1:             raise ValueError("We expect a single channel audio input for ZeroS...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `ZeroShotAudioClassificationPipeline`

Occurrences: 2

Context: ...eature_extractor=True, has_tokenizer=True)) class ZeroShotAudioClassificationPipeline(Pipeline):     """     Zero shot audio classifica...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...rgs):         super().__init__(**kwargs)      def __call__(self, audios: np.ndarray | bytes | str | dict, **...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ractor = True     _load_tokenizer = True      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ..."] = [text_inputs]         return inputs      def _forward(self, model_inputs):         candidate_labels = m...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...eturn super().__call__(audios, **kwargs)      def _sanitize_parameters(self, **kwargs):         preprocess_params = {}  ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...tpx import numpy as np  from ..utils import (     add_end_docstrings,     logging, ) from .audio_classification import...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `audio_classification`

Occurrences: 1

Context: ...rt (     add_end_docstrings,     logging, ) from .audio_classification import ffmpeg_read from .base import Pipeline, bu...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...on import ffmpeg_read from .base import Pipeline, build_pipeline_init_args   logger = logging.get_logger(__name__)   @add_en...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `candidate_label`

Occurrences: 2

Context: ... result = [             {"score": score, "label": candidate_label}             for score, candidate_label in sorted...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `candidate_labels`

Occurrences: 21

Context: ...audio when you     provide an audio and a set of `candidate_labels`.      <Tip warning={true}>      The default `hyp...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `collections`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections import UserDict from typing import Any  import ht...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...>> from transformers import pipeline     >>> from datasets import load_dataset      >>> dataset = load_datas...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...tes):             audio = ffmpeg_read(audio, self.feature_extractor.sampling_rate)          if not isinstance(audio, ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `ffmpeg_read`

Occurrences: 2

Context: ...     logging, ) from .audio_classification import ffmpeg_read from .base import Pipeline, build_pipeline_init_a...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...e_co.png                 audio = httpx.get(audio, follow_redirects=True).content             else:                 w...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...line, build_pipeline_init_args   logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `has_feature_extractor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_feature_extractor=True, has_tokenizer=True)) class ZeroShotAudioCla...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...ld_pipeline_init_args(has_feature_extractor=True, has_tokenizer=True)) class ZeroShotAudioClassificationPipeline(...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `http_huggingface_co`

Occurrences: 1

Context: ...ssible to use a local file                 # like http_huggingface_co.png                 audio = httpx.get(audio, foll...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...ns import UserDict from typing import Any  import httpx import numpy as np  from ..utils import (     add...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `hypothesis_template`

Occurrences: 8

Context: ...els`.      <Tip warning={true}>      The default `hypothesis_template` is : `"This is a sound of {}."`. Make sure you u...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...mers import pipeline     >>> from datasets import load_dataset      >>> dataset = load_dataset("ashraq/esc50")  ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `logits_per_audio`

Occurrences: 2

Context: ...           0 and 1, computed as the `softmax` of `logits_per_audio`.         """         return super().__call__(aud...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ts]         return inputs      def _forward(self, model_inputs):         candidate_labels = model_inputs.pop("ca...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ...elf.model(**text_inputs, **model_inputs)          model_outputs = {             "candidate_labels": candidate_lab...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...rDict from typing import Any  import httpx import numpy as np  from ..utils import (     add_end_docstrin...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `pipeline`

Occurrences: 9

Context: ...line):     """     Zero shot audio classification pipeline using `ClapModel`. This pipeline predicts the cla...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial) This audio     classification pipeline can curre...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...,         }         return model_outputs      def postprocess(self, model_outputs):         candidate_labels = ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...        return preprocess_params, {}, {}      def preprocess(self, audio, candidate_labels=None, hypothesis_te...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_params = {}         if "candidate_labels" in kwargs:    ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...mpling_rate=self.feature_extractor.sampling_rate, return_tensors="pt"         )         inputs = inputs.to(self.dt...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...audio = ffmpeg_read(audio, self.feature_extractor.sampling_rate)          if not isinstance(audio, np.ndarray):  ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `text_inputs`

Occurrences: 11

Context: ...late.format(x) for x in candidate_labels]         text_inputs = self.tokenizer(sequences, return_tensors="pt", ...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...  </Tip>      Example:     ```python     >>> from transformers import pipeline     >>> from datasets import load...

[View in documentation](zero_shot_audio_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License. from collections import UserDict from typing import Any  import httpx import numpy as np  from...

[View in documentation](zero_shot_audio_classification.py_docs.md)

