# Keywords: test_pipelines_zero_shot_object_detection.py

**File**: `tests/pipelines/test_pipelines_zero_shot_object_detection.py`
**Keywords extracted**: 30

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `Image`

Occurrences: 2

Context: ...Y   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ass ZeroShotObjectDetectionPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_ZERO_SHOT_OBJECT_...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `ZeroShotObjectDetectionPipeline`

Occurrences: 2

Context: ...MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPING,     ZeroShotObjectDetectionPipeline,     is_vision_available,     pipeline, ) from tr...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `ZeroShotObjectDetectionPipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_vision @require_torch class ZeroShotObjectDetectionPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `candidate_labels`

Occurrences: 9

Context: ..._samples/COCO/000000039769.png",                 "candidate_labels": ["cat", "remote", "couch"],             }      ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...L_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPING      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...MAPPING,     ZeroShotObjectDetectionPipeline,     is_vision_available,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ectDetectionPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPING   ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `nested_simplify`

Occurrences: 7

Context: ....testing_utils import (     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `object_detector`

Occurrences: 14

Context: ...sor=None,         dtype="float32",     ):         object_detector = ZeroShotObjectDetectionPipeline(             mo...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `open`

Occurrences: 1

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ... (     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...test,     nested_simplify,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...        return object_detector, examples      def run_pipeline_test(self, object_detector, examples):         outputs...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_large_model_pt(self):         object_detector = pipeline("zero-s...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt(self):         object_detector = pipeline(       ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `test_threshold`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_threshold(self):         threshold = 0.2         object_det...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `test_top_k`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_top_k(self):         top_k = 2         object_detector ...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sion_available,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     nested_simplif...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `tests_samples`

Occurrences: 3

Context: ...     {                 "image": "./tests/fixtures/tests_samples/COCO/000000039769.png",                 "candidat...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...torch     @slow     def test_top_k(self):         top_k = 2         object_detector = pipeline("zero-shot...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ne,     is_vision_available,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     nested_simplif...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_ZERO_SH...

[View in documentation](test_pipelines_zero_shot_object_detection.py_docs.md)

