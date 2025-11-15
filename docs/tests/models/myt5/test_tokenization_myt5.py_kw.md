# Keywords: test_tokenization_myt5.py

**File**: `tests/models/myt5/test_tokenization_myt5.py`
**Keywords extracted**: 52

---

## Keyword Index

### `MyT5TokenizationTest`

Occurrences: 1

Context: ...he, we get OOM and worker(s) crashed. @slow class MyT5TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `MyT5Tokenizer`

Occurrences: 4

Context: ...inascii import unittest  from transformers import MyT5Tokenizer from transformers.testing_utils import slow  from...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `TestByteRewriter`

Occurrences: 1

Context: ...n bytes_to_hex(bytes(line, "utf-8"), sep)   class TestByteRewriter(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... "utf-8"), sep)   class TestByteRewriter(unittest.TestCase):     @classmethod     def setUpClass(cls) -> Non...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ort slow  from ...test_tokenization_common import TokenizerTesterMixin   def bytes_to_hex(bline: bytes, sep: str = " ") ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `binascii`

Occurrences: 2

Context: ...sions and # limitations under the License. import binascii import unittest  from transformers import MyT5Tok...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `bytes_to_hex`

Occurrences: 2

Context: ...nization_common import TokenizerTesterMixin   def bytes_to_hex(bline: bytes, sep: str = " ") -> str:     return ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...     self.assertListEqual(             [tokenizer.convert_ids_to_tokens(ids) for ids in tokenizer(in_batch)["input_ids"]]...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...256 + 3))          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens_range), indices_range)         self.assert...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...9f", "90", "</s>"]             string = tokenizer.convert_tokens_to_string(tokens)              self.assertIsInstance(string...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `decompose_rewriter`

Occurrences: 13

Context: ...e")      def test_simple_decompose(self):         decompose_rewriter = self.tokenizer.decompose_rewriter          # te...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...s) -> None:         cls.tokenizer = MyT5Tokenizer.from_pretrained("Tomlim/myt5-base")      def test_simple_decompos...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...okenizer     test_rust_tokenizer = False      def get_tokenizer(cls, **kwargs) -> MyT5Tokenizer:         return c...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_batch`

Occurrences: 2

Context: ...        tokenizer = self.get_tokenizer()          in_batch = ["Hello World", "Witaj świecie", "こんにちは世界"]    ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_hex`

Occurrences: 8

Context: ...orlD"         out_str = "hAello wAorldA"          in_hex = str_to_hex(in_str).split(" ")         out_hex =...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_jp_str`

Occurrences: 2

