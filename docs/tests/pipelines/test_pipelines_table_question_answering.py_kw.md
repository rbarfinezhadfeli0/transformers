# Keywords: test_pipelines_table_question_answering.py

**File**: `tests/pipelines/test_pipelines_table_question_answering.py`
**Keywords extracted**: 32

---

## Keyword Index

### `AutoModelForTableQuestionAnswering`

Occurrences: 3

Context: ...  MODEL_FOR_TABLE_QUESTION_ANSWERING_MAPPING,     AutoModelForTableQuestionAnswering,     AutoTokenizer,     TableQuestionAnsweringPip...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...PING,     AutoModelForTableQuestionAnswering,     AutoTokenizer,     TableQuestionAnsweringPipeline,     pipeline...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `TQAPipelineTests`

Occurrences: 1

Context: ...uire_torch,     slow, )   @is_pipeline_test class TQAPipelineTests(unittest.TestCase):     # Putting it there for co...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `TableQuestionAnsweringPipeline`

Occurrences: 4

Context: ...ForTableQuestionAnswering,     AutoTokenizer,     TableQuestionAnsweringPipeline,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...@is_pipeline_test class TQAPipelineTests(unittest.TestCase):     # Putting it there for consistency, but TQA...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...     ],         )          with self.assertRaises(ValueError):             table_querier(query="What does it d...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `aggregation_labels`

Occurrences: 1

Context: ...el_id)         self.assertIsInstance(model.config.aggregation_labels, dict)         self.assertIsInstance(model.config...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `batch_outputs`

Occurrences: 5

Context: ... table_querier(**inputs, sequential=True)         batch_outputs = table_querier(**inputs, sequential=False)      ...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `expected_results`

Occurrences: 6

Context: ...  results = table_querier(data, queries)          expected_results = [             {"answer": "Transformers", "coord...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...       model = AutoModelForTableQuestionAnswering.from_pretrained(model_id, dtype=dtype)         tokenizer = AutoTo...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,     slow, )   @is_pipeline_te...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...sweringPipeline(model=model, tokenizer=tokenizer, max_new_tokens=20)         outputs = table_querier(             ...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `model_id`

Occurrences: 8

Context: ...st_small_model_pt(self, dtype="float32"):         model_id = "lysandre/tiny-tapas-random-wtq"         model ...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ... which are needed to generate automatic tests     model_mapping = MODEL_FOR_TABLE_QUESTION_ANSWERING_MAPPING     ...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `no_aggregation_label_index`

Occurrences: 1

Context: ... dict)         self.assertIsInstance(model.config.no_aggregation_label_index, int)          table_querier = TableQuestionAnswe...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `require_torch`

Occurrences: 10

Context: ....testing_utils import (     is_pipeline_test,     require_torch,     slow, )   @is_pipeline_test class TQAPipelin...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `sequential_outputs`

Occurrences: 5

Context: ..., "what's his date of birth?"],         }         sequential_outputs = table_querier(**inputs, sequential=True)       ...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `table_querier`

Occurrences: 29

Context: ....config.no_aggregation_label_index, int)          table_querier = TableQuestionAnsweringPipeline(model=model, tok...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_integration_sqa_pt`

Occurrences: 2

Context: ...="float16")      @slow     @require_torch     def test_integration_sqa_pt(self, dtype="float32"):         table_querier = p...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_integration_sqa_pt_fp16`

Occurrences: 1

Context: ...ed_results)      @slow     @require_torch     def test_integration_sqa_pt_fp16(self):         self.test_integration_sqa_pt(dtype...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_integration_wtq_pt`

Occurrences: 2

Context: ...="float16")      @slow     @require_torch     def test_integration_wtq_pt(self, dtype="float32"):         table_querier = p...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_integration_wtq_pt_fp16`

Occurrences: 1

Context: ...ed_results)      @slow     @require_torch     def test_integration_wtq_pt_fp16(self):         self.test_integration_wtq_pt(dtype...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_large_model_pt_tapex`

Occurrences: 1

Context: ...="float16")      @slow     @require_torch     def test_large_model_pt_tapex(self, dtype="float32"):         model_id = "micro...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_slow_tokenizer_sqa_pt`

Occurrences: 2

Context: ...l_pt(dtype="float16")      @require_torch     def test_slow_tokenizer_sqa_pt(self, dtype="float32"):         model_id = "lysan...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_slow_tokenizer_sqa_pt_fp16`

Occurrences: 1

Context: ...     },             )      @require_torch     def test_slow_tokenizer_sqa_pt_fp16(self):         self.test_slow_tokenizer_sqa_pt(dt...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_small_model_pt`

Occurrences: 2

Context: ...ION_ANSWERING_MAPPING      @require_torch     def test_small_model_pt(self, dtype="float32"):         model_id = "lysan...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...     },             )      @require_torch     def test_small_model_pt_fp16(self):         self.test_small_model_pt(dtype="fl...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...weringPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_TABLE_QUESTION_ANSWERING_M...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...leQuestionAnsweringPipeline,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_TABLE_Q...

[View in documentation](test_pipelines_table_question_answering.py_docs.md)

