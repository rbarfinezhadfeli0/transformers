# Keywords: test_retrieval_rag.py

**File**: `tests/models/rag/test_retrieval_rag.py`
**Keywords extracted**: 109

---

## Keyword Index

### `BartConfig`

Occurrences: 3

Context: ...ransformers.models.bart.configuration_bart import BartConfig from transformers.models.bart.tokenization_bart i...

[View in documentation](test_retrieval_rag.py_docs.md)

### `BartTokenizer`

Occurrences: 3

Context: ...transformers.models.bart.tokenization_bart import BartTokenizer from transformers.models.bert.tokenization_bert i...

[View in documentation](test_retrieval_rag.py_docs.md)

### `CustomHFIndex`

Occurrences: 2

Context: ...from transformers.models.rag.retrieval_rag import CustomHFIndex, RagRetriever from transformers.models.roberta.to...

[View in documentation](test_retrieval_rag.py_docs.md)

### `DPRConfig`

Occurrences: 3

Context: ... transformers.models.dpr.configuration_dpr import DPRConfig from transformers.models.dpr.tokenization_dpr imp...

[View in documentation](test_retrieval_rag.py_docs.md)

### `DPRContextEncoderTokenizer`

Occurrences: 3

Context: ...m transformers.models.dpr.tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEncoderTokenizer from transformers.mo...