Context: ...kenizer.tokenize(in_pl_str), out_tokens)          in_jp_str = "こんにちは世界"         out_tokens = ["58", "80", "91...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_pl_str`

Occurrences: 2

Context: ...(tokenizer.tokenize(in_str), out_tokens)          in_pl_str = "Witaj świecie"         out_tokens = ["77", "41...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_str`

Occurrences: 8

Context: ...ompose_rewriter          # test rewriting         in_str = "Hello WorlD"         out_str = "hAello wAorldA...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_str_mixed`

Occurrences: 4

Context: ...er.tokenize(in_str_special), out_tokens)          in_str_mixed = "\x00Hello\x01 World\x02"         out_tokens = ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_str_not_special`

Occurrences: 2

Context: ...er.tokenize(in_str_special), out_tokens)          in_str_not_special = "<s>"         out_tokens = ["3c", "73", "3e"]  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `in_str_special`

Occurrences: 4

Context: ...        tokenizer = self.get_tokenizer()          in_str_special = "\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09"     ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `indices_range`

Occurrences: 3

Context: ..._range = [f"{x:02x}" for x in range(256)]         indices_range = list(range(3, 256 + 3))          self.assertLis...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ds_to_tokens(ids) for ids in tokenizer(in_batch)["input_ids"]], out_tokens         )      def test_special_by...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `out_hex`

Occurrences: 8

Context: ...   in_hex = str_to_hex(in_str).split(" ")         out_hex = str_to_hex(out_str).split(" ")          self.as...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `out_str`

Occurrences: 6

Context: ... rewriting         in_str = "Hello WorlD"         out_str = "hAello wAorldA"          in_hex = str_to_hex(i...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `out_tokens`

Occurrences: 18

Context: ...kenizer()          in_str = "Hello World"         out_tokens = ["52", "85", "91", "9f", "6f", "20", "52", "85"...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `rewrite_bytes`

Occurrences: 5

Context: ..." ")          self.assertEqual(decompose_rewriter.rewrite_bytes(in_hex), out_hex)      def test_simple_decompose_...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...iter(unittest.TestCase):     @classmethod     def setUpClass(cls) -> None:         cls.tokenizer = MyT5Tokeniz...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `slow`

Occurrences: 3

Context: ...5Tokenizer from transformers.testing_utils import slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `special_indices`

Occurrences: 3

Context: ...ecial_tokens = ["<pad>", "</s>", "<unk>"]         special_indices = [0, 1, 2]          self.assertListEqual(tokeniz...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `special_tokens`

Occurrences: 3

Context: ..._to_tokens(indices_range), tokens_range)          special_tokens = ["<pad>", "</s>", "<unk>"]         special_indi...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `str_to_hex`

Occurrences: 7

Context: ... str(binascii.hexlify(bline, sep), "utf-8")   def str_to_hex(line: str, sep: str = " ") -> str:     return byt...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_batch_tokenize`

Occurrences: 1

Context: ...kenizer.tokenize(in_jp_str), out_tokens)      def test_batch_tokenize(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_convert_tokens_to_string_format`

Occurrences: 1

Context: ..._pretokenized_inputs(self):         pass      def test_convert_tokens_to_string_format(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...zed as ids depend on whole input string")     def test_pretokenized_inputs(self):         pass      def test_convert_tokens_...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...estCase):     tokenizer_class = MyT5Tokenizer     test_rust_tokenizer = False      def get_tokenizer(cls, **kwargs) -> ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_simple_decompose`

Occurrences: 1

Context: ...izer.from_pretrained("Tomlim/myt5-base")      def test_simple_decompose(self):         decompose_rewriter = self.tokenize...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_simple_decompose_non_latin`

Occurrences: 1

Context: ...n_hex), reverse=True), out_hex         )      def test_simple_decompose_non_latin(self):         decompose_rewriter = self.tokenize...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_simple_decompose_reversible`

Occurrences: 1

Context: ...rewriter.rewrite_bytes(in_hex), out_hex)      def test_simple_decompose_reversible(self):         decompose_rewriter = self.tokenize...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_simple_tokenize`

Occurrences: 1

Context: ...      self.assertIsInstance(string, str)      def test_simple_tokenize(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_special_bytes`

Occurrences: 1

Context: ...tch)["input_ids"]], out_tokens         )      def test_special_bytes(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_special_tokens`

Occurrences: 1

Context: ...izer.tokenize(in_str_mixed), out_tokens)      def test_special_tokens(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_token_ids_conversion`

Occurrences: 1

Context: ...izer.tokenize(in_str_mixed), out_tokens)      def test_token_ids_conversion(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...m transformers.testing_utils import slow  from ...test_tokenization_common import TokenizerTesterMixin   def bytes_to_hex(bl...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `test_unrecognized_byte`

Occurrences: 1

Context: ...rewriter.rewrite_bytes(in_hex), out_hex)      def test_unrecognized_byte(self):         decompose_rewriter = self.tokenize...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ansformers import MyT5Tokenizer from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     tokenizer_class = MyT5Tokenizer     test_rust_tokenizer = False  ...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `tokens_range`

Occurrences: 3

Context: ...        tokenizer = self.get_tokenizer()          tokens_range = [f"{x:02x}" for x in range(256)]         indice...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...he License. import binascii import unittest  from transformers import MyT5Tokenizer from transformers.testing_ut...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...test  from transformers import MyT5Tokenizer from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_myt5.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...tations under the License. import binascii import unittest  from transformers import MyT5Tokenizer from tran...

[View in documentation](test_tokenization_myt5.py_docs.md)

