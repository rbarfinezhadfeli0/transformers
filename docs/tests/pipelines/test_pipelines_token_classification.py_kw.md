# Keywords: test_pipelines_token_classification.py

**File**: `tests/pipelines/test_pipelines_token_classification.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AggregationStrategy`

Occurrences: 24

Context: ...   pipeline, ) from transformers.pipelines import AggregationStrategy, TokenClassificationArgumentHandler from transfor...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 4

Context: ...(     MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING,     AutoModelForTokenClassification,     AutoTokenizer,     TokenClassificationPipeli...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `AutoTokenizer`

Occurrences: 11

Context: ...MAPPING,     AutoModelForTokenClassification,     AutoTokenizer,     TokenClassificationPipeline,     pipeline, )...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t class TokenClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_TOKEN_CLASSIFICAT...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `TokenClassificationArgumentHandler`

Occurrences: 2

Context: ...ransformers.pipelines import AggregationStrategy, TokenClassificationArgumentHandler from transformers.testing_utils import (     is_p...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `TokenClassificationArgumentHandlerTestCase`

Occurrences: 1

Context: ...             [],             ],         )   class TokenClassificationArgumentHandlerTestCase(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `TokenClassificationPipeline`

Occurrences: 10

Context: ...delForTokenClassification,     AutoTokenizer,     TokenClassificationPipeline,     pipeline, ) from transformers.pipelines impo...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `TokenClassificationPipelineTests`

Occurrences: 1

Context: ...g", "LayoutLMv3Config"}   @is_pipeline_test class TokenClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ...fset_mapping, args         with self.assertRaises(TypeError):             self.args_parser(string, string, of...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `UserWarning`

Occurrences: 2

Context: ...      ],         )          with self.assertWarns(UserWarning):             token_classifier = pipeline(task="n...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ..., use_fast=False)          with self.assertRaises(ValueError):             pipeline(task="ner", model=model_na...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `aggregation_strategy`

Occurrences: 33

Context: ...icationPipeline(model=model, tokenizer=tokenizer, aggregation_strategy="simple")         self.assertEqual(token_classifi...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `args_parser`

Occurrences: 11

Context: ...test.TestCase):     def setUp(self):         self.args_parser = TokenClassificationArgumentHandler()      def t...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... )          # Batch size does not affect outputs (attention_mask are required)         sentences = ["This is a tes...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `batch_output`

Occurrences: 2

Context: ...ang", "and", "I", "live", "in", "Berlin"]         batch_output = token_classifier([words, words2], is_split_into...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...    outputs_batched = token_classifier(sentences, batch_size=2)         # Batching does not make a difference ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `entity_group`

Occurrences: 86

Context: ...         [                 {                     "entity_group": ANY(str),                     "score": ANY(floa...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ..."         model = AutoModelForTokenClassification.from_pretrained(NER_MODEL)         tokenizer = AutoTokenizer.from...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `gather_pre_entities`

Occurrences: 2

Context: ..., 0.1]])          pre_entities = token_classifier.gather_pre_entities(             sentence,             input_ids,    ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...ms() if config.__name__ not in _TO_SKIP}      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `grouped_entities`

Occurrences: 3

Context: ...ine(task="ner", model=model, tokenizer=tokenizer, grouped_entities=True)         self.assertEqual(token_classifier._...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `ignore_labels`

Occurrences: 2

Context: ..."         ner = pipeline("ner", model=model_name, ignore_labels=[], aggregation_strategy="max")         self.asse...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `ignore_subwords`

Occurrences: 1

Context: ...odel, tokenizer=tokenizer, grouped_entities=True, ignore_subwords=True             )         self.assertEqual(token...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...p("special_tokens_mask").cpu().numpy()[0]         input_ids = tokens["input_ids"].numpy()[0]         # First ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `input_list`

Occurrences: 2

Context: ...1, 2)])          # 2 sentences, 1 offset_mapping, input_list         with self.assertRaises(ValueError):      ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `is_dummy`

Occurrences: 1

