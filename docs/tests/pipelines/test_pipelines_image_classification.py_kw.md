# Keywords: test_pipelines_image_classification.py

**File**: `tests/pipelines/test_pipelines_image_classification.py`
**Keywords extracted**: 50

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `ImageClassificationOutputElement`

Occurrences: 2

Context: ...test  import datasets from huggingface_hub import ImageClassificationOutputElement  from transformers import (     MODEL_FOR_IMAGE_C...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `ImageClassificationPipeline`

Occurrences: 2

Context: ...n_available, ) from transformers.pipelines import ImageClassificationPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `ImageClassificationPipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_torch @require_vision class ImageClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...(     MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING,     PreTrainedTokenizerBase,     is_torch_available,     is_vision_available,...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...n class ImageClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_IMAGE_CLASSIFICAT...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...ING     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...tions under the License.  import unittest  import datasets from huggingface_hub import ImageClassificationOu...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `fixtures_image_utils`

Occurrences: 2

Context: ...     # https://hf.co/datasets/hf-internal-testing/fixtures_image_utils/discussions/1             cls._dataset = datasets...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `function_to_apply`

Occurrences: 1

Context: ...ataset.org/val2017/000000039769.jpg",             function_to_apply="sigmoid",         )         self.assertEqual(   ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...est", revision="refs/pr/1"             )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...e License.  import unittest  import datasets from huggingface_hub import ImageClassificationOutputElement  from tra...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `image_classifier`

Occurrences: 26

Context: ...sor=None,         dtype="float32",     ):         image_classifier = ImageClassificationPipeline(             model=...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ICATION_MAPPING,     PreTrainedTokenizerBase,     is_torch_available,     is_vision_available, ) from transformers.pip...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...TrainedTokenizerBase,     is_torch_available,     is_vision_available, ) from transformers.pipelines import ImageClassi...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...discussions/1             cls._dataset = datasets.load_dataset(                 "hf-internal-testing/fixtures_im...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...assificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING     _dat...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...    image_classifier.model.config.problem_type = "multi_label_classification"          outputs = image_classifier("http://imag...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `nested_simplify`

Occurrences: 11

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `open`

Occurrences: 3

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `output_element`

Occurrences: 2

Context: ...    for single_output in outputs:             for output_element in single_output:                 compare_pipelin...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `problem_type`

Occurrences: 1

Context: ...mall_model)         image_classifier.model.config.problem_type = "multi_label_classification"          outputs =...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...c,     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...test,     nested_simplify,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `run_pipeline_test`

Occurrences: 2

Context: ...       return image_classifier, examples      def run_pipeline_test(self, image_classifier, examples):         self._...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `single_output`

Occurrences: 2

Context: ...         ],             ],         )          for single_output in outputs:             for output_element in sin...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `small_model`

Occurrences: 6

Context: ..._torch     def test_small_model_pt(self):         small_model = "hf-internal-testing/tiny-random-vit"         i...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_custom_tokenizer`

Occurrences: 1

Context: ...core": 0.426}],             ],         )      def test_custom_tokenizer(self):         tokenizer = PreTrainedTokenizerBas...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_function_to_apply`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_function_to_apply(self):         small_model = "hf-internal-testing...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_multilabel_classification`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_multilabel_classification(self):         small_model = "hf-internal-testing...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_perceiver`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_perceiver(self):         # Perceiver is not tested by `run_...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...icationOutputElement)      @require_torch     def test_small_model_pt(self):         small_model = "hf-internal-testing...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_torch_bfloat16_pipeline`

Occurrences: 1

Context: ...": 0.426}],         )      @require_torch     def test_torch_bfloat16_pipeline(self):         image_classifier = pipeline(      ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `test_torch_float16_pipeline`

Occurrences: 1

Context: ...tokenizer, tokenizer)      @require_torch     def test_torch_float16_pipeline(self):         image_classifier = pipeline(      ...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lassificationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `tests_samples`

Occurrences: 3

Context: ...ples = [             Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),             "http://imag...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...r=processor,             dtype=dtype,             top_k=2,         )         examples = [             Ima...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import ANY   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...hub import ImageClassificationOutputElement  from transformers import (     MODEL_FOR_IMAGE_CLASSIFICATION_MAPPI...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.pipelines import ImageClassificationPipeline, pipeline from...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import ImageClassificationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_image_classification.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import datasets from huggingface_hub import Imag...

[View in documentation](test_pipelines_image_classification.py_docs.md)