[View in documentation](test_retrieval_rag.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...rt patch  import numpy as np from datasets import Dataset  from transformers import is_faiss_available from...

[View in documentation](test_retrieval_rag.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_retrieval_rag.py_docs.md)

### `RagConfig`

Occurrences: 3

Context: ... transformers.models.rag.configuration_rag import RagConfig from transformers.models.rag.retrieval_rag import...

[View in documentation](test_retrieval_rag.py_docs.md)

### `RagRetriever`

Occurrences: 10

Context: ...rs.models.rag.retrieval_rag import CustomHFIndex, RagRetriever from transformers.models.roberta.tokenization_rob...

[View in documentation](test_retrieval_rag.py_docs.md)

### `RagRetrieverTest`

Occurrences: 1

Context: ...ilable():     import faiss   @require_faiss class RagRetrieverTest(TestCase):     def setUp(self):         self.tmpd...

[View in documentation](test_retrieval_rag.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...onical_hf_index_retriever()         with tempfile.TemporaryDirectory() as tmp_dirname:             with patch("transfo...

[View in documentation](test_retrieval_rag.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...mport shutil import tempfile from unittest import TestCase from unittest.mock import patch  import numpy as ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES from transformers.models...

[View in documentation](test_retrieval_rag.py_docs.md)

### `add_faiss_index`

Occurrences: 1

Context: ...r_size)],             }         )         dataset.add_faiss_index("embeddings", string_factory="Flat", metric_type=...

[View in documentation](test_retrieval_rag.py_docs.md)

### `bart_tokenizer`

Occurrences: 2

Context: ...t_tokenizer_path = os.path.join(self.tmpdirname, "bart_tokenizer")         os.makedirs(bart_tokenizer_path, exist_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `bart_tokenizer_path`

Occurrences: 4

Context: ...cial_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_path = os.path.join(self.tmpdirname, "bart_tokenizer")...

[View in documentation](test_retrieval_rag.py_docs.md)

### `configuration_bart`

Occurrences: 1

Context: ... is_faiss_available from transformers.models.bart.configuration_bart import BartConfig from transformers.models.bart.t...

[View in documentation](test_retrieval_rag.py_docs.md)

### `configuration_dpr`

Occurrences: 1

Context: ...PR_VOCAB_FILES_NAMES from transformers.models.dpr.configuration_dpr import DPRConfig from transformers.models.dpr.tok...

[View in documentation](test_retrieval_rag.py_docs.md)

### `configuration_rag`

Occurrences: 1

Context: ...tionEncoderTokenizer from transformers.models.rag.configuration_rag import RagConfig from transformers.models.rag.ret...

[View in documentation](test_retrieval_rag.py_docs.md)

### `context_attention_mask`

Occurrences: 6

Context: ...prefix, n_docs=n_docs)         context_input_ids, context_attention_mask, retrieved_doc_embeds = (             out["contex...

[View in documentation](test_retrieval_rag.py_docs.md)

### `context_encoder_tokenizer`

Occurrences: 2

Context: ...om_hf_index_end2end_retriever_call(self):         context_encoder_tokenizer = self.get_dpr_ctx_encoder_tokenizer()         n_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `context_input_ids`

Occurrences: 6

Context: ...r.config.generator.prefix, n_docs=n_docs)         context_input_ids, context_attention_mask, retrieved_doc_embeds = (...

[View in documentation](test_retrieval_rag.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ittest.mock import patch  import numpy as np from datasets import Dataset  from transformers import is_faiss...

[View in documentation](test_retrieval_rag.py_docs.md)

### `doc_dicts`

Occurrences: 18

Context: ...         )         retrieved_doc_embeds, doc_ids, doc_dicts = retriever.retrieve(hidden_states, n_docs=n_docs...

[View in documentation](test_retrieval_rag.py_docs.md)

### `doc_ids`

Occurrences: 8

Context: ...p.float32         )         retrieved_doc_embeds, doc_ids, doc_dicts = retriever.retrieve(hidden_states, n_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `dpr_tokenizer`

Occurrences: 3

Context: ...r_tokenizer_path = os.path.join(self.tmpdirname, "dpr_tokenizer")         os.makedirs(dpr_tokenizer_path, exist_o...

[View in documentation](test_retrieval_rag.py_docs.md)

### `dpr_tokenizer_path`

Occurrences: 3

Context: ...   "low",             "lowest",         ]         dpr_tokenizer_path = os.path.join(self.tmpdirname, "dpr_tokenizer") ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `drop_index`

Occurrences: 1

Context: ...f.tmpdirname, "index.faiss"))             dataset.drop_index("embeddings")             dataset.save_to_disk(os...

[View in documentation](test_retrieval_rag.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...kenizer")         os.makedirs(dpr_tokenizer_path, exist_ok=True)         self.vocab_file = os.path.join(dpr_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `faiss`

Occurrences: 4

Context: ...quire_torch   if is_faiss_available():     import faiss   @require_faiss class RagRetrieverTest(TestCase)...

[View in documentation](test_retrieval_rag.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...et_dummy_dataset(self):         dataset = Dataset.from_dict(             {                 "id": ["0", "1"], ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `from_disk`

Occurrences: 7

Context: ...    def get_dummy_custom_hf_index_retriever(self, from_disk: bool):         dataset = self.get_dummy_dataset(...

[View in documentation](test_retrieval_rag.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...nizer:         return DPRQuestionEncoderTokenizer.from_pretrained(os.path.join(self.tmpdirname, "dpr_tokenizer"))  ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `generator_tokenizer`

Occurrences: 3

Context: ...kenizer=self.get_dpr_tokenizer(),                 generator_tokenizer=self.get_bart_tokenizer(),             )         ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_bart_tokenizer`

Occurrences: 4

Context: ....join(self.tmpdirname, "dpr_tokenizer"))      def get_bart_tokenizer(self) -> BartTokenizer:         return BartTokeni...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_dpr_ctx_encoder_tokenizer`

Occurrences: 2

Context: ....join(self.tmpdirname, "dpr_tokenizer"))      def get_dpr_ctx_encoder_tokenizer(self) -> DPRContextEncoderTokenizer:         retu...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_dpr_tokenizer`

Occurrences: 4

Context: ...             fp.write("\n".join(merges))      def get_dpr_tokenizer(self) -> DPRQuestionEncoderTokenizer:         ret...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_dummy_canonical_hf_index_retriever`

Occurrences: 4

Context: ...IC_INNER_PRODUCT)         return dataset      def get_dummy_canonical_hf_index_retriever(self):         dataset = self.get_dummy_dataset()...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_dummy_custom_hf_index_retriever`

Occurrences: 6

Context: ...,             )         return retriever      def get_dummy_custom_hf_index_retriever(self, from_disk: bool):         dataset = self.ge...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_dummy_dataset`

Occurrences: 4

Context: ...:         shutil.rmtree(self.tmpdirname)      def get_dummy_dataset(self):         dataset = Dataset.from_dict(      ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `get_index`

Occurrences: 1

Context: ...lf.tmpdirname, "index.faiss")             dataset.get_index("embeddings").save(os.path.join(self.tmpdirname, ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `hidden_states`

Occurrences: 17

Context: ....get_dummy_canonical_hf_index_retriever()         hidden_states = np.array(             [np.ones(self.retrieval_v...

[View in documentation](test_retrieval_rag.py_docs.md)

### `index_name`

Occurrences: 1

Context: ...    generator=BartConfig().to_dict(),             index_name="custom",         )         if from_disk:        ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `index_path`

Occurrences: 1

Context: ...in(self.tmpdirname, "dataset")             config.index_path = os.path.join(self.tmpdirname, "index.faiss")   ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `is_faiss_available`

Occurrences: 2

Context: ...datasets import Dataset  from transformers import is_faiss_available from transformers.models.bart.configuration_bart ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile from unit...

[View in documentation](test_retrieval_rag.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...with patch("transformers.models.rag.retrieval_rag.load_dataset") as mock_load_dataset:             mock_load_dat...

[View in documentation](test_retrieval_rag.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ART_VOCAB_FILES_NAMES["vocab_file"])         self.merges_file = os.path.join(bart_tokenizer_path, BART_VOCAB_FI...

[View in documentation](test_retrieval_rag.py_docs.md)

### `metric_type`

Occurrences: 1

Context: ..._faiss_index("embeddings", string_factory="Flat", metric_type=faiss.METRIC_INNER_PRODUCT)         return datase...

[View in documentation](test_retrieval_rag.py_docs.md)

### `mock_load_dataset`

Occurrences: 4

Context: ...ormers.models.rag.retrieval_rag.load_dataset") as mock_load_dataset:             mock_load_dataset.return_value = dat...

[View in documentation](test_retrieval_rag.py_docs.md)

### `n_docs`

Occurrences: 28

Context: ...onical_hf_index_retriever_retrieve(self):         n_docs = 1         retriever = self.get_dummy_canonical_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... TestCase from unittest.mock import patch  import numpy as np from datasets import Dataset  from transfor...

[View in documentation](test_retrieval_rag.py_docs.md)

### `passages_path`

Occurrences: 1

Context: ...       )         if from_disk:             config.passages_path = os.path.join(self.tmpdirname, "dataset")       ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `patch`

Occurrences: 3

Context: ...nittest import TestCase from unittest.mock import patch  import numpy as np from datasets import Dataset ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `question_encoder`

Occurrences: 2

Context: ...ctor_size=self.retrieval_vector_size,             question_encoder=DPRConfig().to_dict(),             generator=Bart...

[View in documentation](test_retrieval_rag.py_docs.md)

### `question_encoder_tokenizer`

Occurrences: 3

Context: ...etriever(                 config,                 question_encoder_tokenizer=self.get_dpr_tokenizer(),                 generat...

[View in documentation](test_retrieval_rag.py_docs.md)

### `question_input_ids`

Occurrences: 5

Context: ....get_dummy_canonical_hf_index_retriever()         question_input_ids = [[5, 7], [10, 11]]         hidden_states = np.a...

[View in documentation](test_retrieval_rag.py_docs.md)

### `require_faiss`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_faiss, require_sentencepiece, require_tokenizers, requi...

[View in documentation](test_retrieval_rag.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ... transformers.testing_utils import require_faiss, require_sentencepiece, require_tokenizers, require_torch   if is_faiss_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...tils import require_faiss, require_sentencepiece, require_tokenizers, require_torch   if is_faiss_available():     imp...

[View in documentation](test_retrieval_rag.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...faiss, require_sentencepiece, require_tokenizers, require_torch   if is_faiss_available():     import faiss   @re...

[View in documentation](test_retrieval_rag.py_docs.md)

### `retrieval_rag`

Occurrences: 3

Context: ...rag import RagConfig from transformers.models.rag.retrieval_rag import CustomHFIndex, RagRetriever from transform...

[View in documentation](test_retrieval_rag.py_docs.md)

### `retrieval_vector_size`

Occurrences: 29

Context: ...self.tmpdirname = tempfile.mkdtemp()         self.retrieval_vector_size = 8          # DPR tok         vocab_tokens = [  ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `retrieved_doc_embeds`

Occurrences: 14

Context: ...vector_size)], dtype=np.float32         )         retrieved_doc_embeds, doc_ids, doc_dicts = retriever.retrieve(hidden_s...

[View in documentation](test_retrieval_rag.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...or.prefix,             n_docs=n_docs,             return_tensors="pt",         )         context_input_ids, contex...

[View in documentation](test_retrieval_rag.py_docs.md)

### `return_value`

Occurrences: 2

Context: ... mock_load_dataset:             mock_load_dataset.return_value = dataset             retriever = RagRetriever(  ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...elf.get_dummy_dataset()                 retriever.save_pretrained(tmp_dirname)                 retriever = RagRetri...

[View in documentation](test_retrieval_rag.py_docs.md)

### `save_to_disk`

Occurrences: 1

Context: ...aset.drop_index("embeddings")             dataset.save_to_disk(os.path.join(self.tmpdirname, "dataset"))        ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e_faiss class RagRetrieverTest(TestCase):     def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_retrieval_rag.py_docs.md)

### `set_ctx_encoder_tokenizer`

Occurrences: 1

Context: ...ndex_retriever(from_disk=False)         retriever.set_ctx_encoder_tokenizer(context_encoder_tokenizer)          question_inpu...

[View in documentation](test_retrieval_rag.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile from unittest import TestCase fro...

[View in documentation](test_retrieval_rag.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...\u0120l o", "\u0120lo w", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `string_factory`

Occurrences: 1

Context: ...  )         dataset.add_faiss_index("embeddings", string_factory="Flat", metric_type=faiss.METRIC_INNER_PRODUCT)  ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...join(self.tmpdirname, "bart_tokenizer"))      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...ense.  import json import os import shutil import tempfile from unittest import TestCase from unittest.mock ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_canonical_hf_index_retriever_retrieve`

Occurrences: 1

Context: ...,             )         return retriever      def test_canonical_hf_index_retriever_retrieve(self):         n_docs = 1         retriever = sel...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_canonical_hf_index_retriever_save_and_from_pretrained`

Occurrences: 1

Context: ...tListEqual(doc_ids.tolist(), [[1], [0]])      def test_canonical_hf_index_retriever_save_and_from_pretrained(self):         retriever = self.get_dummy_canonic...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_custom_hf_index_end2end_retriever_call`

Occurrences: 1

Context: ...ire_tokenizers     @require_sentencepiece     def test_custom_hf_index_end2end_retriever_call(self):         context_encoder_tokenizer = self.g...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_custom_hf_index_retriever_retrieve`

Occurrences: 1

Context: ...        self.assertTrue(out is not None)      def test_custom_hf_index_retriever_retrieve(self):         n_docs = 1         retriever = sel...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_custom_hf_index_retriever_retrieve_from_disk`

Occurrences: 1

Context: ...        self.assertTrue(out is not None)      def test_custom_hf_index_retriever_retrieve_from_disk(self):         n_docs = 1         retriever = sel...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_custom_hf_index_retriever_save_and_from_pretrained`

Occurrences: 1

Context: ...tListEqual(doc_ids.tolist(), [[1], [0]])      def test_custom_hf_index_retriever_save_and_from_pretrained(self):         retriever = self.get_dummy_custom_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_custom_hf_index_retriever_save_and_from_pretrained_from_disk`

Occurrences: 1

Context: ...tListEqual(doc_ids.tolist(), [[1], [0]])      def test_custom_hf_index_retriever_save_and_from_pretrained_from_disk(self):         retriever = self.get_dummy_custom_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `test_hf_index_retriever_call`

Occurrences: 1

Context: ...ire_tokenizers     @require_sentencepiece     def test_hf_index_retriever_call(self):         import torch          n_docs = 1  ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...NAMES as BART_VOCAB_FILES_NAMES from transformers.testing_utils import require_faiss, require_sentencepiece, requ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tmp_dirname`

Occurrences: 9

Context: ...r()         with tempfile.TemporaryDirectory() as tmp_dirname:             with patch("transformers.models.rag....

[View in documentation](test_retrieval_rag.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...or_size,             question_encoder=DPRConfig().to_dict(),             generator=BartConfig().to_dict(), ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tokenization_bart`

Occurrences: 1

Context: ...t import BartConfig from transformers.models.bart.tokenization_bart import BartTokenizer from transformers.models.ber...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...mport BartTokenizer from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tokenization_dpr`

Occurrences: 1

Context: ...dpr import DPRConfig from transformers.models.dpr.tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEnc...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tokenization_roberta`

Occurrences: 1

Context: ...ex, RagRetriever from transformers.models.roberta.tokenization_roberta import VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAME...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tokenized_doc_attention_mask`

Occurrences: 1

Context: ...     all(k in out for k in ("tokenized_doc_ids", "tokenized_doc_attention_mask")), True         )  # check for doc token related...

[View in documentation](test_retrieval_rag.py_docs.md)

### `tokenized_doc_ids`

Occurrences: 1

Context: ....assertEqual(             all(k in out for k in ("tokenized_doc_ids", "tokenized_doc_attention_mask")), True         ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `torch`

Occurrences: 4

Context: ...est_hf_index_retriever_call(self):         import torch          n_docs = 1         retriever = self.get_...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...rt numpy as np from datasets import Dataset  from transformers import is_faiss_available from transformers.model...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.bart.configuration_bart`

Occurrences: 1

Context: ... from transformers import is_faiss_available from transformers.models.bart.configuration_bart import BartConfig from transformers.models.bart.t...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.bart.tokenization_bart`

Occurrences: 1

Context: ...ls.bart.configuration_bart import BartConfig from transformers.models.bart.tokenization_bart import BartTokenizer from transformers.models.ber...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ....bart.tokenization_bart import BartTokenizer from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.dpr.configuration_dpr`

Occurrences: 1

Context: ...t VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES from transformers.models.dpr.configuration_dpr import DPRConfig from transformers.models.dpr.tok...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.dpr.tokenization_dpr`

Occurrences: 1

Context: ...odels.dpr.configuration_dpr import DPRConfig from transformers.models.dpr.tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEnc...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.rag.configuration_rag`

Occurrences: 1

Context: ...ncoderTokenizer, DPRQuestionEncoderTokenizer from transformers.models.rag.configuration_rag import RagConfig from transformers.models.rag.ret...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.rag.retrieval_rag`

Occurrences: 3

Context: ...odels.rag.configuration_rag import RagConfig from transformers.models.rag.retrieval_rag import CustomHFIndex, RagRetriever from transform...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.models.roberta.tokenization_roberta`

Occurrences: 1

Context: ...ieval_rag import CustomHFIndex, RagRetriever from transformers.models.roberta.tokenization_roberta import VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAME...

[View in documentation](test_retrieval_rag.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAMES from transformers.testing_utils import require_faiss, require_sentencepiece, requ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...json import os import shutil import tempfile from unittest import TestCase from unittest.mock import patch  ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...mport tempfile from unittest import TestCase from unittest.mock import patch  import numpy as np from datasets im...

[View in documentation](test_retrieval_rag.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_path = os.path...

[View in documentation](test_retrieval_rag.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...s(dpr_tokenizer_path, exist_ok=True)         self.vocab_file = os.path.join(dpr_tokenizer_path, DPR_VOCAB_FILE...

[View in documentation](test_retrieval_rag.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...rieval_vector_size = 8          # DPR tok         vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_retrieval_rag.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...h open(self.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_retrieval_rag.py_docs.md)