Context: ...ATION_MAPPING      if not hasattr(model_mapping, "is_dummy"):         model_mapping = {config: model for con...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...ken_classifier.tokenizer         if not tokenizer.is_fast:             return  # Slow tokenizers do not ret...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...dler from transformers.testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `is_split_into_words`

Occurrences: 10

Context: ...    Tests the pipeline with pre-tokenized inputs (is_split_into_words=True)         and validates that the character of...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `is_subword`

Occurrences: 13

Context: ...skip                 "index": 1,                 "is_subword": False,                 "word": "En",           ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ....testing_utils import (     is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `model_mapping`

Occurrences: 4

Context: ...assificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING      if ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...ained(NER_MODEL, use_fast=True)         tokenizer.model_max_length = 10         stride = 5         sentence = (     ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `model_name`

Occurrences: 33

Context: ...aggregation_strategy_no_b_i_prefix(self):         model_name = "sshleifer/tiny-dbmdz-bert-large-cased-finetune...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `nested_simplify`

Occurrences: 48

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...tions under the License.  import unittest  import numpy as np  from transformers import (     MODEL_FOR_T...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `offset_mapping`

Occurrences: 30

Context: ...   return_offsets_mapping=True,         )         offset_mapping = tokens.pop("offset_mapping").cpu().numpy()[0]  ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `outputs_batched`

Occurrences: 3

Context: ...    outputs = token_classifier(sentences)         outputs_batched = token_classifier(sentences, batch_size=2)      ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `pre_entities`

Occurrences: 4

Context: ..., 0], [0.1, 0.3, 0.6], [0.8, 0.1, 0.1]])          pre_entities = token_classifier.gather_pre_entities(          ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `require_torch`

Occurrences: 19

Context: ...     is_torch_available,     nested_simplify,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...able,     nested_simplify,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from .test_pipeli...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...ns = tokenizer(             sentence,             return_attention_mask=False,             return_tensors="pt",          ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...     return_special_tokens_mask=True,             return_offsets_mapping=True,         )         offset_mapping = tokens.p...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 2

Context: ...rs="pt",             truncation=True,             return_special_tokens_mask=True,             return_offsets_mapping=True,   ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...         return_attention_mask=False,             return_tensors="pt",             truncation=True,             re...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `run_aggregation_strategy`

Occurrences: 2

Context: ...        ],             ],         )          self.run_aggregation_strategy(model, tokenizer)      def run_aggregation_strate...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...mple string that is quite a bit longer"]      def run_pipeline_test(self, token_classifier, _):         model = token...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...gumentHandlerTestCase(unittest.TestCase):     def setUp(self):         self.args_parser = TokenClassifica...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `special_tokens_mask`

Occurrences: 6

Context: ...ns.pop("offset_mapping").cpu().numpy()[0]         special_tokens_mask = tokens.pop("special_tokens_mask").cpu().numpy()...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_accelerator`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_accelerator(self):         sentence = "This is dummy sentence...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_aggregation_strategy`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_aggregation_strategy(self):         model_name = "sshleifer/tiny-dbmdz...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_aggregation_strategy_byte_level_tokenizer`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_aggregation_strategy_byte_level_tokenizer(self):         sentence = "Groenlinks praat over ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_aggregation_strategy_example2`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_aggregation_strategy_example2(self):         model_name = "sshleifer/tiny-dbmdz...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_aggregation_strategy_no_b_i_prefix`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_aggregation_strategy_no_b_i_prefix(self):         model_name = "sshleifer/tiny-dbmdz...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_aggregation_strategy_offsets_with_leading_space`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_aggregation_strategy_offsets_with_leading_space(self):         sentence = "We're from New York"  ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_chunking`

Occurrences: 1

Context: ...tegy.FIRST)      @slow     @require_torch     def test_chunking(self):         NER_MODEL = "elastic/distilbert-ba...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_chunking_fast`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_chunking_fast(self):         # Note: We cannot run the test on ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_dbmdz_english`

Occurrences: 1

Context: ...utput), [])      @require_torch     @slow     def test_dbmdz_english(self):         # Other sentence         NER_MODEL...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_errors`

Occurrences: 1

Context: ...g, [[(0, 1), (1, 2)], [(0, 2), (2, 3)]])      def test_errors(self):         string = "This is a simple input" ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_gather_pre_entities`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_gather_pre_entities(self):         model_name = "sshleifer/tiny-dbmdz...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_is_split_into_words`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_is_split_into_words(self):         """         Tests the pipeline wit...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_no_offset_tokenizer`

Occurrences: 1

Context: ...n", True)],         )      @require_torch     def test_no_offset_tokenizer(self):         model_name = "hf-internal-testing/...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...accelerator,     slow,     torch_device, )  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_pt_ignore_subwords_slow_tokenizer_raises`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_pt_ignore_subwords_slow_tokenizer_raises(self):         model_name = "sshleifer/tiny-dbmdz...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_simple`

Occurrences: 2

Context: ...rategy.MAX)      @slow     @require_torch     def test_simple(self):         token_classifier = pipeline(task="...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt(self):         model_name = "hf-internal-testing/...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_small_model_pt_bf16`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_bf16(self):         model_name = "hf-internal-testing/...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_small_model_pt_fp16`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_fp16(self):         model_name = "hf-internal-testing/...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_spanish_bert`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_spanish_bert(self):         # https://github.com/huggingface/t...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `test_word_heuristic_leading_space`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_word_heuristic_leading_space(self):         model_name = "hf-internal-testing/...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enClassificationArgumentHandler from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `token_classifier`

Occurrences: 92

Context: ...sor=None,         dtype="float32",     ):         token_classifier = TokenClassificationPipeline(             model=...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import ANY   if is_torch_available():     import torch   VALID_INPUTS = ["A simple string", ["list of st...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from .test_pipelines_common import ANY   if i...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...cense.  import unittest  import numpy as np  from transformers import (     MODEL_FOR_TOKEN_CLASSIFICATION_MAPPI...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...TokenClassificationPipeline,     pipeline, ) from transformers.pipelines import AggregationStrategy, TokenClassificationAr...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Strategy, TokenClassificationArgumentHandler from transformers.testing_utils import (     is_pipeline_test,     is_torch_avail...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

### `use_fast`

Occurrences: 10

Context: ...enizer = AutoTokenizer.from_pretrained(NER_MODEL, use_fast=True)         tokenizer.model_max_length = 10    ...

[View in documentation](test_pipelines_token_classification.py_docs.md)

