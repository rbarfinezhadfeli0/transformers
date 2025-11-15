# Keywords: test_tokenization_marian.py

**File**: `tests/models/marian/test_tokenization_marian.py`
**Keywords extracted**: 75

---

## Keyword Index

### `BatchEncoding`

Occurrences: 4

Context: ... shutil import copyfile  from transformers import BatchEncoding, MarianTokenizer from transformers.testing_utils ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `MarianTokenizationTest`

Occurrences: 1

Context: ... = "Helsinki-NLP/"   @require_sentencepiece class MarianTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_marian.py_docs.md)

### `MarianTokenizer`

Occurrences: 9

Context: ...copyfile  from transformers import BatchEncoding, MarianTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_marian.py_docs.md)

### `Path`

Occurrences: 3

Context: ...port tempfile import unittest from pathlib import Path from shutil import copyfile  from transformers im...

[View in documentation](test_tokenization_marian.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...anTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "Helsinki-NLP/opus-mt-...

[View in documentation](test_tokenization_marian.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ave_json  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_SP = get_tests_dir("fixtures/test_senten...

[View in documentation](test_tokenization_marian.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 6

Context: ...sformers.models.marian.tokenization_marian import VOCAB_FILES_NAMES, save_json  from ...test_tokenization_common impo...

[View in documentation](test_tokenization_marian.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...100, 58100, 58100, 58100, 58100, 58100, 58100]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `batch_smaller`

Occurrences: 3

Context: ...self):         tok = self.get_tokenizer()         batch_smaller = tok(["I am a tiny frog", "I am a small frog"], ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `copyfile`

Occurrences: 3

Context: ...ttest from pathlib import Path from shutil import copyfile  from transformers import BatchEncoding, MarianTo...

[View in documentation](test_tokenization_marian.py_docs.md)

### `decode_kwargs`

Occurrences: 1

Context: ...263da11e68e50938f97e10cd57820bd504c",             decode_kwargs={"use_source_tokenizer": True},         )      de...

[View in documentation](test_tokenization_marian.py_docs.md)

### `en_de_tokenizer`

Occurrences: 3

Context: ...f test_tokenizer_equivalence_en_de(self):         en_de_tokenizer = MarianTokenizer.from_pretrained(f"{ORG_NAME}opu...

[View in documentation](test_tokenization_marian.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[43495, 462, 20, 42164, 1369, 52...

[View in documentation](test_tokenization_marian.py_docs.md)

### `expected_src_ids`

Occurrences: 2

Context: ..."         target_text = "This is a test"          expected_src_ids = [76, 7, 2047, 2]         expected_target_ids = ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `expected_target_ids`

Occurrences: 2

Context: ...      expected_src_ids = [76, 7, 2047, 2]         expected_target_ids = [69, 12, 11, 940, 2]          src_ids = tokeniz...

[View in documentation](test_tokenization_marian.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...arget_spm"])          tokenizer = MarianTokenizer.from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained...

[View in documentation](test_tokenization_marian.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "Helsinki-NLP/opus-mt-en-de"     tokenizer_clas...

[View in documentation](test_tokenization_marian.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         return (             "T...

[View in documentation](test_tokenization_marian.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...nTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, slow from transformers.ut...

[View in documentation](test_tokenization_marian.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> MarianTok...

[View in documentation](test_tokenization_marian.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_marian.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ..., 0]         self.assertListEqual(expected, batch.input_ids[0])          save_dir = tempfile.mkdtemp()       ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...entencepiece, slow from transformers.utils import is_sentencepiece_available   if is_sentencepiece_available():     from trans...

[View in documentation](test_tokenization_marian.py_docs.md)

### `mock_tokenizer_config`

Occurrences: 2

Context: ...t_tests_dir("fixtures/test_sentencepiece.model")  mock_tokenizer_config = {"target_lang": "fi", "source_lang": "en"} zh_c...

[View in documentation](test_tokenization_marian.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="Helsinki-NLP/opus-mt-en-de",             revisio...

[View in documentation](test_tokenization_marian.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...ids = tokenizer(source_text)["input_ids"]         output_text = tokenizer.decode(ids, skip_special_tokens=True)...

[View in documentation](test_tokenization_marian.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...he License.  import tempfile import unittest from pathlib import Path from shutil import copyfile  from tra...

[View in documentation](test_tokenization_marian.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...ame)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> MarianTokenizer:         pretr...

[View in documentation](test_tokenization_marian.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, slow from transformers.utils import is_sentencep...

[View in documentation](test_tokenization_marian.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   batch = en_de_tokenizer(["I am a small frog"], return_tensors=None)         self.assertIsInstance(batch, BatchE...

[View in documentation](test_tokenization_marian.py_docs.md)

### `save_dir`

Occurrences: 10

Context: ...ens = dict(zip(vocab, range(len(vocab))))         save_dir = Path(cls.tmpdirname)         save_json(vocab_to...

[View in documentation](test_tokenization_marian.py_docs.md)

### `save_json`

Occurrences: 3

Context: ...ian.tokenization_marian import VOCAB_FILES_NAMES, save_json  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_marian.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_tokenization_marian.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_marian.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ile import unittest from pathlib import Path from shutil import copyfile  from transformers import BatchEn...

[View in documentation](test_tokenization_marian.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...)          decoded = tokenizer.decode(target_ids, skip_special_tokens=True)         self.assertEqual(decoded, target_te...

[View in documentation](test_tokenization_marian.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ...)  mock_tokenizer_config = {"target_lang": "fi", "source_lang": "en"} zh_code = ">>zh<<" ORG_NAME = "Helsinki-N...

[View in documentation](test_tokenization_marian.py_docs.md)

### `source_spm`

Occurrences: 2

Context: ..."])         if not (save_dir / VOCAB_FILES_NAMES["source_spm"]).exists():             copyfile(SAMPLE_SP, save...

[View in documentation](test_tokenization_marian.py_docs.md)

### `source_text`

Occurrences: 5

Context: ...nternal-testing/test-marian-two-vocabs")          source_text = "Tämä on testi"         target_text = "This is ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `src_ids`

Occurrences: 2

Context: ...pected_target_ids = [69, 12, 11, 940, 2]          src_ids = tokenizer(source_text).input_ids         self.a...

[View in documentation](test_tokenization_marian.py_docs.md)

### `target_ids`

Occurrences: 3

Context: ...sertListEqual(src_ids, expected_src_ids)          target_ids = tokenizer(text_target=target_text).input_ids   ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ..._sentencepiece.model")  mock_tokenizer_config = {"target_lang": "fi", "source_lang": "en"} zh_code = ">>zh<<" O...

[View in documentation](test_tokenization_marian.py_docs.md)

### `target_spm`

Occurrences: 1

Context: ...copyfile(SAMPLE_SP, save_dir / VOCAB_FILES_NAMES["target_spm"])          tokenizer = MarianTokenizer.from_pret...

[View in documentation](test_tokenization_marian.py_docs.md)

### `target_text`

Occurrences: 3

Context: ...")          source_text = "Tämä on testi"         target_text = "This is a test"          expected_src_ids = [7...

[View in documentation](test_tokenization_marian.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest from pathlib import Path from shu...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...             "This is a test",         )      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_outputs_can_be_shorter`

Occurrences: 1

Context: ...rtEqual(batch.input_ids.shape, (2, 512))      def test_outputs_can_be_shorter(self):         tok = self.get_tokenizer()        ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_outputs_not_longer_than_maxlen`

Occurrences: 1

Context: ...arianTokenizer.from_pretrained(save_dir)      def test_outputs_not_longer_than_maxlen(self):         tok = self.get_tokenizer()        ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...-en-de"     tokenizer_class = MarianTokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @class...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...TesterMixin   SAMPLE_SP = get_tests_dir("fixtures/test_sentencepiece.model")  mock_tokenizer_config = {"target_lang": ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...rian import VOCAB_FILES_NAMES, save_json  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_SP = get_tes...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...  self.assertEqual(decoded, target_text)      def test_tokenizer_decode(self):         tokenizer = MarianTokenizer.from_p...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_tokenizer_equivalence_en_de`

Occurrences: 1

Context: ...qual(self.get_tokenizer().vocab_size, 9)      def test_tokenizer_equivalence_en_de(self):         en_de_tokenizer = MarianTokenizer....

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ller.input_ids.shape, (2, 10))      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_tokenizer_integration_separate_vocabs`

Occurrences: 1

Context: ..."use_source_tokenizer": True},         )      def test_tokenizer_integration_separate_vocabs(self):         tokenizer = MarianTokenizer.from_p...

[View in documentation](test_tokenization_marian.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...    self.assertEqual(len(vocab_keys), 9)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_marian.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... BatchEncoding, MarianTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, slow...

[View in documentation](test_tokenization_marian.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...expected_src_ids)          target_ids = tokenizer(text_target=target_text).input_ids         self.assertListEqu...

[View in documentation](test_tokenization_marian.py_docs.md)

### `token_id`

Occurrences: 3

Context: ..._id_to_token``."""         token = "</s>"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_marian.py_docs.md)

### `tokenization_marian`

Occurrences: 1

Context: ..._available():     from transformers.models.marian.tokenization_marian import VOCAB_FILES_NAMES, save_json  from ...test...

[View in documentation](test_tokenization_marian.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ..._pretrained_id = "Helsinki-NLP/opus-mt-en-de"     tokenizer_class = MarianTokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_marian.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...k_tokenizer_config, save_dir / VOCAB_FILES_NAMES["tokenizer_config_file"])         if not (save_dir / VOCAB_FILES_NAMES["...

[View in documentation](test_tokenization_marian.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ... 0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip         self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_marian.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...lib import Path from shutil import copyfile  from transformers import BatchEncoding, MarianTokenizer from transf...

[View in documentation](test_tokenization_marian.py_docs.md)

### `transformers.models.marian.tokenization_marian`

Occurrences: 1

Context: ...lable   if is_sentencepiece_available():     from transformers.models.marian.tokenization_marian import VOCAB_FILES_NAMES, save_json  from ...test...

[View in documentation](test_tokenization_marian.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import BatchEncoding, MarianTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, slow...

[View in documentation](test_tokenization_marian.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...t get_tests_dir, require_sentencepiece, slow from transformers.utils import is_sentencepiece_available   if is_sentenc...

[View in documentation](test_tokenization_marian.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ations under the License.  import tempfile import unittest from pathlib import Path from shutil import copyf...

[View in documentation](test_tokenization_marian.py_docs.md)

### `use_source_tokenizer`

Occurrences: 1

Context: ...f97e10cd57820bd504c",             decode_kwargs={"use_source_tokenizer": True},         )      def test_tokenizer_integr...

[View in documentation](test_tokenization_marian.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_marian.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 9)      def test_tokenizer_equivalence_en_de(sel...

[View in documentation](test_tokenization_marian.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...s", "▁a", "▁t", "est", "\u0120", "<pad>"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         sav...

[View in documentation](test_tokenization_marian.py_docs.md)

### `zh_code`

Occurrences: 1

Context: ...nfig = {"target_lang": "fi", "source_lang": "en"} zh_code = ">>zh<<" ORG_NAME = "Helsinki-NLP/"   @require_...

[View in documentation](test_tokenization_marian.py_docs.md)

