# Keywords: test_pipelines_image_feature_extraction.py

**File**: `tests/pipelines/test_pipelines_image_feature_extraction.py`
**Keywords extracted**: 37

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image   # We will verify our results on an image of cut...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `ImageFeatureExtractionPipeline`

Occurrences: 2

Context: ...t (     MODEL_MAPPING,     TOKENIZER_MAPPING,     ImageFeatureExtractionPipeline,     is_torch_available,     is_vision_available,...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `ImageFeatureExtractionPipelineTests`

Occurrences: 1

Context: ....png")     return image   @is_pipeline_test class ImageFeatureExtractionPipelineTests(unittest.TestCase):     model_mapping = MODEL_MAP...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lass ImageFeatureExtractionPipelineTests(unittest.TestCase):     model_mapping = MODEL_MAPPING      @require...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   img = prepare_img()         with pytest.raises(ValueError):             # Image doesn't match model input s...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...er:             self.skipTest(                 """encoder_decoder models are trickier for this pipeline.           ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `feature_extractor`

Occurrences: 16

Context: ..._torch     def test_small_model_pt(self):         feature_extractor = pipeline(task="image-feature-extraction", model...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `feature_extractor_pipeline`

Occurrences: 2

Context: ...those.                 """             )          feature_extractor_pipeline = ImageFeatureExtractionPipeline(             mod...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...elf.assertTrue(torch.is_tensor(outputs))      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...essor_kwargs)          image_processor_kwargs = {"image_mean": [0, 0, 0], "image_std": [1, 1, 1]}         img ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `image_processor_kwargs`

Occurrences: 6

Context: ...   # test with image processor parameters         image_processor_kwargs = {"size": {"height": 300, "width": 300}}        ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...age_processor_kwargs = {"image_mean": [0, 0, 0], "image_std": [1, 1, 1]}         img = prepare_img()         ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...models."             )          elif model.config.is_encoder_decoder:             self.skipTest(                 """en...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ipeline, ) from transformers.testing_utils import is_pipeline_test, nested_simplify, require_torch   if is_torch_ava...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...eturn_tensors=True)         self.assertTrue(torch.is_tensor(outputs))      def get_test_pipeline(         sel...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._MAPPING,     ImageFeatureExtractionPipeline,     is_torch_available,     is_vision_available,     pipeline, ) from tr...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...reExtractionPipeline,     is_torch_available,     is_vision_available,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...reExtractionPipelineTests(unittest.TestCase):     model_mapping = MODEL_MAPPING      @require_torch     def test_...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `nested_simplify`

Occurrences: 3

Context: ...ansformers.testing_utils import is_pipeline_test, nested_simplify, require_torch   if is_torch_available():     imp...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np import pytest  from transformers import (  ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `prepare_img`

Occurrences: 7

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ense.  import unittest  import numpy as np import pytest  from transformers import (     MODEL_MAPPING,   ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...g_utils import is_pipeline_test, nested_simplify, require_torch   if is_torch_available():     import torch  if i...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...re_img()         outputs = feature_extractor(img, return_tensors=True)         self.assertTrue(torch.is_tensor(out...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...n feature_extractor_pipeline, [img, img]      def run_pipeline_test(self, feature_extractor, examples):         imgs ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `test_image_processing_small_model_pt`

Occurrences: 1

Context: ... 0.093])  # fmt: skip      @require_torch     def test_image_processing_small_model_pt(self):         feature_extractor = pipeline(task=...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `test_return_tensors_pt`

Occurrences: 1

Context: ...utputs).shape, (32,))      @require_torch     def test_return_tensors_pt(self):         feature_extractor = pipeline(task=...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...pping = MODEL_MAPPING      @require_torch     def test_small_model_pt(self):         feature_extractor = pipeline(task=...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `test_small_model_w_pooler_pt`

Occurrences: 1

Context: ...-0.981])  # fmt: skip      @require_torch     def test_small_model_w_pooler_pt(self):         feature_extractor = pipeline(     ...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sion_available,     pipeline, ) from transformers.testing_utils import is_pipeline_test, nested_simplify, require...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @is_pi...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `torch`

Occurrences: 2

Context: ...quire_torch   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... unittest  import numpy as np import pytest  from transformers import (     MODEL_MAPPING,     TOKENIZER_MAPPING...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...le,     is_vision_available,     pipeline, ) from transformers.testing_utils import is_pipeline_test, nested_simplify, require...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np import pytest  from transform...

[View in documentation](test_pipelines_image_feature_extraction.py_docs.md)

