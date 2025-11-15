# Keywords: test_pipelines_zero_shot.py

**File**: `tests/pipelines/test_pipelines_zero_shot.py`
**Keywords extracted**: 36

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...e",             )          with self.assertRaises(AttributeError):             classifier(                 "Who ar...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lass ZeroShotClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQUENCE_CLASSIFI...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...abels="politics")          with self.assertRaises(TypeError):             classifier(None, candidate_labels="...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...     ],         )          with self.assertRaises(ValueError):             classifier("", candidate_labels="po...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `ZeroShotClassificationPipeline`

Occurrences: 2

Context: ...EQUENCE_CLASSIFICATION_MAPPING,     Pipeline,     ZeroShotClassificationPipeline,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `ZeroShotClassificationPipelineTests`

Occurrences: 1

Context: ...g", "LayoutLMv3Config"}   @is_pipeline_test class ZeroShotClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `candidate_labels`

Occurrences: 18

Context: ...r=processor,             dtype=dtype,             candidate_labels=["polics", "health"],         )         return cl...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `entailment_id`

Occurrences: 6

Context: ...       original_entailment = zero_shot_classifier.entailment_id          config.label2id = {"LABEL_0": 0, "LABEL_...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...ms() if config.__name__ not in _TO_SKIP}      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `hypothesis_template`

Occurrences: 3

Context: ...oting for in 2020?", candidate_labels="politics", hypothesis_template="This text is about {}"         )         self.as...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `is_dummy`

Occurrences: 1

Context: ...ATION_MAPPING      if not hasattr(model_mapping, "is_dummy"):         model_mapping = {config: model for con...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ....testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     slow...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `model_mapping`

Occurrences: 4

Context: ...assificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQUENCE_CLASSIFICATION_MAPPING      ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `multi_label`

Occurrences: 1

Context: ...tatistics", "translation", "vision"],             multi_label=True,         )         self.assertEqual(        ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `nested_simplify`

Occurrences: 8

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     slow, )  from .test_pipel...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `original_entailment`

Occurrences: 2

Context: ...      original_label2id = config.label2id         original_entailment = zero_shot_classifier.entailment_id          con...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...     is_torch_available,     nested_simplify,     require_torch,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `run_entailment_id`

Occurrences: 2

Context: ...thesis_template=None,             )          self.run_entailment_id(classifier)      def run_entailment_id(self, zero...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...ting for in 2020?", "My stomach hurts."]      def run_pipeline_test(self, classifier, _):         outputs = classifie...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_large_model_pt(self):         zero_shot_classifier = pipeline("z...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...d_simplify,     require_torch,     slow, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ... "science"]         )      @require_torch     def test_small_model_pt(self):         zero_shot_classifier = pipeline(  ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `test_small_model_pt_bf16`

Occurrences: 1

Context: ...         },         )      @require_torch     def test_small_model_pt_bf16(self):         zero_shot_classifier = pipeline(  ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...         },         )      @require_torch     def test_small_model_pt_fp16(self):         zero_shot_classifier = pipeline(  ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `test_truncation`

Occurrences: 1

Context: ...sifier.entailment_id)      @require_torch     def test_truncation(self):         zero_shot_classifier = pipeline(  ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cationPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import ANY   if is_torch_available():     import torch   # These 2 model types require different inputs ...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQUENCE_CLASSIFICATION_MA...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oShotClassificationPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQUENC...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

### `zero_shot_classifier`

Occurrences: 20

Context: ...t_id(classifier)      def run_entailment_id(self, zero_shot_classifier: Pipeline):         config = zero_shot_classifier...

[View in documentation](test_pipelines_zero_shot.py_docs.md)

