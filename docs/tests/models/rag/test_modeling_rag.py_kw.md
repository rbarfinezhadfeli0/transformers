# Keywords: test_modeling_rag.py

**File**: `tests/models/rag/test_modeling_rag.py`
**Keywords extracted**: 216

---

## Keyword Index

### `AssertionError`

Occurrences: 2

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def require_retrieval(test_case):     """ ...

[View in documentation](test_modeling_rag.py_docs.md)

### `AutoConfig`

Occurrences: 5

Context: ...d_dataset      from transformers import (         AutoConfig,         AutoModel,         AutoModelForSeq2SeqLM...

[View in documentation](test_modeling_rag.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...transformers import (         AutoConfig,         AutoModel,         AutoModelForSeq2SeqLM,         DPRContex...

[View in documentation](test_modeling_rag.py_docs.md)

### `BartModelTester`

Occurrences: 2

Context: ..._available  from ..bart.test_modeling_bart import BartModelTester from ..dpr.test_modeling_dpr import DPRModelTeste...

[View in documentation](test_modeling_rag.py_docs.md)

### `BartTokenizer`

Occurrences: 10

Context: ...y as np import requests  from transformers import BartTokenizer, T5Tokenizer from transformers.models.bert.tokeni...

[View in documentation](test_modeling_rag.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...  )     from transformers.modeling_outputs import BaseModelOutput   def _assert_tensors_equal(a, b, atol=1e-12, pre...

[View in documentation](test_modeling_rag.py_docs.md)

### `DPRContextEncoderTokenizer`

Occurrences: 3

Context: ...m transformers.models.dpr.tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEncoderTokenizer from transformers.mo...

[View in documentation](test_modeling_rag.py_docs.md)

### `DPRModelTester`

Occurrences: 3

Context: ...rtModelTester from ..dpr.test_modeling_dpr import DPRModelTester from ..t5.test_modeling_t5 import T5ModelTester  ...

[View in documentation](test_modeling_rag.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...t faiss     import torch     from datasets import Dataset, load_dataset      from transformers import (    ...

[View in documentation](test_modeling_rag.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020, The RAG Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_rag.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...  test_case = unittest.skip(reason="test requires PyTorch, datasets and faiss")(test_case)     return test_...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagConfig`

Occurrences: 5

Context: ...lForSeq2SeqLM,         DPRContextEncoder,         RagConfig,         RagModel,         RagRetriever,         ...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagDPRBartTest`

Occurrences: 1

Context: ...s_dict)   @require_torch @require_retrieval class RagDPRBartTest(RagTestMixin, unittest.TestCase):     @cached_pro...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagDPRT5Test`

Occurrences: 1

Context: ...      }   @require_torch @require_retrieval class RagDPRT5Test(RagTestMixin, unittest.TestCase):     @cached_pro...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagModel`

Occurrences: 2

Context: ...    DPRContextEncoder,         RagConfig,         RagModel,         RagRetriever,         RagSequenceForGene...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagModelIntegrationTests`

Occurrences: 1

Context: ...nizers @require_torch_non_multi_accelerator class RagModelIntegrationTests(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagModelSaveLoadTests`

Occurrences: 1

Context: ...UTPUTS)   @require_torch @require_retrieval class RagModelSaveLoadTests(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagRetriever`

Occurrences: 12

Context: ...der,         RagConfig,         RagModel,         RagRetriever,         RagSequenceForGeneration,         RagTok...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagSequenceForGeneration`

Occurrences: 8

Context: ...,         RagModel,         RagRetriever,         RagSequenceForGeneration,         RagTokenForGeneration,         RagTokeni...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagTestMixin`

Occurrences: 3

Context: ...h @require_retrieval @require_sentencepiece class RagTestMixin:     all_model_classes = (         (RagModel, Rag...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagTokenForGeneration`

Occurrences: 7

Context: ...riever,         RagSequenceForGeneration,         RagTokenForGeneration,         RagTokenizer,     )     from transformer...

[View in documentation](test_modeling_rag.py_docs.md)

### `RagTokenizer`

Occurrences: 4

Context: ...eneration,         RagTokenForGeneration,         RagTokenizer,     )     from transformers.modeling_outputs imp...

[View in documentation](test_modeling_rag.py_docs.md)

### `T5ModelTester`

Occurrences: 2

Context: ... DPRModelTester from ..t5.test_modeling_t5 import T5ModelTester   TOLERANCE = 1e-3  T5_SAMPLE_VOCAB = get_tests_d...

[View in documentation](test_modeling_rag.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ... setUpClass(cls):         cls.temp_dir = tempfile.TemporaryDirectory()         cls.dataset_path = cls.temp_dir.name   ...

[View in documentation](test_modeling_rag.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...ieval class RagDPRBartTest(RagTestMixin, unittest.TestCase):     @cached_property     def config_and_inputs(...

[View in documentation](test_modeling_rag.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES from transformers.models...

[View in documentation](test_modeling_rag.py_docs.md)

### `_assert_tensors_equal`

Occurrences: 5

Context: ...ers.modeling_outputs import BaseModelOutput   def _assert_tensors_equal(a, b, atol=1e-12, prefix=""):     """If tensors n...

