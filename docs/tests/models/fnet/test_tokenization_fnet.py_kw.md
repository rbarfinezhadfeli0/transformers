# Keywords: test_tokenization_fnet.py

**File**: `tests/models/fnet/test_tokenization_fnet.py`
**Keywords extracted**: 87

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...oslow from transformers.tokenization_utils import AddedToken  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `FNetTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class FNetTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `FNetTokenizer`

Occurrences: 5

Context: ...cense.  import unittest  from transformers import FNetTokenizer, FNetTokenizerFast from transformers.testing_util...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = FNetToken...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...etTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/fnet-base"    ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...dedToken  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/spiece.m...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `added_tokens`

Occurrences: 6

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `assert_batch_padded_input_match`

Occurrences: 8

Context: ...x_length",                 )                 self.assert_batch_padded_input_match(input_r, input_p, max_length, pad_token_id)      ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `assert_padded_input_match`

Occurrences: 11

Context: ...ength, padding="max_length")                 self.assert_padded_input_match(input_r, input_p, max_length, pad_token_id)      ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ..., 3050, 15, 17, 48, 25, 8256, 18, 1, 9])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `batch_encode_plus`

Occurrences: 14

Context: ...imple input                 input_r = tokenizer_r.batch_encode_plus(                     ["This is a simple input 1",...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...nce build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...2)          assert encoded_sentence == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...8256, 18, 1, 9])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..."▁test"])          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [13, 1, 4398, 25, 21, 1289])          to...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `cr_output`

Occurrences: 6

Context: ... this is a <special> token")                      cr_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `encode_plus`

Occurrences: 12

Context: ...imple input                 input_r = tokenizer_r.encode_plus(                     "This is a simple input", ma...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...tokenizer.encode("multi-sequence build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[4, 4616, 107, 163, 328, 14, 63,...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...               tokenizer_p = self.tokenizer_class.from_pretrained(                         pretrained_name, additio...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/fnet-base"     tokenizer_class = FNetTo...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...additional_special_tokens=added_tokens, **kwargs, from_slow=True                 )                 special_to...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(self, tokenizer):         input_text = "this is a...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 5

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow,...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...      token_id = 0          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...          self.assert_padded_input_match(input_r["input_ids"], input_p["input_ids"], max_length, pad_token_id...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `input_p`

Occurrences: 44

Context: ...max_length, padding="max_length")                 input_p = tokenizer_p.encode("This is a simple input", ma...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `input_r`

Occurrences: 54

Context: ...          # Encode - Simple input                 input_r = tokenizer_r.encode("This is a simple input", ma...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "this is a test"         output_text = "this is...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...:         tokenizer = FNetTokenizer(SAMPLE_VOCAB, keep_accents=True)          tokens = tokenizer.tokenize("This ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `max_length`

Occurrences: 67

Context: ...    # Overridden Tests     def test_padding(self, max_length=50):         if not self.test_slow_tokenizer:    ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `model_main_input_name`

Occurrences: 3

Context: ...x_length: int,         pad_token_id: int,         model_main_input_name: str = "input_ids",     ):         for i_r in inp...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google/fnet-base",             revision="34219a7...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r):         input_text = "this is a test"         output_text = "this is a test"         return input_text, out...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `p_output`

Occurrences: 6

Context: ...kwargs                     )                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `pad_token_id`

Occurrences: 23

Context: ...gs)                  self.assertEqual(tokenizer_p.pad_token_id, tokenizer_r.pad_token_id)                 pad_to...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `pretrained_name`

Occurrences: 12

Context: ...kens_initialization(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow, tooslow from transform...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow, tooslow from transformers.tokenization_uti...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...net-base"     tokenizer_class = FNetTokenizer     rust_tokenizer_class = FNetTokenizerFast     test_rust_tokenizer = Tru...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_fnet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...r = FNetTokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(s...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...e == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert encoded_pair == [tokenizer.cls_to...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `slow`

Occurrences: 7

Context: ...s_dir, require_sentencepiece, require_tokenizers, slow, tooslow from transformers.tokenization_utils imp...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `special_token_id`

Occurrences: 7

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_full_tokenizer(self):         tokenizer = FNetTokenizer(SAMPLE_V...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ..._id in cr_output)      # Overridden Tests     def test_padding(self, max_length=50):         if not self.test_sl...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...self.get_tokenizer().vocab_size, 30_000)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...     rust_tokenizer_class = FNetTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True     test_sen...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_save_pretrained`

Occurrences: 2

Context: ...t_p, max_length, pad_token_id)      @slow     def test_save_pretrained(self):         super().test_save_pretrained()    ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 2

Context: ...super().test_save_pretrained()      @slow     def test_save_slow_from_fast_and_reload_fast(self):         super().test_save_slow_from_fast_a...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True     test_sentencepiece_ignore_case = True ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...okenizer = True     test_sentencepiece = True     test_sentencepiece_ignore_case = True     test_seq2seq = False      @classmethod...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...           ".",             ],         )      def test_sequence_builders(self):         tokenizer = FNetTokenizer(SAMPLE_V...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 3

Context: ...al_token_id in r_output)                  if self.test_slow_tokenizer:                     tokenizer_p = self.tokenizer...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...t tokenizer from slow just takes too long     def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_special_tokens_initialization_from_slow`

Occurrences: 1

Context: ...cial_token_id in cr_output)      @tooslow     def test_special_tokens_initialization_from_slow(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ers.tokenization_utils import AddedToken  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...i_p, max_length, pad_token_id)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...elf.assertEqual(len(vocab_keys), 30_000)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...NetTokenizer, FNetTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ..., 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]], 'token_type_ids': [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...quire_tokenizers, slow, tooslow from transformers.tokenization_utils import AddedToken  from ...test_tokenization_comm...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...:     from_pretrained_id = "google/fnet-base"     tokenizer_class = FNetTokenizer     rust_tokenizer_class = FNetTo...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `tokenizer_p`

Occurrences: 20

Context: ... if self.test_slow_tokenizer:                     tokenizer_p = self.tokenizer_class.from_pretrained(          ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `tokenizer_r`

Occurrences: 38

Context: ...Token("<special>", lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `tokenizers_list`

Occurrences: 3

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import FNetTokenizer, FNetTokenizerFast from tran...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import FNetTokenizer, FNetTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...encepiece, require_tokenizers, slow, tooslow from transformers.tokenization_utils import AddedToken  from ...test_tokenization_comm...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import FNetTokenizer, FNetToke...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_fnet.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 30_000)      def test_rust_and_python_full_token...

[View in documentation](test_tokenization_fnet.py_docs.md)

