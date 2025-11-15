# Keywords: test_pipelines_visual_question_answering.py

**File**: `tests/pipelines/test_pipelines_visual_question_answering.py`
**Keywords extracted**: 48

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `Image`

Occurrences: 3

Context: ...t   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `KeyDataset`

Occurrences: 2

Context: ...      from transformers.pipelines.pt_utils import KeyDataset   if is_vision_available():     from PIL import I...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING`

Occurrences: 2

Context: ...ets import load_dataset  from transformers import MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING, is_vision_available from transformers.pipelines ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ass VisualQuestionAnsweringPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_VISUAL_QUESTION_A...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `VisualQuestionAnsweringPipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_torch @require_vision class VisualQuestionAnsweringPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tations under the License.  import unittest  from datasets import load_dataset  from transformers import MOD...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `dummy_image_text_data`

Occurrences: 1

Context: ...      dataset = load_dataset("hf-internal-testing/dummy_image_text_data", split="train[:2]")         question = "What's i...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...EL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ....testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING, is_vision_available from transformers.pipelines import pipeline from ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...:0"))         self.assertEqual(vqa_pipeline.model.language_model.dtype, torch.float16)         self.assertEqual(vq...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...e License.  import unittest  from datasets import load_dataset  from transformers import MODEL_FOR_VISUAL_QUESTI...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...andom-Blip2ForConditionalGeneration",             model_kwargs={"dtype": torch.float16},             device=torc...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ionAnsweringPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPING    ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `nested_simplify`

Occurrences: 4

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `open`

Occurrences: 2

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `pipeline`

Occurrences: 11

Context: ...sion_available from transformers.pipelines import pipeline from transformers.testing_utils import (     is_p...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `pt_utils`

Occurrences: 1

Context: ...    import torch      from transformers.pipelines.pt_utils import KeyDataset   if is_vision_available():    ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `require_torch`

Occurrences: 10

Context: ...     is_torch_available,     nested_simplify,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...able,     nested_simplify,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, )  from .test_pipeli...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ... ]         return vqa_pipeline, examples      def run_pipeline_test(self, vqa_pipeline, examples):         outputs = ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...ANY(str)}])      @slow     @require_torch     def test_large_model_pt(self):         vqa_pipeline = pipeline("visual-qu...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_large_model_pt_blip2`

Occurrences: 1

Context: ...uire_torch     @require_torch_accelerator     def test_large_model_pt_blip2(self):         vqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...uire_vision,     slow,     torch_device, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt(self):         vqa_pipeline = pipeline("visual-qu...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_small_model_pt_blip2`

Occurrences: 1

Context: ...uire_torch     @require_torch_accelerator     def test_small_model_pt_blip2(self):         vqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_small_model_pt_both_list`

Occurrences: 1

Context: ...ANY(str)}]]         )      @require_torch     def test_small_model_pt_both_list(self):         vqa_pipeline = pipeline("visual-qu...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_small_model_pt_dataset`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_dataset(self):         vqa_pipeline = pipeline("visual-qu...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_small_model_pt_image_list`

Occurrences: 1

Context: ...nswer": "two"}]] * 2)      @require_torch     def test_small_model_pt_image_list(self):         vqa_pipeline = pipeline("visual-qu...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `test_small_model_pt_question_list`

Occurrences: 1

Context: ...ANY(str)}]]         )      @require_torch     def test_small_model_pt_question_list(self):         vqa_pipeline = pipeline("visual-qu...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers.pipelines import pipeline from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `tests_samples`

Occurrences: 11

Context: ...            "image": Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),                 "questio...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `top_k`

Occurrences: 10

Context: ...amples):         outputs = vqa_pipeline(examples, top_k=1)         self.assertEqual(             outputs,...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `torch`

Occurrences: 8

Context: ... import ANY   if is_torch_available():     import torch      from transformers.pipelines.pt_utils import ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, )  from .test_pipelines_common import ANY   if i...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...unittest  from datasets import load_dataset  from transformers import MODEL_FOR_VISUAL_QUESTION_ANSWERING_MAPPIN...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `transformers.pipelines`

Occurrences: 2

Context: ...STION_ANSWERING_MAPPING, is_vision_available from transformers.pipelines import pipeline from transformers.testing_utils i...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `transformers.pipelines.pt_utils`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.pipelines.pt_utils import KeyDataset   if is_vision_available():    ...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers.pipelines import pipeline from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...at16)         self.assertEqual(vqa_pipeline.model.vision_model.dtype, torch.float16)          outputs = vqa_pipe...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

### `vqa_pipeline`

Occurrences: 34

Context: ...sor=None,         dtype="float32",     ):         vqa_pipeline = pipeline(             "visual-question-answerin...

[View in documentation](test_pipelines_visual_question_answering.py_docs.md)