[View in documentation](test_modeling_rag.py_docs.md)

### `add_faiss_index`

Occurrences: 1

Context: ...       ],             }         )         dataset.add_faiss_index("embeddings", string_factory="Flat", metric_type=...

[View in documentation](test_modeling_rag.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...al @require_sentencepiece class RagTestMixin:     all_model_classes = (         (RagModel, RagTokenForGeneration, Rag...

[View in documentation](test_modeling_rag.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ..._with_retriever(         self, config, input_ids, attention_mask, decoder_input_ids, decoder_attention_mask, **kwa...

[View in documentation](test_modeling_rag.py_docs.md)

### `bart_config_and_inputs`

Occurrences: 2

Context: ... generator_tester = BartModelTester(self)         bart_config_and_inputs = generator_tester.prepare_config_and_inputs_for_...

[View in documentation](test_modeling_rag.py_docs.md)

### `bart_inputs_dict`

Occurrences: 3

Context: ... dpr_config_and_inputs         (generator_config, bart_inputs_dict) = bart_config_and_inputs         decoder_input_i...

[View in documentation](test_modeling_rag.py_docs.md)

### `bart_tokenizer`

Occurrences: 4

Context: ...t_tokenizer_path = os.path.join(self.tmpdirname, "bart_tokenizer")         os.makedirs(bart_tokenizer_path, exist_...

[View in documentation](test_modeling_rag.py_docs.md)

### `bart_tokenizer_path`

Occurrences: 4

Context: ...cial_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_path = os.path.join(self.tmpdirname, "bart_tokenizer")...

[View in documentation](test_modeling_rag.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...tion_mask,         )          outputs = tokenizer.batch_decode(output_ids, skip_special_tokens=True)          # ...

[View in documentation](test_modeling_rag.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...config,             generator_config,             bos_token_id=0,             decoder_start_token_id=2,         ...

[View in documentation](test_modeling_rag.py_docs.md)

### `cached_property`

Occurrences: 9

Context: ...rt tempfile import unittest from functools import cached_property from unittest.mock import patch  import numpy as ...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_custom_n_docs`

Occurrences: 2

Context: ...hape, (input_ids.shape[0], self.n_docs))      def check_model_custom_n_docs(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_generate`

Occurrences: 2

Context: ...           self.assertIsNotNone(outputs)      def check_model_generate(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_generate_from_context_input_ids`

Occurrences: 1

Context: ...hape, (input_ids.shape[0], self.n_docs))      def check_model_generate_from_context_input_ids(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_with_encoder_outputs`

Occurrences: 2

Context: ...  n_docs=generator_n_docs,             )      def check_model_with_encoder_outputs(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_with_end2end_retriever`

Occurrences: 2

Context: ...hape, (input_ids.shape[0], self.n_docs))      def check_model_with_end2end_retriever(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_with_mismatch_n_docs_value`

Occurrences: 2

Context: ...res.shape, (input_ids.shape[0], n_docs))      def check_model_with_mismatch_n_docs_value(         self,         config,         input_ids,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_with_retriever`

Occurrences: 2

Context: ...,             )         return retriever      def check_model_with_retriever(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `check_model_without_retriever`

Occurrences: 2

Context: ...           self.assertIsNotNone(outputs)      def check_model_without_retriever(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_rag.py_docs.md)

### `config_and_inputs`

Occurrences: 9

Context: ..._with_retriever(self):         inputs_dict = self.config_and_inputs         self.check_model_with_retriever(**inputs_...

[View in documentation](test_modeling_rag.py_docs.md)

### `context_attention_mask`

Occurrences: 26

Context: ...t",             )              context_input_ids, context_attention_mask, retrieved_doc_embeds = (                 out["co...

[View in documentation](test_modeling_rag.py_docs.md)

### `context_encoder`

Occurrences: 1

Context: ...oder_for_training(dpr_context_encoder)  # set the context_encoder for training             model.to(torch_device)  ...

[View in documentation](test_modeling_rag.py_docs.md)

### `context_encoder_tokenizer`

Occurrences: 2

Context: ...  self.assertIsNotNone(config.generator)          context_encoder_tokenizer = self.dpr_ctx_encoder_tokenizer         dpr_cont...

[View in documentation](test_modeling_rag.py_docs.md)

### `context_input_ids`

Occurrences: 26

Context: ...  return_tensors="pt",             )              context_input_ids, context_attention_mask, retrieved_doc_embeds = (...

[View in documentation](test_modeling_rag.py_docs.md)

### `ctx_encoder_tokenizer`

Occurrences: 1

Context: ...kenizer(context_encoder_tokenizer)  # setting the ctx_encoder_tokenizer.          for model_class in [RagTokenForGenerati...

[View in documentation](test_modeling_rag.py_docs.md)

### `dataset_path`

Occurrences: 9

Context: ...p_dir = tempfile.TemporaryDirectory()         cls.dataset_path = cls.temp_dir.name         cls.index_path = os.p...

[View in documentation](test_modeling_rag.py_docs.md)

### `dataset_revision`

Occurrences: 2

Context: ...,             retrieval_batch_size=8,             dataset_revision="b24a417",         )      @slow     def test_rag_...

[View in documentation](test_modeling_rag.py_docs.md)

### `dataset_split`

Occurrences: 2

Context: ...=300,             dataset="wiki_dpr",             dataset_split="train",             index_name="custom",        ...

[View in documentation](test_modeling_rag.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...ble():     import faiss     import torch     from datasets import Dataset, load_dataset      from transforme...

[View in documentation](test_modeling_rag.py_docs.md)

### `decoder_attention_mask`

Occurrences: 28

Context: ...ig, input_ids, attention_mask, decoder_input_ids, decoder_attention_mask, **kwargs     ):         self.assertIsNotNone(con...

[View in documentation](test_modeling_rag.py_docs.md)

### `decoder_input_ids`

Occurrences: 61

Context: ...         self, config, input_ids, attention_mask, decoder_input_ids, decoder_attention_mask, **kwargs     ):         ...

[View in documentation](test_modeling_rag.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...          num_return_sequences=2,                 decoder_start_token_id=config.generator.eos_token_id,             )     ...

[View in documentation](test_modeling_rag.py_docs.md)

### `do_deduplication`

Occurrences: 2

Context: ...           doc_scores=doc_scores,                 do_deduplication=True,             )              self.assertIsNot...

[View in documentation](test_modeling_rag.py_docs.md)

### `doc_scores`

Occurrences: 28

Context: ...# doc scores             self.assertEqual(outputs.doc_scores.shape, (input_ids.shape[0], self.n_docs))      de...

[View in documentation](test_modeling_rag.py_docs.md)

### `doc_sep`

Occurrences: 2

Context: ...e=50264,             title_sep=" / ",             doc_sep=" // ",             n_docs=5,             max_com...

[View in documentation](test_modeling_rag.py_docs.md)

### `docs_dict`

Occurrences: 4

Context: ...ut_ids, attention_mask=attention_mask)[0]         docs_dict = retriever(             input_ids.detach().cpu()...

[View in documentation](test_modeling_rag.py_docs.md)

### `dpr_config_and_inputs`

Occurrences: 4

Context: ...ion_encoder_tester = DPRModelTester(self)         dpr_config_and_inputs = question_encoder_tester.prepare_config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `dpr_context_encoder`

Occurrences: 2

Context: ...okenizer = self.dpr_ctx_encoder_tokenizer         dpr_context_encoder = DPRContextEncoder(config.question_encoder)  # d...

[View in documentation](test_modeling_rag.py_docs.md)

### `dpr_ctx_encoder_tokenizer`

Occurrences: 2

Context: ..., "dpr_tokenizer"))      @cached_property     def dpr_ctx_encoder_tokenizer(self) -> DPRContextEncoderTokenizer:         retu...

[View in documentation](test_modeling_rag.py_docs.md)

### `dpr_tokenizer`

Occurrences: 5

Context: ...r_tokenizer_path = os.path.join(self.tmpdirname, "dpr_tokenizer")         os.makedirs(dpr_tokenizer_path, exist_o...

[View in documentation](test_modeling_rag.py_docs.md)

### `dpr_tokenizer_path`

Occurrences: 3

Context: ...   "low",             "lowest",         ]         dpr_tokenizer_path = os.path.join(self.tmpdirname, "dpr_tokenizer") ...

[View in documentation](test_modeling_rag.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...ecoder_attention_mask,             )              encoder_outputs = BaseModelOutput(outputs.generator_enc_last_hidd...

[View in documentation](test_modeling_rag.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...          decoder_start_token_id=config.generator.eos_token_id,             )              self.assertIsNotNone(...

[View in documentation](test_modeling_rag.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...kenizer")         os.makedirs(dpr_tokenizer_path, exist_ok=True)         self.vocab_file = os.path.join(dpr_...

[View in documentation](test_modeling_rag.py_docs.md)

### `expected_doc_scores`

Occurrences: 4

Context: ...ual(output.logits.shape, expected_shape)          expected_doc_scores = torch.tensor([[75.0286, 74.4998, 74.0804, 74.03...

[View in documentation](test_modeling_rag.py_docs.md)

### `expected_loss`

Occurrences: 4

Context: ...ores, output.doc_scores, atol=TOLERANCE)          expected_loss = torch.tensor([36.7368]).to(torch_device)       ...

[View in documentation](test_modeling_rag.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ... labels=decoder_input_ids,             )          expected_shape = torch.Size([5, 5, 50264])         self.assertEq...

[View in documentation](test_modeling_rag.py_docs.md)

### `faiss`

Occurrences: 7

Context: ..._available() and is_faiss_available():     import faiss     import torch     from datasets import Dataset...

[View in documentation](test_modeling_rag.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...etriever(self, config):         dataset = Dataset.from_dict(             {                 "id": ["0", "1", "...

[View in documentation](test_modeling_rag.py_docs.md)

### `from_pretrained`

Occurrences: 35

Context: ...nizer:         return DPRQuestionEncoderTokenizer.from_pretrained(os.path.join(self.tmpdirname, "dpr_tokenizer"))  ...

[View in documentation](test_modeling_rag.py_docs.md)

### `from_pretrained_question_encoder_generator`

Occurrences: 4

Context: ...    return (             RagSequenceForGeneration.from_pretrained_question_encoder_generator(                 "facebook/dpr-question_encoder-s...

[View in documentation](test_modeling_rag.py_docs.md)

### `from_question_encoder_generator_configs`

Occurrences: 4

Context: ...ict["attention_mask"]          config = RagConfig.from_question_encoder_generator_configs(             question_encoder_config,            ...

[View in documentation](test_modeling_rag.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property from unittest.mock import ...

[View in documentation](test_modeling_rag.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      @cached_property     def sequence_mode...

[View in documentation](test_modeling_rag.py_docs.md)

### `generator_config`

Occurrences: 8

Context: ...t_mask, _, _, _) = dpr_config_and_inputs         (generator_config, bart_inputs_dict) = bart_config_and_inputs      ...

[View in documentation](test_modeling_rag.py_docs.md)

### `generator_enc_last_hidden_state`

Occurrences: 6

Context: ...        self.assertEqual(                 outputs.generator_enc_last_hidden_state.shape,                 (self.n_docs * decoder_inp...

[View in documentation](test_modeling_rag.py_docs.md)

### `generator_max_length`

Occurrences: 1

Context: ... question_encoder_max_length=200,                 generator_max_length=200,             ).to(torch_device)             #...

[View in documentation](test_modeling_rag.py_docs.md)

### `generator_n_docs`

Occurrences: 3

Context: ...attention_mask,         retriever_n_docs,         generator_n_docs,         **kwargs,     ):         self.assertIsNo...

[View in documentation](test_modeling_rag.py_docs.md)

### `generator_tester`

Occurrences: 4

Context: ...ncoder_tester.prepare_config_and_inputs()         generator_tester = BartModelTester(self)         bart_config_and_i...

[View in documentation](test_modeling_rag.py_docs.md)

### `generator_tokenizer`

Occurrences: 7

Context: ...der_tokenizer=self.dpr_tokenizer,                 generator_tokenizer=tokenizer,             )         return retriever...

[View in documentation](test_modeling_rag.py_docs.md)

### `get_rag_config`

Occurrences: 8

Context: ...ch_device)             .eval()         )      def get_rag_config(self):         question_encoder_config = AutoConf...

[View in documentation](test_modeling_rag.py_docs.md)

### `get_retriever`

Occurrences: 9

Context: ...by PyTorch         cleanup(torch_device)      def get_retriever(self, config):         dataset = Dataset.from_dic...

[View in documentation](test_modeling_rag.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     get_tests_dir,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_rag.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...pe[0], self.max_combined_length, config.generator.hidden_size),             )             # doc scores         ...

[View in documentation](test_modeling_rag.py_docs.md)

### `index_name`

Occurrences: 5

Context: ...",             dataset_split="train",             index_name="custom",             passages_path=self.dataset_...

[View in documentation](test_modeling_rag.py_docs.md)

### `index_path`

Occurrences: 14

Context: ... cls.dataset_path = cls.temp_dir.name         cls.index_path = os.path.join(cls.temp_dir.name, "index.faiss") ...

[View in documentation](test_modeling_rag.py_docs.md)

### `input_dict`

Occurrences: 9

Context: ...).to(             torch_device         )          input_dict = tokenizer(             self.test_data_questions...

[View in documentation](test_modeling_rag.py_docs.md)

### `input_ids`

Occurrences: 90

Context: ...check_model_with_retriever(         self, config, input_ids, attention_mask, decoder_input_ids, decoder_atten...

[View in documentation](test_modeling_rag.py_docs.md)

### `input_mask`

Occurrences: 4

Context: ...          (question_encoder_config, input_ids, _, input_mask, _, _, _) = dpr_config_and_inputs         (genera...

[View in documentation](test_modeling_rag.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ...     def test_model_with_retriever(self):         inputs_dict = self.config_and_inputs         self.check_model...

[View in documentation](test_modeling_rag.py_docs.md)

### `is_datasets_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_datasets_available, is_faiss_available, is_torch_available  from ..b...

[View in documentation](test_modeling_rag.py_docs.md)

### `is_encoder_decoder`

Occurrences: 10

Context: ....eval()              self.assertTrue(model.config.is_encoder_decoder)              outputs = model(                 in...

[View in documentation](test_modeling_rag.py_docs.md)

### `is_faiss_available`

Occurrences: 4

Context: ... transformers.utils import is_datasets_available, is_faiss_available, is_torch_available  from ..bart.test_modeling_ba...

[View in documentation](test_modeling_rag.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...import is_datasets_available, is_faiss_available, is_torch_available  from ..bart.test_modeling_bart import BartModelT...

[View in documentation](test_modeling_rag.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import shutil import tempfile import un...

[View in documentation](test_modeling_rag.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...   import torch     from datasets import Dataset, load_dataset      from transformers import (         AutoConfi...

[View in documentation](test_modeling_rag.py_docs.md)

### `loss_init`

Occurrences: 4

Context: ... labels=decoder_input_ids,             )          loss_init = output.loss          self.assertAlmostEqual(los...

[View in documentation](test_modeling_rag.py_docs.md)

### `loss_pretrained`

Occurrences: 4

Context: ...decoder_input_ids,                 )              loss_pretrained = output.loss             del rag_sequence       ...

[View in documentation](test_modeling_rag.py_docs.md)

### `max_combined_length`

Occurrences: 12

Context: ...    retrieval_vector_size = 32     n_docs = 3     max_combined_length = 16      def setUp(self):         self.tmpdirnam...

[View in documentation](test_modeling_rag.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...self.assertTrue(rag_token.question_encoder.config.max_length == 200)             self.assertTrue(rag_token.gen...

[View in documentation](test_modeling_rag.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ART_VOCAB_FILES_NAMES["vocab_file"])         self.merges_file = os.path.join(bart_tokenizer_path, BART_VOCAB_FI...

[View in documentation](test_modeling_rag.py_docs.md)

### `metric_type`

Occurrences: 1

Context: ..._faiss_index("embeddings", string_factory="Flat", metric_type=faiss.METRIC_INNER_PRODUCT)         tokenizer = s...

[View in documentation](test_modeling_rag.py_docs.md)

### `mock_load_dataset`

Occurrences: 2

Context: ...ormers.models.rag.retrieval_rag.load_dataset") as mock_load_dataset:             mock_load_dataset.return_value = dat...

[View in documentation](test_modeling_rag.py_docs.md)

### `model_class`

Occurrences: 16

Context: ...lf.assertIsNotNone(config.generator)          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_rag.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...kenizer = self.bart_tokenizer if config.generator.model_type == "bart" else self.t5_tokenizer         with pat...

[View in documentation](test_modeling_rag.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...        RagTokenizer,     )     from transformers.modeling_outputs import BaseModelOutput   def _assert_tensors_equa...

[View in documentation](test_modeling_rag.py_docs.md)

### `n_docs`

Occurrences: 30

Context: ...else ()     )      retrieval_vector_size = 32     n_docs = 3     max_combined_length = 16      def setUp(s...

[View in documentation](test_modeling_rag.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...er_input_ids.to(torch_device)          with torch.no_grad():             output = rag_sequence(            ...

[View in documentation](test_modeling_rag.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...             input_ids=input_ids,                 num_beams=2,                 num_return_sequences=2,       ...

[View in documentation](test_modeling_rag.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...ids,                 num_beams=2,                 num_return_sequences=2,                 decoder_start_token_id=config....

[View in documentation](test_modeling_rag.py_docs.md)

### `numpy`

Occurrences: 7

Context: ..._property from unittest.mock import patch  import numpy as np import requests  from transformers import B...

[View in documentation](test_modeling_rag.py_docs.md)

### `output_ids`

Occurrences: 12

Context: ...  input_ids = input_ids.to(torch_device)          output_ids = rag_token.generate(             input_ids,     ...

[View in documentation](test_modeling_rag.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...             is_encoder_decoder=True,             pad_token_id=1,             vocab_size=50264,             titl...

[View in documentation](test_modeling_rag.py_docs.md)

### `passages_path`

Occurrences: 5

Context: ...in",             index_name="custom",             passages_path=self.dataset_path,             index_path=self.in...

[View in documentation](test_modeling_rag.py_docs.md)

### `patch`

Occurrences: 2

Context: ... import cached_property from unittest.mock import patch  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_rag.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...  dpr_config_and_inputs = question_encoder_tester.prepare_config_and_inputs()         generator_tester = BartModelTester(self...

[View in documentation](test_modeling_rag.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...        bart_config_and_inputs = generator_tester.prepare_config_and_inputs_for_common()          (question_encoder_config, input_ids, _...

[View in documentation](test_modeling_rag.py_docs.md)

### `pretrained`

Occurrences: 2

Context: ...o(torch_device)             # check that the from pretrained methods work             rag_sequence.save_pretra...

[View in documentation](test_modeling_rag.py_docs.md)

### `question_encoder`

Occurrences: 35

Context: ...kwargs     ):         self.assertIsNotNone(config.question_encoder)         self.assertIsNotNone(config.generator)  ...

[View in documentation](test_modeling_rag.py_docs.md)

### `question_encoder_config`

Occurrences: 8

Context: ....prepare_config_and_inputs_for_common()          (question_encoder_config, input_ids, _, input_mask, _, _, _) = dpr_config_...

[View in documentation](test_modeling_rag.py_docs.md)

### `question_encoder_max_length`

Occurrences: 1

Context: ...               config=rag_config,                 question_encoder_max_length=200,                 generator_max_length=200,   ...

[View in documentation](test_modeling_rag.py_docs.md)

### `question_encoder_tester`

Occurrences: 4

Context: ...property     def config_and_inputs(self):         question_encoder_tester = DPRModelTester(self)         dpr_config_and_inp...

[View in documentation](test_modeling_rag.py_docs.md)

### `question_encoder_tokenizer`

Occurrences: 7

Context: ...etriever(                 config,                 question_encoder_tokenizer=self.dpr_tokenizer,                 generator_tok...

[View in documentation](test_modeling_rag.py_docs.md)

### `question_hidden_states`

Occurrences: 19

Context: ...rue(model.config.is_encoder_decoder)              question_hidden_states = model.question_encoder(input_ids, attention_mas...

[View in documentation](test_modeling_rag.py_docs.md)

### `rag_config`

Occurrences: 16

Context: ...   def test_rag_sequence_inference(self):         rag_config = self.get_rag_config()         rag_decoder_token...

[View in documentation](test_modeling_rag.py_docs.md)

### `rag_decoder_tokenizer`

Occurrences: 20

Context: ...       rag_config = self.get_rag_config()         rag_decoder_tokenizer = BartTokenizer.from_pretrained("facebook/bart-la...

[View in documentation](test_modeling_rag.py_docs.md)

### `rag_question_encoder_tokenizer`

Occurrences: 18

Context: ...rom_pretrained("facebook/bart-large-cnn")         rag_question_encoder_tokenizer = DPRQuestionEncoderTokenizer.from_pretrained(   ...

[View in documentation](test_modeling_rag.py_docs.md)

### `rag_retriever`

Occurrences: 16

Context: ...uestion_encoder-single-nq-base"         )         rag_retriever = RagRetriever(             rag_config,          ...

[View in documentation](test_modeling_rag.py_docs.md)

### `rag_sequence`

Occurrences: 21

Context: ...kenizer=rag_decoder_tokenizer,         )          rag_sequence = self.sequence_model         rag_sequence.set_re...

[View in documentation](test_modeling_rag.py_docs.md)

### `rag_token`

Occurrences: 21

Context: ...kenizer=rag_decoder_tokenizer,         )          rag_token = self.token_model         rag_token.set_retrieve...

[View in documentation](test_modeling_rag.py_docs.md)

### `requests`

Occurrences: 3

Context: ...test.mock import patch  import numpy as np import requests  from transformers import BartTokenizer, T5Tokeni...

[View in documentation](test_modeling_rag.py_docs.md)

### `require_retrieval`

Occurrences: 6

Context: ...: " + msg         raise AssertionError(msg)   def require_retrieval(test_case):     """     Decorator marking a test ...

[View in documentation](test_modeling_rag.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...tils import (     cleanup,     get_tests_dir,     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_rag.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...    get_tests_dir,     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_non_multi_a...

[View in documentation](test_modeling_rag.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_non_multi_accelerator,     slo...

[View in documentation](test_modeling_rag.py_docs.md)

### `require_torch_non_multi_accelerator`

Occurrences: 2

Context: ...e,     require_tokenizers,     require_torch,     require_torch_non_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_rag.py_docs.md)

### `retrieval_batch_size`

Occurrences: 2

Context: ...           retrieval_vector_size=768,             retrieval_batch_size=8,             dataset_revision="b24a417",       ...

[View in documentation](test_modeling_rag.py_docs.md)

### `retrieval_rag`

Occurrences: 1

Context: ...nizer         with patch("transformers.models.rag.retrieval_rag.load_dataset") as mock_load_dataset:             ...

[View in documentation](test_modeling_rag.py_docs.md)

### `retrieval_vector_size`

Occurrences: 10

Context: ...d is_faiss_available()         else ()     )      retrieval_vector_size = 32     n_docs = 3     max_combined_length = 16 ...

[View in documentation](test_modeling_rag.py_docs.md)

### `retrieved_doc_embeds`

Occurrences: 21

Context: ...       context_input_ids, context_attention_mask, retrieved_doc_embeds = (                 out["context_input_ids"],    ...

[View in documentation](test_modeling_rag.py_docs.md)

### `retriever_n_docs`

Occurrences: 3

Context: ...nput_ids,         decoder_attention_mask,         retriever_n_docs,         generator_n_docs,         **kwargs,     ...

[View in documentation](test_modeling_rag.py_docs.md)

### `return_tensors`

Occurrences: 18

Context: ...  prefix=config.generator.prefix,                 return_tensors="pt",             )              context_input_id...

[View in documentation](test_modeling_rag.py_docs.md)

### `return_value`

Occurrences: 1

Context: ... mock_load_dataset:             mock_load_dataset.return_value = dataset             retriever = RagRetriever(  ...

[View in documentation](test_modeling_rag.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ....tmpdirname, "t5_tokenizer")         t5_tokenizer.save_pretrained(t5_tokenizer_path)      @cached_property     def ...

[View in documentation](test_modeling_rag.py_docs.md)

### `save_to_disk`

Occurrences: 2

Context: ...rnal-testing/wiki_dpr_dummy")["train"]         ds.save_to_disk(cls.dataset_path)          url = "https://hugging...

[View in documentation](test_modeling_rag.py_docs.md)

### `sequence_model`

Occurrences: 3

Context: ...e, gc_collect=True)      @cached_property     def sequence_model(self):         return (             RagSequenceFo...

[View in documentation](test_modeling_rag.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... n_docs = 3     max_combined_length = 16      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_modeling_rag.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...ests(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.temp_dir = tempfile.TemporaryDi...

[View in documentation](test_modeling_rag.py_docs.md)

### `set_context_encoder_for_training`

Occurrences: 1

Context: ...ss(config, retriever=retriever)             model.set_context_encoder_for_training(dpr_context_encoder)  # set the context_encoder f...

[View in documentation](test_modeling_rag.py_docs.md)

### `set_ctx_encoder_tokenizer`

Occurrences: 1

Context: ...er = self.get_retriever(config)         retriever.set_ctx_encoder_tokenizer(context_encoder_tokenizer)  # setting the ctx_enc...

[View in documentation](test_modeling_rag.py_docs.md)

### `set_retriever`

Occurrences: 4

Context: ...quence = self.sequence_model         rag_sequence.set_retriever(rag_retriever)          input_ids = rag_question_...

[View in documentation](test_modeling_rag.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...under the License.   import json import os import shutil import tempfile import unittest from functools im...

[View in documentation](test_modeling_rag.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...t_1 = rag_decoder_tokenizer.decode(output_ids[0], skip_special_tokens=True)         output_text_2 = rag_decoder_tokeniz...

[View in documentation](test_modeling_rag.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...\u0120l o", "\u0120lo w", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_...

[View in documentation](test_modeling_rag.py_docs.md)

### `string_factory`

Occurrences: 1

Context: ...  )         dataset.add_faiss_index("embeddings", string_factory="Flat", metric_type=faiss.METRIC_INNER_PRODUCT)  ...

[View in documentation](test_modeling_rag.py_docs.md)

### `t5_tokenizer`

Occurrences: 6

Context: ...             fp.write("\n".join(merges))          t5_tokenizer = T5Tokenizer(T5_SAMPLE_VOCAB)         t5_tokeniz...

[View in documentation](test_modeling_rag.py_docs.md)

### `tearDown`

Occurrences: 5

Context: ...h.join(self.tmpdirname, "t5_tokenizer"))      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_modeling_rag.py_docs.md)

### `tearDownClass`

Occurrences: 2

Context: ...write(response.content)      @classmethod     def tearDownClass(cls):         cls.temp_dir.cleanup()      def tea...

[View in documentation](test_modeling_rag.py_docs.md)

### `temp_dir`

Occurrences: 8

Context: ...@classmethod     def setUpClass(cls):         cls.temp_dir = tempfile.TemporaryDirectory()         cls.datas...

[View in documentation](test_modeling_rag.py_docs.md)

### `tempfile`

Occurrences: 6

Context: ...nse.   import json import os import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_case`

Occurrences: 4

Context: ...raise AssertionError(msg)   def require_retrieval(test_case):     """     Decorator marking a test that requi...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_data_questions`

Occurrences: 4

Context: ...2, EXPECTED_OUTPUT_TEXT_2)      @property     def test_data_questions(self):         return [             "who got the ...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_generate`

Occurrences: 1

Context: ...odel_with_encoder_outputs(**inputs_dict)      def test_model_generate(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_with_custom_n_docs`

Occurrences: 1

Context: ...self.check_model_generate(**inputs_dict)      def test_model_with_custom_n_docs(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_with_encoder_outputs`

Occurrences: 1

Context: ...k_model_without_retriever(**inputs_dict)      def test_model_with_encoder_outputs(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_with_end2end_retriever`

Occurrences: 1

Context: ...heck_model_with_retriever(**inputs_dict)      def test_model_with_end2end_retriever(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_with_mismatch_n_docs_value`

Occurrences: 1

Context: ...check_model_custom_n_docs(**inputs_dict)      def test_model_with_mismatch_n_docs_value(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_with_retriever`

Occurrences: 1

Context: ...hape, (input_ids.shape[0], self.n_docs))      def test_model_with_retriever(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_model_without_retriever`

Occurrences: 1

Context: ...el_with_end2end_retriever(**inputs_dict)      def test_model_without_retriever(self):         inputs_dict = self.config_and_inpu...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_modeling_bart`

Occurrences: 1

Context: ..._faiss_available, is_torch_available  from ..bart.test_modeling_bart import BartModelTester from ..dpr.test_modeling_d...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_modeling_dpr`

Occurrences: 1

Context: ...t_modeling_bart import BartModelTester from ..dpr.test_modeling_dpr import DPRModelTester from ..t5.test_modeling_t5 ...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_sequence_from_pretrained`

Occurrences: 1

Context: ..._revision="b24a417",         )      @slow     def test_rag_sequence_from_pretrained(self):         rag_config = self.get_rag_config()...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_sequence_generate_batch`

Occurrences: 1

Context: ...e in dragon ball z",         ]      @slow     def test_rag_sequence_generate_batch(self):         tokenizer = RagTokenizer.from_pret...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_sequence_generate_batch_from_context_input_ids`

Occurrences: 1

Context: ...ual(outputs, EXPECTED_OUTPUTS)      @slow     def test_rag_sequence_generate_batch_from_context_input_ids(self):         tokenizer = RagTokenizer.from_pret...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_sequence_generate_beam`

Occurrences: 1

Context: ...ext_2, EXPECTED_OUTPUT_TEXT_2)      @slow     def test_rag_sequence_generate_beam(self):         rag_config = self.get_rag_config()...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_sequence_inference`

Occurrences: 1

Context: ..._revision="b24a417",         )      @slow     def test_rag_sequence_inference(self):         rag_config = self.get_rag_config()...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_token_from_pretrained`

Occurrences: 1

Context: ...), loss_init.item(), places=4)      @slow     def test_rag_token_from_pretrained(self):         rag_config = self.get_rag_config()...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_token_generate_batch`

Occurrences: 1

Context: ...ual(outputs, EXPECTED_OUTPUTS)      @slow     def test_rag_token_generate_batch(self):         tokenizer = RagTokenizer.from_pret...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_token_generate_beam`

Occurrences: 1

Context: ..., output.loss, atol=TOLERANCE)      @slow     def test_rag_token_generate_beam(self):         rag_config = self.get_rag_config()...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_rag_token_inference`

Occurrences: 1

Context: ..., output.loss, atol=TOLERANCE)      @slow     def test_rag_token_inference(self):         rag_config = self.get_rag_config()...

[View in documentation](test_modeling_rag.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...= 1e-3  T5_SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model") if is_torch_available() and is_datasets_a...

[View in documentation](test_modeling_rag.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...NAMES as BART_VOCAB_FILES_NAMES from transformers.testing_utils import (     cleanup,     get_tests_dir,     requ...

[View in documentation](test_modeling_rag.py_docs.md)

### `title_sep`

Occurrences: 2

Context: ...n_id=1,             vocab_size=50264,             title_sep=" / ",             doc_sep=" // ",             n_...

[View in documentation](test_modeling_rag.py_docs.md)

### `tmp_dirname`

Occurrences: 6

Context: ...e)          with tempfile.TemporaryDirectory() as tmp_dirname:             rag_sequence = RagSequenceForGenerat...

[View in documentation](test_modeling_rag.py_docs.md)

### `token_model`

Occurrences: 3

Context: ...  .eval()         )      @cached_property     def token_model(self):         return (             RagTokenForGe...

[View in documentation](test_modeling_rag.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...enizer, T5Tokenizer from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES...

[View in documentation](test_modeling_rag.py_docs.md)

### `tokenization_dpr`

Occurrences: 1

Context: ...PR_VOCAB_FILES_NAMES from transformers.models.dpr.tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEnc...

[View in documentation](test_modeling_rag.py_docs.md)

### `tokenization_roberta`

Occurrences: 1

Context: ...EncoderTokenizer from transformers.models.roberta.tokenization_roberta import VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAME...

[View in documentation](test_modeling_rag.py_docs.md)

### `torch`

Occurrences: 23

Context: ...is_faiss_available():     import faiss     import torch     from datasets import Dataset, load_dataset   ...

[View in documentation](test_modeling_rag.py_docs.md)

### `torch_device`

Occurrences: 48

Context: ...equire_torch_non_multi_accelerator,     slow,     torch_device, ) from transformers.utils import is_datasets_ava...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...t patch  import numpy as np import requests  from transformers import BartTokenizer, T5Tokenizer from transforme...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...rGeneration,         RagTokenizer,     )     from transformers.modeling_outputs import BaseModelOutput   def _assert_tensors_equa...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...ansformers import BartTokenizer, T5Tokenizer from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers.models.dpr.tokenization_dpr`

Occurrences: 1

Context: ...t VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES from transformers.models.dpr.tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEnc...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers.models.roberta.tokenization_roberta`

Occurrences: 1

Context: ...ncoderTokenizer, DPRQuestionEncoderTokenizer from transformers.models.roberta.tokenization_roberta import VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAME...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAMES from transformers.testing_utils import (     cleanup,     get_tests_dir,     requ...

[View in documentation](test_modeling_rag.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import is_datasets_available, is_faiss_available,...

[View in documentation](test_modeling_rag.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...on import os import shutil import tempfile import unittest from functools import cached_property from unitte...

[View in documentation](test_modeling_rag.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...ittest from functools import cached_property from unittest.mock import patch  import numpy as np import requests ...

[View in documentation](test_modeling_rag.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_path = os.path...

[View in documentation](test_modeling_rag.py_docs.md)

### `use_dummy_dataset`

Occurrences: 2

Context: ...          index_path=self.index_path,             use_dummy_dataset=True,             retrieval_vector_size=768,     ...

[View in documentation](test_modeling_rag.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...s(dpr_tokenizer_path, exist_ok=True)         self.vocab_file = os.path.join(dpr_tokenizer_path, DPR_VOCAB_FILE...

[View in documentation](test_modeling_rag.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...[0], decoder_input_ids.shape[1], config.generator.vocab_size),             )             # generator encoder l...

[View in documentation](test_modeling_rag.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...e = tempfile.mkdtemp()          # DPR tok         vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_modeling_rag.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...h open(self.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_modeling_rag.py_docs.md)

### `wiki_dpr`

Occurrences: 2

Context: ...    max_combined_length=300,             dataset="wiki_dpr",             dataset_split="train",             ...

[View in documentation](test_modeling_rag.py_docs.md)

### `wiki_dpr_dummy`

Occurrences: 4

Context: ...)          ds = load_dataset("hf-internal-testing/wiki_dpr_dummy")["train"]         ds.save_to_disk(cls.dataset_pa...

[View in documentation](test_modeling_rag.py_docs.md)

