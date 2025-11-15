# Keywords: test_tokenization_rag.py

**File**: `tests/models/rag/test_tokenization_rag.py`
**Keywords extracted**: 66

---

## Keyword Index

### `BartConfig`

Occurrences: 2

Context: ...ransformers.models.bart.configuration_bart import BartConfig from transformers.models.bert.tokenization_bert i...

[View in documentation](test_tokenization_rag.py_docs.md)

### `BartTokenizer`

Occurrences: 3

Context: ...nittest import TestCase  from transformers import BartTokenizer, BartTokenizerFast, DPRQuestionEncoderTokenizer, ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `BartTokenizerFast`

Occurrences: 2

Context: ...TestCase  from transformers import BartTokenizer, BartTokenizerFast, DPRQuestionEncoderTokenizer, DPRQuestionEncoderT...

[View in documentation](test_tokenization_rag.py_docs.md)

### `DPRConfig`

Occurrences: 2

Context: ... transformers.models.dpr.configuration_dpr import DPRConfig from transformers.models.roberta.tokenization_rob...

[View in documentation](test_tokenization_rag.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_rag.py_docs.md)

### `RagConfig`

Occurrences: 2

Context: ... transformers.models.rag.configuration_rag import RagConfig     from transformers.models.rag.tokenization_rag...

[View in documentation](test_tokenization_rag.py_docs.md)

### `RagTokenizer`

Occurrences: 5

Context: ...m transformers.models.rag.tokenization_rag import RagTokenizer   @require_faiss @require_torch class RagTokenize...

[View in documentation](test_tokenization_rag.py_docs.md)

### `RagTokenizerTest`

Occurrences: 1

Context: ...agTokenizer   @require_faiss @require_torch class RagTokenizerTest(TestCase):     def setUp(self):         self.tmpd...

