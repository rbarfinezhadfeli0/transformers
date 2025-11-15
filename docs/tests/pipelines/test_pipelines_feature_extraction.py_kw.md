# Keywords: test_pipelines_feature_extraction.py

**File**: `tests/pipelines/test_pipelines_feature_extraction.py`
**Keywords extracted**: 34

---

## Keyword Index

### `FeatureExtractionPipeline`

Occurrences: 2

Context: ...  IMAGE_PROCESSOR_MAPPING,     MODEL_MAPPING,     FeatureExtractionPipeline,     LxmertConfig,     is_torch_available,     pi...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `FeatureExtractionPipelineTests`

Occurrences: 1

Context: ...ble():     import torch   @is_pipeline_test class FeatureExtractionPipelineTests(unittest.TestCase):     model_mapping = MODEL_MAP...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `FunnelModel`

Occurrences: 1

Context: ...nd too small input         # there's a bug within FunnelModel (output with shape [1, 4, 2, 1] doesn't match the...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `LxmertConfig`

Occurrences: 2

Context: ...MODEL_MAPPING,     FeatureExtractionPipeline,     LxmertConfig,     is_torch_available,     pipeline, ) from tra...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...est class FeatureExtractionPipelineTests(unittest.TestCase):     model_mapping = MODEL_MAPPING      @require...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...         return 0         else:             raise TypeError("We expect lists of floats, nothing else")       ...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...truncation": True}         with self.assertRaises(ValueError):             _ = feature_extractor(             ...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...er:             self.skipTest(                 """encoder_decoder models are trickier for this pipeline.           ...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `feature_extractor`

Occurrences: 17

Context: ..._torch     def test_small_model_pt(self):         feature_extractor = pipeline(task="feature-extraction", model="hf-i...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `feature_extractor_pipeline`

Occurrences: 2

Context: ... those.                 """             )         feature_extractor_pipeline = FeatureExtractionPipeline(             model=mo...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `get_shape`

Occurrences: 5

Context: ...elf.assertTrue(torch.is_tensor(outputs))      def get_shape(self, input_, shape=None):         if shape is No...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...ats, nothing else")         return shape      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... models."             )         elif model.config.is_encoder_decoder:             self.skipTest(                 """en...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ipeline, ) from transformers.testing_utils import is_pipeline_test, nested_simplify, require_torch   if is_torch_ava...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...eturn_tensors=True)         self.assertTrue(torch.is_tensor(outputs))      def get_shape(self, input_, shape=...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... FeatureExtractionPipeline,     LxmertConfig,     is_torch_available,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `max_length`

Occurrences: 3

Context: ... tokenizer parameters         tokenize_kwargs = {"max_length": 3}         outputs = feature_extractor("This is...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...reExtractionPipelineTests(unittest.TestCase):     model_mapping = MODEL_MAPPING      @require_torch     def test_...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `nested_simplify`

Occurrences: 3

Context: ...ansformers.testing_utils import is_pipeline_test, nested_simplify, require_torch   if is_torch_available():     imp...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np  from transformers import (     FEATURE_EXT...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...g_utils import is_pipeline_test, nested_simplify, require_torch   if is_torch_available():     import torch   @is...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    outputs = feature_extractor("This is a test", return_tensors=True)         self.assertTrue(torch.is_tensor(out...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...This is a test", "This is another test"]      def run_pipeline_test(self, feature_extractor, examples):         outpu...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `test_return_tensors_pt`

Occurrences: 1

Context: ...kwargs,             )      @require_torch     def test_return_tensors_pt(self):         feature_extractor = pipeline(task=...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...pping = MODEL_MAPPING      @require_torch     def test_small_model_pt(self):         feature_extractor = pipeline(task=...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `test_tokenization_small_model_pt`

Occurrences: 1

Context: ....704]]])  # fmt: skip      @require_torch     def test_tokenization_small_model_pt(self):         feature_extractor = pipeline(task=...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...orch_available,     pipeline, ) from transformers.testing_utils import is_pipeline_test, nested_simplify, require...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `tokenize_kwargs`

Occurrences: 12

Context: ... # test with various tokenizer parameters         tokenize_kwargs = {"max_length": 3}         outputs = feature_ext...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `torch`

Occurrences: 2

Context: ...quire_torch   if is_torch_available():     import torch   @is_pipeline_test class FeatureExtractionPipeli...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...cense.  import unittest  import numpy as np  from transformers import (     FEATURE_EXTRACTOR_MAPPING,     IMAGE...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig,     is_torch_available,     pipeline, ) from transformers.testing_utils import is_pipeline_test, nested_simplify, require...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_pipelines_feature_extraction.py_docs.md)

