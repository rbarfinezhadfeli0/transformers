# Keywords: test_pipelines_object_detection.py

**File**: `tests/pipelines/test_pipelines_object_detection.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 3

Context: ...ort (     MODEL_FOR_OBJECT_DETECTION_MAPPING,     AutoImageProcessor,     AutoModelForObjectDetection,     ObjectDetec...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 3

Context: ...CT_DETECTION_MAPPING,     AutoImageProcessor,     AutoModelForObjectDetection,     ObjectDetectionPipeline,     is_vision_avail...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `Image`

Occurrences: 3

Context: ...Y   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `ObjectDetectionOutputElement`

Occurrences: 2

Context: ...test  import datasets from huggingface_hub import ObjectDetectionOutputElement  from transformers import (     MODEL_FOR_OBJECT_...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `ObjectDetectionPipeline`

Occurrences: 4

Context: ...geProcessor,     AutoModelForObjectDetection,     ObjectDetectionPipeline,     is_vision_available,     pipeline, ) from tr...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `ObjectDetectionPipelineTests`

Occurrences: 1

Context: ...require_vision @require_timm @require_torch class ObjectDetectionPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...torch class ObjectDetectionPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_OBJECT_DETECTION_...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...ING     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `batch_outputs`

Occurrences: 3

Context: ...     self._dataset[2]["image"],         ]         batch_outputs = object_detector(batch, threshold=0.0)          ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...tions under the License.  import unittest  import datasets from huggingface_hub import ObjectDetectionOutput...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `detected_object`

Occurrences: 5

Context: ...  self.assertGreater(len(outputs), 0)         for detected_object in outputs:             self.assertEqual(        ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `fixtures_image_utils`

Occurrences: 2

Context: ...     # https://hf.co/datasets/hf-internal-testing/fixtures_image_utils/discussions/1             cls._dataset = datasets...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...sv3"          model = AutoModelForObjectDetection.from_pretrained(model_id)         image_processor = AutoImageProc...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...est", revision="refs/pr/1"             )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...e License.  import unittest  import datasets from huggingface_hub import ObjectDetectionOutputElement  from transfo...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_pytesseract,   ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ObjectDetection,     ObjectDetectionPipeline,     is_vision_available,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...discussions/1             cls._dataset = datasets.load_dataset(                 "hf-internal-testing/fixtures_im...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `model_id`

Occurrences: 12

Context: ..._torch     def test_small_model_pt(self):         model_id = "hf-internal-testing/tiny-detr-mobilenetsv3"   ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ectDetectionPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_OBJECT_DETECTION_MAPPING     _dataset...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `nested_simplify`

Occurrences: 9

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_pytesseract,     require_timm,     r...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `object_detector`

Occurrences: 18

Context: ...sor=None,         dtype="float32",     ):         object_detector = ObjectDetectionPipeline(             model=mode...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `open`

Occurrences: 2

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `require_pytesseract`

Occurrences: 2

Context: ...c,     is_pipeline_test,     nested_simplify,     require_pytesseract,     require_timm,     require_torch,     require...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...    nested_simplify,     require_pytesseract,     require_timm,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ...y,     require_pytesseract,     require_timm,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...sseract,     require_timm,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...es/tests_samples/COCO/000000039769.png"]      def run_pipeline_test(self, object_detector, examples):         self._l...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `test_integration_torch_object_detection`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_integration_torch_object_detection(self):         model_id = "facebook/detr-resnet-5...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_large_model_pt(self):         model_id = "facebook/detr-resnet-5...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `test_layoutlm`

Occurrences: 1

Context: ..._torch     @require_pytesseract     @slow     def test_layoutlm(self):         model_id = "Narsil/layoutlmv3-fine...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...tectionOutputElement)      @require_torch     def test_small_model_pt(self):         model_id = "hf-internal-testing/ti...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `test_threshold`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_threshold(self):         threshold = 0.9985         model_i...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sion_available,     pipeline, ) from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `tests_samples`

Occurrences: 3

Context: ...       return object_detector, ["./tests/fixtures/tests_samples/COCO/000000039769.png"]      def run_pipeline_tes...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ace_hub import ObjectDetectionOutputElement  from transformers import (     MODEL_FOR_OBJECT_DETECTION_MAPPING, ...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ne,     is_vision_available,     pipeline, ) from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_object_detection.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import datasets from huggingface_hub import Obje...

[View in documentation](test_pipelines_object_detection.py_docs.md)

