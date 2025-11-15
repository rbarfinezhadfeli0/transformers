# Keywords: test_pipelines_question_answering.py

**File**: `tests/pipelines/test_pipelines_question_answering.py`
**Keywords extracted**: 68

---

## Keyword Index

### `August`

Occurrences: 4

Context: ...special court's"                     " order from August this year that had remanded him in police custody...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `HuggingFace`

Occurrences: 49

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `KeyError`

Occurrences: 3

Context: ...founded in Paris"          with self.assertRaises(KeyError):             qa({"context": C})         with sel...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `KoichiYasuoka`

Occurrences: 1

Context: ...         "question-answering",             model="KoichiYasuoka/deberta-base-japanese-aozora-ud-head",         ) ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `LxmertConfig`

Occurrences: 2

Context: ...t (     MODEL_FOR_QUESTION_ANSWERING_MAPPING,     LxmertConfig,     QuestionAnsweringPipeline, ) from transforme...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...es of code.   - Move a single model between TF2.0/PyTorch frameworks at will.   - Seamlessly pick the right...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `QAPipelineTests`

Occurrences: 1

Context: ...g", "LayoutLMv3Config"}   @is_pipeline_test class QAPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `QuestionAnsweringArgumentHandler`

Occurrences: 5

Context: ...t SquadExample from transformers.pipelines import QuestionAnsweringArgumentHandler, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `QuestionAnsweringArgumentHandlerTests`

Occurrences: 1

Context: ... "start": 1892},         )   @require_torch class QuestionAnsweringArgumentHandlerTests(unittest.TestCase):     def test_argument_handler...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `QuestionAnsweringOutputElement`

Occurrences: 2

Context: ...se.  import unittest  from huggingface_hub import QuestionAnsweringOutputElement  from transformers import (     MODEL_FOR_QUESTIO...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `QuestionAnsweringPipeline`

Occurrences: 2

Context: ...QUESTION_ANSWERING_MAPPING,     LxmertConfig,     QuestionAnsweringPipeline, ) from transformers.data.processors.squad import...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `SquadExample`

Occurrences: 12

Context: ... ) from transformers.data.processors.squad import SquadExample from transformers.pipelines import QuestionAnswer...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `TensorFlow`

Occurrences: 2

Context: ...opular deep learning libraries — Jax, PyTorch and TensorFlow — with a seamless integration between them. It's ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... @is_pipeline_test class QAPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_QUESTION_ANSWERIN...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `ValueError`

Occurrences: 26

Context: ...     ],         )          with self.assertRaises(ValueError):             question_answerer(question="", cont...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `align_to_words`

Occurrences: 1

Context: ...n="国語", context="全学年にわたって小学校の国語の教科書に挿し絵が用いられている", align_to_words=False)  # fmt: skip         self.assertEqual(    ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...context="HuggingFace was founded in Paris." * 20, batch_size=2         )         self.assertEqual(new_outputs,...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     is_torch_available,   ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `data`

Occurrences: 4

Context: ...   QuestionAnsweringPipeline, ) from transformers.data.processors.squad import SquadExample from transfo...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `ensure_large_logits_postprocess`

Occurrences: 2

Context: ...ter the softmax logits         # bug.         def ensure_large_logits_postprocess(             model_outputs,             top_k=1, ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...zer.pad_token_id = question_answerer.model.config.eos_token_id         new_outputs = question_answerer(         ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...ms() if config.__name__ not in _TO_SKIP}      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `handle_impossible_answer`

Occurrences: 5

