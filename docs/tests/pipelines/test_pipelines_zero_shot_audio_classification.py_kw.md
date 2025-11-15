# Keywords: test_pipelines_zero_shot_audio_classification.py

**File**: `tests/pipelines/test_pipelines_zero_shot_audio_classification.py`
**Keywords extracted**: 20

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ZeroShotAudioClassificationPipelineTests(unittest.TestCase):     # Deactivating auto tests since we don't ha...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `ZeroShotAudioClassificationPipelineTests`

Occurrences: 1

Context: ...ch, slow   @is_pipeline_test @require_torch class ZeroShotAudioClassificationPipelineTests(unittest.TestCase):     # Deactivating auto tests...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `audio_classifier`

Occurrences: 6

Context: ...st_small_model_pt(self, dtype="float32"):         audio_classifier = pipeline(             task="zero-shot-audio-cla...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...ls=["Sound of a dog", "Sound of vaccum cleaner"], batch_size=5         )         self.assertEqual(            ...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `candidate_labels`

Occurrences: 4

Context: ..."array"]         output = audio_classifier(audio, candidate_labels=["Sound of a dog", "Sound of vaccum cleaner"])   ...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tations under the License.  import unittest  from datasets import load_dataset  from transformers.pipelines ...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...t pipeline from transformers.testing_utils import is_pipeline_test, nested_simplify, require_torch, slow   @is_pipel...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...e License.  import unittest  from datasets import load_dataset  from transformers.pipelines import pipeline from...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...    # and only CLAP would be there for now.     # model_mapping = {CLAPConfig: CLAPModel}      @require_torch    ...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `nested_simplify`

Occurrences: 5

Context: ...ansformers.testing_utils import is_pipeline_test, nested_simplify, require_torch, slow   @is_pipeline_test @require...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `pipeline`

Occurrences: 3

Context: ... load_dataset  from transformers.pipelines import pipeline from transformers.testing_utils import is_pipelin...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...g_utils import is_pipeline_test, nested_simplify, require_torch, slow   @is_pipeline_test @require_torch class Ze...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...="float16")      @slow     @require_torch     def test_large_model_pt(self):         audio_classifier = pipeline(      ...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 2

Context: ...LAPConfig: CLAPModel}      @require_torch     def test_small_model_pt(self, dtype="float32"):         audio_classifier ...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...cleaner"}],         )      @require_torch     def test_small_model_pt_fp16(self):         self.test_small_model_pt(dtype="fl...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers.pipelines import pipeline from transformers.testing_utils import is_pipeline_test, nested_simplify, require...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...unittest  from datasets import load_dataset  from transformers.pipelines import pipeline from transformers.testing_utils i...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers.pipelines import pipeline from transformers.testing_utils import is_pipeline_test, nested_simplify, require...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_pipelines_zero_shot_audio_classification.py_docs.md)

