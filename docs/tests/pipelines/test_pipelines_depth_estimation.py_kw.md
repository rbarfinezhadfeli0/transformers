# Keywords: test_pipelines_depth_estimation.py

**File**: `tests/pipelines/test_pipelines_depth_estimation.py`
**Keywords extracted**: 48

---

## Keyword Index

### `DepthAnythingForDepthEstimation`

Occurrences: 1

Context: ...           model="hf-internal-testing/tiny-random-DepthAnythingForDepthEstimation",             num_workers=2,         )         ou...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `DepthEstimationOutput`

Occurrences: 2

Context: ...test  import datasets from huggingface_hub import DepthEstimationOutput from huggingface_hub.utils import insecure_hashli...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `DepthEstimationPipeline`

Occurrences: 2

Context: ...sion_available from transformers.pipelines import DepthEstimationPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `DepthEstimationPipelineTests`

Occurrences: 1

Context: ...require_vision @require_timm @require_torch class DepthEstimationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `Image`

Occurrences: 20

Context: ...ch  if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `MODEL_FOR_DEPTH_ESTIMATION_MAPPING`

Occurrences: 2

Context: ...import insecure_hashlib  from transformers import MODEL_FOR_DEPTH_ESTIMATION_MAPPING, is_torch_available, is_vision_available from tra...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...torch class DepthEstimationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_DEPTH_ESTIMATION_...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...ING     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...tions under the License.  import unittest  import datasets from huggingface_hub import DepthEstimationOutput...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `depth_estimator`

Occurrences: 9

Context: ...sor=None,         dtype="float32",     ):         depth_estimator = DepthEstimationPipeline(             model=mode...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `fixtures_image_utils`

Occurrences: 2

Context: ...     # https://hf.co/datasets/hf-internal-testing/fixtures_image_utils/discussions/1             cls._dataset = datasets...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...est", revision="refs/pr/1"             )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `hashimage`

Occurrences: 2

Context: ...def open(*args, **kwargs):             pass   def hashimage(image: Image) -> str:     m = insecure_hashlib.md...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...e License.  import unittest  import datasets from huggingface_hub import DepthEstimationOutput from huggingface_hub...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...huggingface_hub import DepthEstimationOutput from huggingface_hub.utils import insecure_hashlib  from transformers import...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `insecure_hashlib`

Occurrences: 2

Context: ...stimationOutput from huggingface_hub.utils import insecure_hashlib  from transformers import MODEL_FOR_DEPTH_ESTIMAT...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_timm,     requi...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ormers import MODEL_FOR_DEPTH_ESTIMATION_MAPPING, is_torch_available, is_vision_available from transformers.pipelines ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...FOR_DEPTH_ESTIMATION_MAPPING, is_torch_available, is_vision_available from transformers.pipelines import DepthEstimatio...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...discussions/1             cls._dataset = datasets.load_dataset(                 "hf-internal-testing/fixtures_im...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `model_id`

Occurrences: 2

Context: ..._torch     def test_large_model_pt(self):         model_id = "Intel/dpt-large"         depth_estimator = pip...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...thEstimationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_DEPTH_ESTIMATION_MAPPING     _dataset...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `nested_simplify`

Occurrences: 3

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_timm,     require_torch,     require...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `num_workers`

Occurrences: 1

Context: ...dom-DepthAnythingForDepthEstimation",             num_workers=2,         )         outputs = depth_estimator(  ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `open`

Occurrences: 2

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   def hashimag...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `predicted_depth`

Occurrences: 10

Context: ...OCO/000000039769.png")         self.assertEqual({"predicted_depth": ANY(torch.Tensor), "depth": ANY(Image.Image)}, ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...c,     is_pipeline_test,     nested_simplify,     require_timm,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ..._test,     nested_simplify,     require_timm,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...implify,     require_timm,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...amples/COCO/000000039769.png",         ]      def run_pipeline_test(self, depth_estimator, examples):         self._l...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `single_output`

Occurrences: 2

Context: ...   ],             outputs,         )          for single_output in outputs:             compare_pipeline_output_t...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...tionOutput)      @slow     @require_torch     def test_large_model_pt(self):         model_id = "Intel/dpt-large"      ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `test_multiprocess`

Occurrences: 1

Context: ...either GLPN nor DPT")      @require_torch     def test_multiprocess(self):         depth_estimator = pipeline(       ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...min().item()), 2.662)      @require_torch     def test_small_model_pt(self):         # This is highly irregular to have...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...pthEstimationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `tests_samples`

Occurrences: 6

Context: ... depth_estimator, [             "./tests/fixtures/tests_samples/COCO/000000039769.png",             "./tests/fixt...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `torch`

Occurrences: 9

Context: ... import ANY   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ggingface_hub.utils import insecure_hashlib  from transformers import MODEL_FOR_DEPTH_ESTIMATION_MAPPING, is_tor...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...ING, is_torch_available, is_vision_available from transformers.pipelines import DepthEstimationPipeline, pipeline from tra...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nes import DepthEstimationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import datasets from huggingface_hub import Dept...

[View in documentation](test_pipelines_depth_estimation.py_docs.md)