Context: ...="HuggingFace was founded in Paris.",             handle_impossible_answer=True,         )         self.assertEqual(outputs,...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tations under the License.  import unittest  from huggingface_hub import QuestionAnsweringOutputElement  from trans...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `is_dummy`

Occurrences: 1

Context: ...ERING_MAPPING      if not hasattr(model_mapping, "is_dummy"):         model_mapping = {config: model for con...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     slow...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `long_context`

Occurrences: 2

Context: ...answerer = pipeline("question-answering")         long_context = """ 🤗 Transformers: State of the Art NLP  🤗 Tra...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `max_answer_len`

Occurrences: 3

Context: ...      handle_impossible_answer=False,             max_answer_len=15,         ):             for output in model_ou...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...       handle_impossible_answer=True,             max_seq_length=512,         )         outputs = question_answere...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `model_mapping`

Occurrences: 4

Context: ...est class QAPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_QUESTION_ANSWERING_MAPPING      if no...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `model_outputs`

Occurrences: 3

Context: ... def ensure_large_logits_postprocess(             model_outputs,             top_k=1,             handle_impossib...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `nested_simplify`

Occurrences: 14

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     slow, )   if is_torch_ava...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `new_outputs`

Occurrences: 3

Context: ...estion_answerer.model.config.eos_token_id         new_outputs = question_answerer(             question="Where ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...atch is OK         if question_answerer.tokenizer.pad_token_id is None:             question_answerer.tokenizer....

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `qa_pipeline`

Occurrences: 2

Context: ...rch     def test_large_model_issue(self):         qa_pipeline = pipeline(             "question-answering",    ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `question_answerer`

Occurrences: 38

Context: ...ose models.             return None, None         question_answerer = QuestionAnsweringPipeline(             model=mo...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `real_postprocess`

Occurrences: 2

Context: ...rt-base-cased-distilled-squad"         )          real_postprocess = question_answerer.postprocess          # Tweak ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `require_torch`

Occurrences: 13

Context: ...     is_torch_available,     nested_simplify,     require_torch,     slow, )   if is_torch_available():     impor...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...      return question_answerer, examples      def run_pipeline_test(self, question_answerer, _):         outputs = qu...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `single_output`

Occurrences: 2

Context: ...en(outputs))             ],         )         for single_output in outputs:             compare_pipeline_output_t...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_argument_handler`

Occurrences: 1

Context: ...gArgumentHandlerTests(unittest.TestCase):     def test_argument_handler(self):         qa = QuestionAnsweringArgumentHand...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_argument_handler_error_handling`

Occurrences: 1

Context: ...) for el in normalized}, {SquadExample})      def test_argument_handler_error_handling(self):         qa = QuestionAnsweringArgumentHand...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_argument_handler_error_handling_odd`

Occurrences: 1

Context: ...) for el in normalized}, {SquadExample})      def test_argument_handler_error_handling_odd(self):         qa = QuestionAnsweringArgumentHand...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_argument_handler_old_format`

Occurrences: 1

Context: ...  qa(question=[Q, Q, Q], context=[C, C])      def test_argument_handler_old_format(self):         qa = QuestionAnsweringArgumentHand...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_duplicate_handling`

Occurrences: 1

Context: ...d": 0, "answer": ""})      @require_torch     def test_duplicate_handling(self):         question_answerer = pipeline("ques...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_large_model_course`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_large_model_course(self):         question_answerer = pipeline("ques...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_large_model_issue`

Occurrences: 1

Context: ...: "Paris"})      @slow     @require_torch     def test_large_model_issue(self):         qa_pipeline = pipeline(           ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ... outputs.")      @slow     @require_torch     def test_large_model_pt(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ... if is_torch_available():     import torch  from .test_pipelines_common import ANY   # These 2 model types require differ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_japanese`

Occurrences: 1

Context: ...gingFace"})      @slow     @require_torch     def test_small_model_japanese(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_long_context_cls_slow`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_small_model_long_context_cls_slow(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...implify(new_outputs))      @require_torch     def test_small_model_pt(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_pt_bf16`

Occurrences: 1

Context: ...wer": "HuggingFace"})      @require_torch     def test_small_model_pt_bf16(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...wer": "HuggingFace"})      @require_torch     def test_small_model_pt_fp16(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_pt_iterator`

Occurrences: 1

Context: ...wer": "HuggingFace"})      @require_torch     def test_small_model_pt_iterator(self):         # https://github.com/huggingface/t...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `test_small_model_pt_softmax_trick`

Occurrences: 1

Context: ...gFace"}             )      @require_torch     def test_small_model_pt_softmax_trick(self):         question_answerer = pipeline(     ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...weringArgumentHandler, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `top_k`

Occurrences: 5

Context: ... ?", context="HuggingFace was founded in Paris.", top_k=20         )         self.assertEqual(           ...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `torch`

Occurrences: 3

Context: ...    slow, )   if is_torch_available():     import torch  from .test_pipelines_common import ANY   # These...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...e_hub import QuestionAnsweringOutputElement  from transformers import (     MODEL_FOR_QUESTION_ANSWERING_MAPPING...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `transformers.data.processors.squad`

Occurrences: 1

Context: ...mertConfig,     QuestionAnsweringPipeline, ) from transformers.data.processors.squad import SquadExample from transformers.pipelines i...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...rs.data.processors.squad import SquadExample from transformers.pipelines import QuestionAnsweringArgumentHandler, pipeline...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t QuestionAnsweringArgumentHandler, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_question_answering.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  from huggingface_hub import QuestionAnsweringOut...

[View in documentation](test_pipelines_question_answering.py_docs.md)

