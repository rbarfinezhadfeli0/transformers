# Keywords: test_tokenization_utils.py

**File**: `tests/utils/test_tokenization_utils.py`
**Keywords extracted**: 92

---

## Keyword Index

### `AlbertTokenizer`

Occurrences: 2

Context: ...d import http_get  from transformers import (     AlbertTokenizer,     AutoTokenizer,     BertTokenizer,     BertTo...

[View in documentation](test_tokenization_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...om transformers import (     AlbertTokenizer,     AutoTokenizer,     BertTokenizer,     BertTokenizerFast,     GP...

[View in documentation](test_tokenization_utils.py_docs.md)

### `BertTokenizer`

Occurrences: 14

Context: ...ort (     AlbertTokenizer,     AutoTokenizer,     BertTokenizer,     BertTokenizerFast,     GPT2TokenizerFast,   ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `BertTokenizerFast`

Occurrences: 2

Context: ...enizer,     AutoTokenizer,     BertTokenizer,     BertTokenizerFast,     GPT2TokenizerFast,     is_tokenizers_availab...

[View in documentation](test_tokenization_utils.py_docs.md)

### `CustomTokenizer`

Occurrences: 7

Context: ...s"))  from test_module.custom_tokenization import CustomTokenizer  # noqa E402   if is_tokenizers_available():     ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `CustomTokenizerFast`

Occurrences: 4

Context: ... from test_module.custom_tokenization_fast import CustomTokenizerFast   class TokenizerUtilTester(unittest.TestCase):  ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `ExtensionsTrie`

Occurrences: 5

Context: ...izers from transformers.tokenization_utils import ExtensionsTrie, Trie   sys.path.append(str(Path(__file__).parent...

[View in documentation](test_tokenization_utils.py_docs.md)

### `ExtensionsTrieTest`

Occurrences: 1

Context: ...     self.assertEqual(parts, ["AB", "C"])   class ExtensionsTrieTest(unittest.TestCase):     def test_extensions(self)...

[View in documentation](test_tokenization_utils.py_docs.md)

### `FakeConfig`

Occurrences: 2

Context: ...ce check because the new_model.config is from the FakeConfig class of a dynamic module             self.assert...

[View in documentation](test_tokenization_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_tokenization_utils.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...n v5         try:             tmp_file = tempfile.NamedTemporaryFile(delete=False).name             with open(tmp_file...

[View in documentation](test_tokenization_utils.py_docs.md)

### `Path`

Occurrences: 2

Context: ... import unittest.mock as mock from pathlib import Path  import httpx from huggingface_hub.file_download ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TOKEN`

Occurrences: 3

Context: ...ailable, ) from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, require_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 7

Context: ...lf._token) as tmp_repo:             with tempfile.TemporaryDirectory() as tmp_dir:                 vocab_file = os.pat...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 9

Context: ..., ) from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, require_tokenizers from transfo...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...okenizerFast   class TokenizerUtilTester(unittest.TestCase):     def test_cached_files_are_used_when_interne...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TokenizerPushToHubTester`

Occurrences: 1

Context: ...remove("tokenizer.json")   @is_staging_test class TokenizerPushToHubTester(unittest.TestCase):     vocab_tokens = ["[UNK]", ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TokenizerUtilTester`

Occurrences: 1

Context: ...enization_fast import CustomTokenizerFast   class TokenizerUtilTester(unittest.TestCase):     def test_cached_files_are...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TrieTest`

Occurrences: 1

Context: ...er.__class__.__name__, "CustomTokenizer")   class TrieTest(unittest.TestCase):     def test_trie(self):     ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `assert_called`

Occurrences: 2

Context: ... call the fake head request             mock_head.assert_called()      @require_tokenizers     def test_cached_fi...

[View in documentation](test_tokenization_utils.py_docs.md)

### `bert_tokenizer`

Occurrences: 2

Context: ...n" for x in self.vocab_tokens]))                  bert_tokenizer = BertTokenizerFast.from_pretrained(tmp_dir)     ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `chat_template`

Occurrences: 6

Context: ...= BertTokenizer(vocab_file)             tokenizer.chat_template = "test template"             with TemporaryHubRe...

[View in documentation](test_tokenization_utils.py_docs.md)

### `custom_tokenization`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_tokenization import CustomTokenizer  # noqa E402   if is_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `custom_tokenization_fast`

Occurrences: 1

Context: ...f is_tokenizers_available():     from test_module.custom_tokenization_fast import CustomTokenizerFast   class TokenizerUtilT...

[View in documentation](test_tokenization_utils.py_docs.md)

### `cut_text`

Occurrences: 1

Context: ...parts.         trie = Trie()         parts = trie.cut_text("ABC", [0, 0, 2, 1, 2, 3])         self.assertEqu...

[View in documentation](test_tokenization_utils.py_docs.md)

### `file_download`

Occurrences: 1

Context: ...ib import Path  import httpx from huggingface_hub.file_download import http_get  from transformers import (     A...

[View in documentation](test_tokenization_utils.py_docs.md)

### `from_pretrained`

Occurrences: 17

Context: ...sure it's in the cache.         _ = BertTokenizer.from_pretrained("hf-internal-testing/tiny-random-bert")          ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `http_get`

Occurrences: 3

Context: ...t httpx from huggingface_hub.file_download import http_get  from transformers import (     AlbertTokenizer, ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `httpx`

Occurrences: 5

Context: ...est.mock as mock from pathlib import Path  import httpx from huggingface_hub.file_download import http_ge...

[View in documentation](test_tokenization_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... mock from pathlib import Path  import httpx from huggingface_hub.file_download import http_get  from transformers ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `huggingface_hub.file_download`

Occurrences: 1

Context: ... mock from pathlib import Path  import httpx from huggingface_hub.file_download import http_get  from transformers import (     A...

[View in documentation](test_tokenization_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...ers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, require_tokenizers from transformers.tokenizatio...

[View in documentation](test_tokenization_utils.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...    BertTokenizerFast,     GPT2TokenizerFast,     is_tokenizers_available, ) from transformers.testing_utils import TOKEN, ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `mock_head`

Occurrences: 4

Context: ...x.Client.request", return_value=response_mock) as mock_head:             _ = BertTokenizer.from_pretrained("h...

[View in documentation](test_tokenization_utils.py_docs.md)

### `new_model`

Occurrences: 3

Context: ...     # Can't make an isinstance check because the new_model.config is from the CustomTokenizer class of a dyn...

[View in documentation](test_tokenization_utils.py_docs.md)

### `new_tokenizer`

Occurrences: 8

Context: ...(tmp_repo.repo_id, token=self._token)             new_tokenizer = BertTokenizer.from_pretrained(tmp_repo.repo_id)...

[View in documentation](test_tokenization_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import unittest import unittest.mock as mock from pathlib import Path  import httpx from huggingface_hub.fi...

[View in documentation](test_tokenization_utils.py_docs.md)

### `push_to_hub`

Occurrences: 8

Context: ... BertTokenizer(vocab_file)              tokenizer.push_to_hub(tmp_repo.repo_id, token=self._token)             ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `raise_for_status`

Occurrences: 2

Context: ... response_mock.headers = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 3

Context: ...._token) as tmp_repo:             CustomTokenizer.register_for_auto_class()             with tempfile.TemporaryDirectory() ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `reloaded_tokenizer`

Occurrences: 4

Context: ...en=self._token, push_to_hub=True)                 reloaded_tokenizer = BertTokenizer.from_pretrained(tmp_repo.repo_id)...

[View in documentation](test_tokenization_utils.py_docs.md)

### `repo_id`

Occurrences: 19

Context: ...file)              tokenizer.push_to_hub(tmp_repo.repo_id, token=self._token)             new_tokenizer = B...

[View in documentation](test_tokenization_utils.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ... import TOKEN, TemporaryHubRepo, is_staging_test, require_tokenizers from transformers.tokenization_utils import Exten...

[View in documentation](test_tokenization_utils.py_docs.md)

### `response_mock`

Occurrences: 12

Context: ... HTTP head request to emulate server down         response_mock = mock.Mock()         response_mock.status_code =...

[View in documentation](test_tokenization_utils.py_docs.md)

### `return_value`

Occurrences: 4

Context: ...=mock.Mock()         )         response_mock.json.return_value = {}          # Download this model to make sure ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `save_pretrained`

Occurrences: 7

Context: ...lf._token) as tmp_repo:                 tokenizer.save_pretrained(tmp_repo.repo_id, token=self._token, push_to_hub=...

[View in documentation](test_tokenization_utils.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...[MASK]", "bla", "blou"]      @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_tokenization_utils.py_docs.md)

### `side_effect`

Occurrences: 2

Context: ...aders = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             "failed", re...

[View in documentation](test_tokenization_utils.py_docs.md)

### `status_code`

Occurrences: 2

Context: ...response_mock = mock.Mock()         response_mock.status_code = 500         response_mock.headers = {}         ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tempfile`

Occurrences: 9

Context: ...s under the License.  import os import sys import tempfile import unittest import unittest.mock as mock from...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_cached_files_are_used_when_internet_is_down`

Occurrences: 1

Context: ...s TokenizerUtilTester(unittest.TestCase):     def test_cached_files_are_used_when_internet_is_down(self):         # A mock response for an HTTP head...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_cached_files_are_used_when_internet_is_down_missing_files`

Occurrences: 1

Context: ....assert_called()      @require_tokenizers     def test_cached_files_are_used_when_internet_is_down_missing_files(self):         # A mock response for an HTTP head...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_cut_text_hardening`

Occurrences: 1

Context: ...tEqual(trie.split("ABCD"), ["ABC", "D"])      def test_cut_text_hardening(self):         # Even if the offsets are wrong, w...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_empty_prefix`

Occurrences: 1

Context: ...l(trie.extensions("helium"), ["helium"])      def test_empty_prefix(self):         trie = ExtensionsTrie()         # ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_extensions`

Occurrences: 1

Context: ...ss ExtensionsTrieTest(unittest.TestCase):     def test_extensions(self):         # Test searching by prefix        ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_legacy_load_from_one_file`

Occurrences: 1

Context: ...st             mock_head.assert_called()      def test_legacy_load_from_one_file(self):         # This test is for deprecated beha...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_module`

Occurrences: 2

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_tokenization import CustomTokenizer  # noq...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_module.custom_tokenization`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_tokenization import CustomTokenizer  # noqa E402   if is_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_module.custom_tokenization_fast`

Occurrences: 1

Context: ...oqa E402   if is_tokenizers_available():     from test_module.custom_tokenization_fast import CustomTokenizerFast   class TokenizerUtilT...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_no_extension_match`

Occurrences: 1

Context: ...l(trie.extensions(""), ["hello", "bye"])      def test_no_extension_match(self):         trie = ExtensionsTrie()         # ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub_chat_templates`

Occurrences: 1

Context: ...al(new_tokenizer.vocab, tokenizer.vocab)      def test_push_to_hub_chat_templates(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub_dynamic_tokenizer`

Occurrences: 1

Context: ...tokenizer.vocab)      @require_tokenizers     def test_push_to_hub_dynamic_tokenizer(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub_dynamic_tokenizer_with_both_slow_and_fast_classes`

Occurrences: 1

Context: ...ustomTokenizer")      @require_tokenizers     def test_push_to_hub_dynamic_tokenizer_with_both_slow_and_fast_classes(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...al(new_tokenizer.vocab, tokenizer.vocab)      def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...al(new_tokenizer.vocab, tokenizer.vocab)      def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...plate, reloaded_tokenizer.chat_template)      def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie`

Occurrences: 1

Context: ...er")   class TrieTest(unittest.TestCase):     def test_trie(self):         trie = Trie()         trie.add("He...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie_final`

Occurrences: 1

Context: ...ertEqual(trie.split("BCA"), ["BC", "A"])      def test_trie_final(self):         trie = Trie()         trie.add("TO...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie_single`

Occurrences: 1

Context: ..."[CLS]", " This is a ", "extra_id_100"])      def test_trie_single(self):         trie = Trie()         trie.add("A"...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie_skip`

Occurrences: 1

Context: ...ertEqual(trie.split("ABC"), ["AB", "C"])      def test_trie_skip(self):         trie = Trie()         trie.add("AB...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie_split`

Occurrences: 1

Context: ..."": 1, " ": {"友": {"達": {"": 1}}}}}}}}})      def test_trie_split(self):         trie = Trie()         self.assertE...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie_subtokens`

Occurrences: 1

Context: ...This is something ", "[SPECIAL_TOKEN]"])      def test_trie_subtokens(self):         trie = Trie()         trie.add("A"...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_trie_suffix_tokens`

Occurrences: 1

Context: ...This is something ", "[SPECIAL_TOKEN]"])      def test_trie_suffix_tokens(self):         trie = Trie()         trie.add("AB...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_update_value`

Occurrences: 1

Context: ...        self.assertEqual(len(values), 0)      def test_update_value(self):         trie = ExtensionsTrie()         # ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...     is_tokenizers_available, ) from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tmp_dir`

Occurrences: 19

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 vocab_file = os.path.join(tmp_di...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tmp_file`

Occurrences: 4

Context: ...and can be removed in v5         try:             tmp_file = tempfile.NamedTemporaryFile(delete=False).name ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tmp_repo`

Occurrences: 25

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             with tempfile.TemporaryDirectory() a...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...taging_test, require_tokenizers from transformers.tokenization_utils import ExtensionsTrie, Trie   sys.path.append(str...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ggingface_hub.file_download import http_get  from transformers import (     AlbertTokenizer,     AutoTokenizer, ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenizerFast,     is_tokenizers_available, ) from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...HubRepo, is_staging_test, require_tokenizers from transformers.tokenization_utils import ExtensionsTrie, Trie   sys.path.append(str...

[View in documentation](test_tokenization_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...= AutoTokenizer.from_pretrained(tmp_repo.repo_id, trust_remote_code=True)             # Can't make an isinstance chec...

[View in documentation](test_tokenization_utils.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...nse.  import os import sys import tempfile import unittest import unittest.mock as mock from pathlib import ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import sys import tempfile import unittest import unittest.mock as mock from pathlib import Path  import httpx fr...

[View in documentation](test_tokenization_utils.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...= AutoTokenizer.from_pretrained(tmp_repo.repo_id, use_fast=False, trust_remote_code=True)             # Can'...

[View in documentation](test_tokenization_utils.py_docs.md)

### `valid_org`

Occurrences: 2

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             wit...

[View in documentation](test_tokenization_utils.py_docs.md)

### `vocab_file`

Occurrences: 20

Context: ....TemporaryDirectory() as tmp_dir:                 vocab_file = os.path.join(tmp_dir, "vocab.txt")             ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ze of 1000             self.assertEqual(tokenizer.vocab_size, 1000)             # Tokenizer should depend on t...

[View in documentation](test_tokenization_utils.py_docs.md)

### `vocab_tokens`

Occurrences: 8

Context: ... TokenizerPushToHubTester(unittest.TestCase):     vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `vocab_writer`

Occurrences: 14

Context: ...  with open(vocab_file, "w", encoding="utf-8") as vocab_writer:                     vocab_writer.write("".join([...

[View in documentation](test_tokenization_utils.py_docs.md)

