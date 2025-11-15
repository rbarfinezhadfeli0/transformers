# Keywords: test_pipelines_keypoint_matching.py

**File**: `tests/pipelines/test_pipelines_keypoint_matching.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `Image`

Occurrences: 15

Context: ...Y   if is_vision_available():     from PIL import Image   @is_pipeline_test @require_torch @require_visio...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `KeypointMatchingPipeline`

Occurrences: 2

Context: ...TCHING_MAPPING from transformers.pipelines import KeypointMatchingPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `KeypointMatchingPipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_torch @require_vision class KeypointMatchingPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `MODEL_FOR_KEYPOINT_MATCHING_MAPPING`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_FOR_KEYPOINT_MATCHING_MAPPING from transformers.pipelines import KeypointMatchi...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...sion class KeypointMatchingPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_KEYPOINT_MATCHING...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...odel=small_model)          with self.assertRaises(ValueError):             image_matcher(                 self...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `_load_dataset`

Occurrences: 5

Context: ...ING     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...ations under the License. import unittest  import datasets  from transformers.models.auto.modeling_auto impo...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         torch_dtype...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `first`

Occurrences: 3

Context: ...), threshold=0.0)          output = outputs[0]  # first match from image pair         self.assertAlmostEq...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: .../image-matching-dataset", split="train")      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `image`

Occurrences: 18

Context: ...aset = datasets.load_dataset("hf-internal-testing/image-matching-dataset", split="train")      def get_te...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `image_matcher`

Occurrences: 12

Context: ...ne,         torch_dtype="float32",     ):         image_matcher = KeypointMatchingPipeline(             model=mod...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     is_pipeline_test,     is_vision_available,     require_torch,     ...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ....testing_utils import (     is_pipeline_test,     is_vision_available,     require_torch,     require_vision, )  from ....

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...aset is None:             cls._dataset = datasets.load_dataset("hf-internal-testing/image-matching-dataset", spl...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ointMatchingPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_KEYPOINT_MATCHING_MAPPING     _datase...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...t  import datasets  from transformers.models.auto.modeling_auto import MODEL_FOR_KEYPOINT_MATCHING_MAPPING from t...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...   is_pipeline_test,     is_vision_available,     require_torch,     require_vision, )  from .test_pipelines_comm...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...,     is_vision_available,     require_torch,     require_vision, )  from .test_pipelines_common import ANY   if i...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...]         return image_matcher, examples      def run_pipeline_test(self, image_matcher, examples):         self._loa...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `second`

Occurrences: 2

Context: ...put_0["score"], 0.9905, places=3)          # Test second pair (image_1, image_2)         output_1 = output...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `small_model`

Occurrences: 6

Context: ...image(self):         self._load_dataset()         small_model = "magic-leap-community/superglue_outdoor"       ...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `superglue_outdoor`

Occurrences: 3

Context: ...set()         small_model = "magic-leap-community/superglue_outdoor"         image_matcher = pipeline("keypoint-match...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `test_multiple_pairs`

Occurrences: 1

Context: ..."], 0.9905, places=3)      @require_torch     def test_multiple_pairs(self):         self._load_dataset()         small...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...,     require_torch,     require_vision, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `test_single_image`

Occurrences: 1

Context: ...image pairs         )      @require_torch     def test_single_image(self):         self._load_dataset()         small...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `test_single_pair`

Occurrences: 1

Context: ...ld=0.0,             )      @require_torch     def test_single_pair(self):         self._load_dataset()         small...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...pointMatchingPipeline, pipeline from transformers.testing_utils import (     is_pipeline_test,     is_vision_avai...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `tests_samples`

Occurrences: 3

Context: ...ples = [             Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),             "http://imag...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `third`

Occurrences: 2

Context: ...put_1["score"], 0.9890, places=3)          # Test third pair (image_2, image_0)         output_2 = output...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ...e_extractor=None,         processor=None,         torch_dtype="float32",     ):         image_matcher = Keypoin...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...e License. import unittest  import datasets  from transformers.models.auto.modeling_auto import MODEL_FOR_KEYPOINT_MATCHING_MAPPING from t...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...o import MODEL_FOR_KEYPOINT_MATCHING_MAPPING from transformers.pipelines import KeypointMatchingPipeline, pipeline from tr...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...es import KeypointMatchingPipeline, pipeline from transformers.testing_utils import (     is_pipeline_test,     is_vision_avai...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...sions and # limitations under the License. import unittest  import datasets  from transformers.models.auto.m...

[View in documentation](test_pipelines_keypoint_matching.py_docs.md)

