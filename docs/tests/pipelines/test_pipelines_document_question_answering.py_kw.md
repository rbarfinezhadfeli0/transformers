# Keywords: test_pipelines_document_question_answering.py

**File**: `tests/pipelines/test_pipelines_document_question_answering.py`
**Keywords extracted**: 50

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...ODEL_FOR_DOCUMENT_QUESTION_ANSWERING_MAPPING,     AutoTokenizer,     is_torch_available,     is_vision_available,...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `DocumentQuestionAnsweringPipeline`

Occurrences: 2

Context: ...n_available, ) from transformers.pipelines import DocumentQuestionAnsweringPipeline, pipeline from transformers.pipelines.document_qu...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `DocumentQuestionAnsweringPipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_torch @require_vision class DocumentQuestionAnsweringPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers.image_utils import load_im...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...s DocumentQuestionAnsweringPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_DOCUMENT_QUESTION...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...impira/layoutlm-document-qa", revision="3dc6de3", add_prefix_space=True         )         dqa_pipeline = pipeline(  ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `apply_tesseract`

Occurrences: 4

Context: ...mers.pipelines.document_question_answering import apply_tesseract from transformers.testing_utils import (     is_p...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `document_question_answering`

Occurrences: 1

Context: ...ingPipeline, pipeline from transformers.pipelines.document_question_answering import apply_tesseract from transformers.testing_...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `dqa_pipeline`

Occurrences: 36

Context: ...sor=None,         dtype="float32",     ):         dqa_pipeline = DocumentQuestionAnsweringPipeline(             ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `expected_output`

Occurrences: 6

Context: ...   question = "How many cats are there?"          expected_output = [             {"score": 0.0001, "answer": "oy 2...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...layoutlm(self):         tokenizer = AutoTokenizer.from_pretrained(             "impira/layoutlm-document-qa", revis...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ... @require_pytesseract     @require_vision     def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...     from PIL import Image      from transformers.image_utils import load_image else:      class Image:        ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ract from transformers.testing_utils import (     is_pipeline_test,     nested_simplify,     require_detectron2,    ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...UESTION_ANSWERING_MAPPING,     AutoTokenizer,     is_torch_available,     is_vision_available, ) from transformers.pip...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...G,     AutoTokenizer,     is_torch_available,     is_vision_available, ) from transformers.pipelines import DocumentQue...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `load_image`

Occurrences: 6

Context: ...t Image      from transformers.image_utils import load_image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...r=processor,             dtype=dtype,             max_new_tokens=20,         )          image = INVOICE_URL       ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `max_seq_len`

Occurrences: 2

Context: ...vqa",             revision="9977165",             max_seq_len=50,         )         image = INVOICE_URL        ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ionAnsweringPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_DOCUMENT_QUESTION_ANSWERING_MAPPING  ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `nested_simplify`

Occurrences: 20

Context: ....testing_utils import (     is_pipeline_test,     nested_simplify,     require_detectron2,     require_pytesseract,...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `open`

Occurrences: 1

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass      def load_...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `require_pytesseract`

Occurrences: 8

Context: ...     nested_simplify,     require_detectron2,     require_pytesseract,     require_torch,     require_torch_bf16,     r...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `require_torch`

Occurrences: 10

Context: ... require_detectron2,     require_pytesseract,     require_torch,     require_torch_bf16,     require_vision,     ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `require_vision`

Occurrences: 5

Context: ...t,     require_torch,     require_torch_bf16,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ... ]         return dqa_pipeline, examples      def run_pipeline_test(self, dqa_pipeline, examples):         outputs = ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...quire_detectron2     @require_pytesseract     def test_large_model_pt(self):         dqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_large_model_pt_chunk`

Occurrences: 1

Context: ...quire_detectron2     @require_pytesseract     def test_large_model_pt_chunk(self):         dqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_large_model_pt_donut`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_large_model_pt_donut(self):         dqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_large_model_pt_layoutlm`

Occurrences: 1

Context: ... @require_pytesseract     @require_vision     def test_large_model_pt_layoutlm(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_large_model_pt_layoutlm_chunk`

Occurrences: 1

Context: ... @require_pytesseract     @require_vision     def test_large_model_pt_layoutlm_chunk(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...orch_bf16,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...quire_detectron2     @require_pytesseract     def test_small_model_pt(self):         dqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_small_model_pt_bf16`

Occurrences: 1

Context: ...quire_detectron2     @require_pytesseract     def test_small_model_pt_bf16(self):         dqa_pipeline = pipeline(          ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `test_small_model_pt_donut`

Occurrences: 1

Context: ... implemented     #    @require_torch     #    def test_small_model_pt_donut(self):     #        dqa_pipeline = pipeline("docu...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nswering import apply_tesseract from transformers.testing_utils import (     is_pipeline_test,     nested_simplif...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `tests_samples`

Occurrences: 4

Context: ...answer probably         image = "./tests/fixtures/tests_samples/COCO/000000039769.png"         outputs = dqa_pipe...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `top_k`

Occurrences: 24

Context: ...amples):         outputs = dqa_pipeline(examples, top_k=2)         self.assertEqual(             outputs,...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `torch`

Occurrences: 2

Context: ... import ANY   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_DOCUMENT_QUESTION_ANSWERIN...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ..._available():     from PIL import Image      from transformers.image_utils import load_image else:      class Image:        ...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `transformers.pipelines`

Occurrences: 2

Context: ..._torch_available,     is_vision_available, ) from transformers.pipelines import DocumentQuestionAnsweringPipeline, pipelin...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `transformers.pipelines.document_question_answering`

Occurrences: 1

Context: ... DocumentQuestionAnsweringPipeline, pipeline from transformers.pipelines.document_question_answering import apply_tesseract from transformers.testing_...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nt_question_answering import apply_tesseract from transformers.testing_utils import (     is_pipeline_test,     nested_simplif...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_DOCUMEN...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

### `word_boxes`

Occurrences: 9

Context: ...0,         )          image = INVOICE_URL         word_boxes = list(zip(*apply_tesseract(load_image(image), No...

[View in documentation](test_pipelines_document_question_answering.py_docs.md)

