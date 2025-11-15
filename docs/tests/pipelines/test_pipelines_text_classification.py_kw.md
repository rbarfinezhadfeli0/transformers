# Keywords: test_pipelines_text_classification.py

**File**: `tests/pipelines/test_pipelines_text_classification.py`
**Keywords extracted**: 36

---

## Keyword Index

### `BartTokenizer`

Occurrences: 1

Context: ...t_classifier.model         # Small inputs because BartTokenizer tiny has maximum position embeddings = 22        ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `HuggingFace`

Occurrences: 7

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...st class TextClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQUENCE_CLASSIFI...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `TextClassificationPipeline`

Occurrences: 2

Context: ...   MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING,     TextClassificationPipeline,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `TextClassificationPipelineTests`

Occurrences: 1

Context: ...g", "LayoutLMv3Config"}   @is_pipeline_test class TextClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...is is in France"]]         with self.assertRaises(ValueError):             text_classifier(invalid_input)     ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...[{"label": "POSITIVE", "score": 0.988}])      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `invalid_input`

Occurrences: 2

Context: ...stead as it was outputting wrong outputs.         invalid_input = [["HuggingFace is in ", "Paris is in France"]] ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `is_dummy`

Occurrences: 1

Context: ...ATION_MAPPING      if not hasattr(model_mapping, "is_dummy"):         model_mapping = {config: model for con...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ....testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `model_mapping`

Occurrences: 4

Context: ...assificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING      ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `nested_simplify`

Occurrences: 21

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     require_torch_bf16,     r...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...put for regression tasks         # hack: changing problem_type artificially (so keep this test at last)         ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...     is_torch_available,     nested_simplify,     require_torch,     require_torch_bf16,     require_torch_fp16, ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `return_all_scores`

Occurrences: 4

Context: ...     outputs = text_classifier("This is great !", return_all_scores=False)         self.assertEqual(nested_simplify(o...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...gingFace is in", "This is another test"]      def run_pipeline_test(self, text_classifier, _):         model = text_c...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `test_accepts_torch_bf16`

Occurrences: 1

Context: ...score": 0.504}])      @require_torch_bf16     def test_accepts_torch_bf16(self):         text_classifier = pipeline(       ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `test_accepts_torch_device`

Occurrences: 1

Context: ..._0", "score": 0.01}])      @require_torch     def test_accepts_torch_device(self):         text_classifier = pipeline(       ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `test_accepts_torch_fp16`

Occurrences: 1

Context: ...score": 0.504}])      @require_torch_fp16     def test_accepts_torch_fp16(self):         text_classifier = pipeline(       ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ..._torch_fp16,     slow,     torch_device, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `test_pt_bert`

Occurrences: 1

Context: ...": 0.504}])      @slow     @require_torch     def test_pt_bert(self):         text_classifier = pipeline("text-c...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...me__ not in _TO_SKIP}      @require_torch     def test_small_model_pt(self):         text_classifier = pipeline(task="t...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cationPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `text_classifier`

Occurrences: 31

Context: ..._torch     def test_small_model_pt(self):         text_classifier = pipeline(task="text-classification", model="hf-...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ...   valid_inputs = {"text": "HuggingFace is in ", "text_pair": "Paris is in France"}         outputs = text_cl...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `top_k`

Occurrences: 5

Context: ...     outputs = text_classifier("This is great !", top_k=2)         self.assertEqual(             nested_s...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import ANY   if is_torch_available():     import torch   # These 2 model types require different inputs ...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...torch_bf16,     require_torch_fp16,     slow,     torch_device, )  from .test_pipelines_common import ANY   if i...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQUENCE_CLASSIFICATION_MA...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... TextClassificationPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQUENC...

[View in documentation](test_pipelines_text_classification.py_docs.md)

### `valid_inputs`

Occurrences: 7

Context: ...tiny has maximum position embeddings = 22         valid_inputs = "HuggingFace is in"         outputs = text_clas...

[View in documentation](test_pipelines_text_classification.py_docs.md)

