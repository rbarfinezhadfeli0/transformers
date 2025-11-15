# Keywords: test_pipelines_zero_shot_image_classification.py

**File**: `tests/pipelines/test_pipelines_zero_shot_image_classification.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `Image`

Occurrences: 9

Context: ...Y   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ZeroShotImageClassificationPipelineTests(unittest.TestCase):     # Deactivating auto tests since we don't ha...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `ZeroShotImageClassificationOutputElement`

Occurrences: 2

Context: ...se.  import unittest  from huggingface_hub import ZeroShotImageClassificationOutputElement  from transformers import is_vision_available fro...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `ZeroShotImageClassificationPipeline`

Occurrences: 1

Context: ...# return None, None      #     image_classifier = ZeroShotImageClassificationPipeline(     #         model=model, tokenizer=tokenizer, ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `ZeroShotImageClassificationPipelineTests`

Occurrences: 1

Context: ...   pass   @is_pipeline_test @require_vision class ZeroShotImageClassificationPipelineTests(unittest.TestCase):     # Deactivating auto tests...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ... # Batching     #     outputs = pipe([image] * 3, batch_size=2, candidate_labels=["A", "B"])      @require_tor...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `candidate_labels`

Occurrences: 10

Context: ...00000039769.png")     #     outputs = pipe(image, candidate_labels=["A", "B"])     #     self.assertEqual(outputs, {...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...(     #         model=model, tokenizer=tokenizer, feature_extractor=processor     #     )      #     # test with a ra...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...odel_mapping = {CLIPConfig: CLIPModel}      # def get_test_pipeline(self, model, tokenizer, processor):     #     if ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tations under the License.  import unittest  from huggingface_hub import ZeroShotImageClassificationOutputElement  ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `image_classifier`

Occurrences: 14

Context: ...turn     #         # return None, None      #     image_classifier = ZeroShotImageClassificationPipeline(     #     ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...sificationOutputElement  from transformers import is_vision_available from transformers.pipelines import pipeline from ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...    # and only CLIP would be there for now.     # model_mapping = {CLIPConfig: CLIPModel}      # def get_test_pip...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `nested_simplify`

Occurrences: 9

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `open`

Occurrences: 8

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `pipeline`

Occurrences: 5

Context: ...sion_available from transformers.pipelines import pipeline from transformers.testing_utils import (     comp...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...c,     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...test,     nested_simplify,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...ane", "a remote"],             tokenizer_kwargs={"return_token_type_ids": False},         )          self.assertEqual(   ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...turn image_classifier, [image, image2]      # def run_pipeline_test(self, pipe, examples):     #     image = Image.op...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `single_output`

Occurrences: 2

Context: ...         ],             ],         )          for single_output in output:             compare_pipeline_output_to...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `test_blip2_model_pt`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_blip2_model_pt(self):         image_classifier = pipeline(      ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...="float16")      @slow     @require_torch     def test_large_model_pt(self):         image_classifier = pipeline(      ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `test_siglip_model_pt`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_siglip_model_pt(self):         image_classifier = pipeline(      ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 2

Context: ...te_labels=["A", "B"])      @require_torch     def test_small_model_pt(self, dtype="float32"):         image_classifier ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...icationOutputElement)      @require_torch     def test_small_model_pt_fp16(self):         self.test_small_model_pt(dtype="fl...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers.pipelines import pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `tests_samples`

Occurrences: 7

Context: ...rm     #     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     #     image2 = Image....

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 2

Context: ...ls=["2 cats", "a plane", "a remote"],             tokenizer_kwargs={"return_token_type_ids": False},         )      ...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt ZeroShotImageClassificationOutputElement  from transformers import is_vision_available from transformers.pipe...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...from transformers import is_vision_available from transformers.pipelines import pipeline from transformers.testing_utils i...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers.pipelines import pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from huggingface_hub import ZeroShotImageClassif...

[View in documentation](test_pipelines_zero_shot_image_classification.py_docs.md)

