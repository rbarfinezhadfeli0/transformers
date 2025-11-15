# Keywords: test_pipelines_audio_classification.py

**File**: `tests/pipelines/test_pipelines_audio_classification.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AudioClassificationOutputElement`

Occurrences: 2

Context: ...ts import numpy as np from huggingface_hub import AudioClassificationOutputElement  from transformers import (     MODEL_FOR_AUDIO_C...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `AudioClassificationPipeline`

Occurrences: 2

Context: ...h_available, ) from transformers.pipelines import AudioClassificationPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `AudioClassificationPipelineTests`

Occurrences: 1

Context: ...ble():     import torch   @is_pipeline_test class AudioClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...t class AudioClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_AUDIO_CLASSIFICAT...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...ING     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `audio_classifier`

Occurrences: 18

Context: ...sor=None,         dtype="float32",     ):         audio_classifier = AudioClassificationPipeline(             model=...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `audio_dict`

Occurrences: 4

Context: ...[EXPECTED_OUTPUT, EXPECTED_OUTPUT_PT_2])          audio_dict = {"array": np.ones((8000,)), "sampling_rate": au...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `classification_pipeline`

Occurrences: 9

Context: ...perb-ks"  # model with more than 5 labels         classification_pipeline = pipeline(             "audio-classification",  ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...tions under the License.  import unittest  import datasets import numpy as np from huggingface_hub import Au...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...clean", split="validation"             )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...unittest  import datasets import numpy as np from huggingface_hub import AudioClassificationOutputElement  from tra...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...(     MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING,     is_torch_available, ) from transformers.pipelines import AudioClassi...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...oad_dataset(                 "hf-internal-testing/librispeech_asr_dummy", "clean", split="validation"             )      ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...aset is None:             cls._dataset = datasets.load_dataset(                 "hf-internal-testing/librispeech...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...assificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_AUDIO_CLASSIFICATION_MAPPING     _dat...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...test_top_k_none_returns_all_labels(self):         model_name = "superb/wav2vec2-base-superb-ks"  # model with ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `nested_simplify`

Occurrences: 6

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_torch,     require_torchaudio,     s...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...         # by default a model is initialized with num_labels=2         self.assertEqual(             output,  ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...License.  import unittest  import datasets import numpy as np from huggingface_hub import AudioClassifica...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ...c,     is_pipeline_test,     nested_simplify,     require_torch,     require_torchaudio,     slow, )  from .test_...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...test,     nested_simplify,     require_torch,     require_torchaudio,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...return audio_classifier, [audio2, audio]      def run_pipeline_test(self, audio_classifier, examples):         audio2...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `run_torchaudio`

Occurrences: 2

Context: ...ANY(str)},             ],         )          self.run_torchaudio(audio_classifier)          for single_output in o...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `sampling_rate`

Occurrences: 10

Context: ...        audio_dict = {"array": np.ones((8000,)), "sampling_rate": audio_classifier.feature_extractor.sampling_rat...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `single_output`

Occurrences: 2

Context: ...elf.run_torchaudio(audio_classifier)          for single_output in output:             compare_pipeline_output_to...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ...         dataset = datasets.load_dataset("anton-l/superb_dummy", "ks", split="test")          audio = np.array(d...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...TPUT_PT_2])      @require_torch     @slow     def test_large_model_pt(self):         model = "superb/wav2vec2-base-supe...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...torch,     require_torchaudio,     slow, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt(self):         model = "anton-l/wav2vec2-random-t...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...XPECTED_OUTPUT_PT_2])      @require_torch     def test_small_model_pt_fp16(self):         model = "anton-l/wav2vec2-random-t...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_top_k_greater_than_labels`

Occurrences: 1

Context: ...correctly")      @require_torch     @slow     def test_top_k_greater_than_labels(self):         model_name = "superb/hubert-base-s...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_top_k_none_returns_all_labels`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_top_k_none_returns_all_labels(self):         model_name = "superb/wav2vec2-base...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `test_top_k_none_with_few_labels`

Occurrences: 1

Context: ...k is None")      @require_torch     @slow     def test_top_k_none_with_few_labels(self):         model_name = "superb/hubert-base-s...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lassificationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `top_k`

Occurrences: 11

Context: ...       )         output = audio_classifier(audio, top_k=1)         self.assertEqual(             output, ...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `torch`

Occurrences: 4

Context: ... import ANY   if is_torch_available():     import torch   @is_pipeline_test class AudioClassificationPipe...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...hub import AudioClassificationOutputElement  from transformers import (     MODEL_FOR_AUDIO_CLASSIFICATION_MAPPI...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...IFICATION_MAPPING,     is_torch_available, ) from transformers.pipelines import AudioClassificationPipeline, pipeline from...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import AudioClassificationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import datasets import numpy as np from huggingf...

[View in documentation](test_pipelines_audio_classification.py_docs.md)