[View in documentation](test_tokenization_rag.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...mport shutil import tempfile from unittest import TestCase  from transformers import BartTokenizer, BartToke...

[View in documentation](test_tokenization_rag.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES from transformers.models...

[View in documentation](test_tokenization_rag.py_docs.md)

### `bart_tokenizer`

Occurrences: 2

Context: ...t_tokenizer_path = os.path.join(self.tmpdirname, "bart_tokenizer")         os.makedirs(bart_tokenizer_path, exist_...

[View in documentation](test_tokenization_rag.py_docs.md)

### `bart_tokenizer_path`

Occurrences: 4

Context: ...cial_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_path = os.path.join(self.tmpdirname, "bart_tokenizer")...

[View in documentation](test_tokenization_rag.py_docs.md)

### `configuration_bart`

Occurrences: 1

Context: ...ncoderTokenizerFast from transformers.models.bart.configuration_bart import BartConfig from transformers.models.bert.t...

[View in documentation](test_tokenization_rag.py_docs.md)

### `configuration_dpr`

Occurrences: 1

Context: ...PR_VOCAB_FILES_NAMES from transformers.models.dpr.configuration_dpr import DPRConfig from transformers.models.roberta...

[View in documentation](test_tokenization_rag.py_docs.md)

### `configuration_rag`

Occurrences: 1

Context: ...iss_available():     from transformers.models.rag.configuration_rag import RagConfig     from transformers.models.rag...

[View in documentation](test_tokenization_rag.py_docs.md)

### `dpr_tokenizer`

Occurrences: 2

Context: ...r_tokenizer_path = os.path.join(self.tmpdirname, "dpr_tokenizer")         os.makedirs(dpr_tokenizer_path, exist_o...

[View in documentation](test_tokenization_rag.py_docs.md)

### `dpr_tokenizer_path`

Occurrences: 3

Context: ...   "low",             "lowest",         ]         dpr_tokenizer_path = os.path.join(self.tmpdirname, "dpr_tokenizer") ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...kenizer")         os.makedirs(dpr_tokenizer_path, exist_ok=True)         self.vocab_file = os.path.join(dpr_...

[View in documentation](test_tokenization_rag.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...nizer:         return DPRQuestionEncoderTokenizer.from_pretrained(os.path.join(self.tmpdirname, "dpr_tokenizer"))  ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `get_bart_tokenizer`

Occurrences: 2

Context: ....join(self.tmpdirname, "dpr_tokenizer"))      def get_bart_tokenizer(self) -> BartTokenizer:         return BartTokeni...

[View in documentation](test_tokenization_rag.py_docs.md)

### `get_dpr_tokenizer`

Occurrences: 2

Context: ...             fp.write("\n".join(merges))      def get_dpr_tokenizer(self) -> DPRQuestionEncoderTokenizer:         ret...

[View in documentation](test_tokenization_rag.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...lf.assertEqual(new_rag_tokenizer.question_encoder.get_vocab(), rag_tokenizer.question_encoder.get_vocab())   ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ... of manchester united stadium",         ]         input_dict = tokenizer(input_strings)         self.assertIsN...

[View in documentation](test_tokenization_rag.py_docs.md)

### `input_strings`

Occurrences: 4

Context: ....from_pretrained("facebook/rag-token-nq")         input_strings = [             "who got the first nobel prize in...

[View in documentation](test_tokenization_rag.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...equire_torch, slow from transformers.utils import is_datasets_available, is_faiss_available, is_torch_available   if is_t...

[View in documentation](test_tokenization_rag.py_docs.md)

### `is_faiss_available`

Occurrences: 2

Context: ... transformers.utils import is_datasets_available, is_faiss_available, is_torch_available   if is_torch_available() and...

[View in documentation](test_tokenization_rag.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...import is_datasets_available, is_faiss_available, is_torch_available   if is_torch_available() and is_datasets_availab...

[View in documentation](test_tokenization_rag.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile from unit...

[View in documentation](test_tokenization_rag.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ART_VOCAB_FILES_NAMES["vocab_file"])         self.merges_file = os.path.join(bart_tokenizer_path, BART_VOCAB_FI...

[View in documentation](test_tokenization_rag.py_docs.md)

### `new_rag_tokenizer`

Occurrences: 5

Context: ...  rag_tokenizer.save_pretrained(save_dir)         new_rag_tokenizer = RagTokenizer.from_pretrained(save_dir, config=r...

[View in documentation](test_tokenization_rag.py_docs.md)

### `question_encoder`

Occurrences: 5

Context: ..., "rag_tokenizer")         rag_config = RagConfig(question_encoder=DPRConfig().to_dict(), generator=BartConfig().to_...

[View in documentation](test_tokenization_rag.py_docs.md)

### `rag_config`

Occurrences: 3

Context: ...th.join(self.tmpdirname, "rag_tokenizer")         rag_config = RagConfig(question_encoder=DPRConfig().to_dict(...

[View in documentation](test_tokenization_rag.py_docs.md)

### `rag_tokenizer`

Occurrences: 5

Context: ...        save_dir = os.path.join(self.tmpdirname, "rag_tokenizer")         rag_config = RagConfig(question_encoder...

[View in documentation](test_tokenization_rag.py_docs.md)

### `require_faiss`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_faiss, require_tokenizers, require_torch, slow from tra...

[View in documentation](test_tokenization_rag.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ... transformers.testing_utils import require_faiss, require_tokenizers, require_torch, slow from transformers.utils impo...

[View in documentation](test_tokenization_rag.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...g_utils import require_faiss, require_tokenizers, require_torch, slow from transformers.utils import is_datasets_...

[View in documentation](test_tokenization_rag.py_docs.md)

### `retrieval_vector_size`

Occurrences: 1

Context: ...self.tmpdirname = tempfile.mkdtemp()         self.retrieval_vector_size = 8          # DPR tok         vocab_tokens = [  ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ..._load_pretrained_with_saved_config(self):         save_dir = os.path.join(self.tmpdirname, "rag_tokenizer") ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...tor=self.get_bart_tokenizer())         rag_config.save_pretrained(save_dir)         rag_tokenizer.save_pretrained(s...

[View in documentation](test_tokenization_rag.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e_torch class RagTokenizerTest(TestCase):     def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_tokenization_rag.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile from unittest import TestCase  fr...

[View in documentation](test_tokenization_rag.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...\u0120l o", "\u0120lo w", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_...

[View in documentation](test_tokenization_rag.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...join(self.tmpdirname, "bart_tokenizer"))      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import json import os import shutil import tempfile from unittest import TestCase  from transformers ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `test_pretrained_sequence_nq_tokenizer`

Occurrences: 1

Context: ...lf.assertIsNotNone(input_dict)      @slow     def test_pretrained_sequence_nq_tokenizer(self):         tokenizer = RagTokenizer.from_pret...

[View in documentation](test_tokenization_rag.py_docs.md)

### `test_pretrained_token_nq_tokenizer`

Occurrences: 1

Context: ...kenizer.generator.get_vocab())      @slow     def test_pretrained_token_nq_tokenizer(self):         tokenizer = RagTokenizer.from_pret...

[View in documentation](test_tokenization_rag.py_docs.md)

### `test_save_load_pretrained_with_saved_config`

Occurrences: 1

Context: ...self.tmpdirname)      @require_tokenizers     def test_save_load_pretrained_with_saved_config(self):         save_dir = os.path.join(self.tmpdi...

[View in documentation](test_tokenization_rag.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...NAMES as BART_VOCAB_FILES_NAMES from transformers.testing_utils import require_faiss, require_tokenizers, require...

[View in documentation](test_tokenization_rag.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...g_config = RagConfig(question_encoder=DPRConfig().to_dict(), generator=BartConfig().to_dict())         rag_...

[View in documentation](test_tokenization_rag.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...t import BartConfig from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES...

[View in documentation](test_tokenization_rag.py_docs.md)

### `tokenization_rag`

Occurrences: 1

Context: ...import RagConfig     from transformers.models.rag.tokenization_rag import RagTokenizer   @require_faiss @require_tor...

[View in documentation](test_tokenization_rag.py_docs.md)

### `tokenization_roberta`

Occurrences: 1

Context: ...import DPRConfig from transformers.models.roberta.tokenization_roberta import VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAME...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...port tempfile from unittest import TestCase  from transformers import BartTokenizer, BartTokenizerFast, DPRQuest...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.models.bart.configuration_bart`

Occurrences: 1

Context: ...erTokenizer, DPRQuestionEncoderTokenizerFast from transformers.models.bart.configuration_bart import BartConfig from transformers.models.bert.t...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...ls.bart.configuration_bart import BartConfig from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.models.dpr.configuration_dpr`

Occurrences: 1

Context: ...t VOCAB_FILES_NAMES as DPR_VOCAB_FILES_NAMES from transformers.models.dpr.configuration_dpr import DPRConfig from transformers.models.roberta...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.models.rag.configuration_rag`

Occurrences: 1

Context: ...ts_available() and is_faiss_available():     from transformers.models.rag.configuration_rag import RagConfig     from transformers.models.rag...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.models.rag.tokenization_rag`

Occurrences: 1

Context: ...s.rag.configuration_rag import RagConfig     from transformers.models.rag.tokenization_rag import RagTokenizer   @require_faiss @require_tor...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.models.roberta.tokenization_roberta`

Occurrences: 1

Context: ...odels.dpr.configuration_dpr import DPRConfig from transformers.models.roberta.tokenization_roberta import VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAME...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... VOCAB_FILES_NAMES as BART_VOCAB_FILES_NAMES from transformers.testing_utils import require_faiss, require_tokenizers, require...

[View in documentation](test_tokenization_rag.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...iss, require_tokenizers, require_torch, slow from transformers.utils import is_datasets_available, is_faiss_available,...

[View in documentation](test_tokenization_rag.py_docs.md)

### `unittest`

Occurrences: 1

Context: ...json import os import shutil import tempfile from unittest import TestCase  from transformers import BartTok...

[View in documentation](test_tokenization_rag.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          bart_tokenizer_path = os.path...

[View in documentation](test_tokenization_rag.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...s(dpr_tokenizer_path, exist_ok=True)         self.vocab_file = os.path.join(dpr_tokenizer_path, DPR_VOCAB_FILE...

[View in documentation](test_tokenization_rag.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...rieval_vector_size = 8          # DPR tok         vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_rag.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...h open(self.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_rag.py_docs.md)

