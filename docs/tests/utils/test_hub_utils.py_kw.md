# Keywords: test_hub_utils.py

**File**: `tests/utils/test_hub_utils.py`
**Keywords extracted**: 54

---

## Keyword Index

### `EnvironmentError`

Occurrences: 8

Context: ...errors(self):         with self.assertRaisesRegex(EnvironmentError, "is not a valid model identifier"):             ...

[View in documentation](test_hub_utils.py_docs.md)

### `GetFromCacheTests`

Occurrences: 1

Context: ...my-gated-model" README_FILE = "README.md"   class GetFromCacheTests(unittest.TestCase):     def test_cached_file(self...

[View in documentation](test_hub_utils.py_docs.md)

### `HfHubHTTPError`

Occurrences: 2

Context: ...f_hub_download from huggingface_hub.errors import HfHubHTTPError, LocalEntryNotFoundError, OfflineModeIsEnabled  f...

[View in documentation](test_hub_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_hub_utils.py_docs.md)

### `LocalEntryNotFoundError`

Occurrences: 2

Context: ...rom huggingface_hub.errors import HfHubHTTPError, LocalEntryNotFoundError, OfflineModeIsEnabled  from transformers.utils im...

[View in documentation](test_hub_utils.py_docs.md)

### `MockModule`

Occurrences: 1

Context: ...side_effect=ModuleNotFoundError("No module named 'MockModule'")         ):             with self.assertRaises(...

[View in documentation](test_hub_utils.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 3

Context: ...):         """Test that unhadled exceptions, e.g. ModuleNotFoundError, is properly re-raised by cached_files when hf_hu...

[View in documentation](test_hub_utils.py_docs.md)

### `OfflineModeIsEnabled`

Occurrences: 2

Context: ...s import HfHubHTTPError, LocalEntryNotFoundError, OfflineModeIsEnabled  from transformers.utils import (     CONFIG_NAME...

[View in documentation](test_hub_utils.py_docs.md)

### `OfflineModeTests`

Occurrences: 1

Context: ...hed_file(RANDOM_BERT, "nonexistent.json")   class OfflineModeTests(unittest.TestCase):     def test_list_repo_templa...

[View in documentation](test_hub_utils.py_docs.md)

### `Path`

Occurrences: 2

Context: ... import unittest.mock as mock from pathlib import Path  from huggingface_hub import hf_hub_download from...

[View in documentation](test_hub_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...st_has_file_in_cache(self):         with tempfile.TemporaryDirectory() as tmp_dir:             # Empty cache dir + off...

[View in documentation](test_hub_utils.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... = "README.md"   class GetFromCacheTests(unittest.TestCase):     def test_cached_file(self):         archive...

[View in documentation](test_hub_utils.py_docs.md)

### `archive_file`

Occurrences: 6

Context: ...estCase):     def test_cached_file(self):         archive_file = cached_file(RANDOM_BERT, CONFIG_NAME)         #...

[View in documentation](test_hub_utils.py_docs.md)

### `assert_called`

Occurrences: 1

Context: ... call the fake head request             mock_head.assert_called()      def test_has_file(self):         self.asse...

[View in documentation](test_hub_utils.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...ERT_PT_ONLY, WEIGHTS_NAME, local_files_only=True, cache_dir=tmp_dir)              # Populate cache dir       ...

[View in documentation](test_hub_utils.py_docs.md)

### `cached_file`

Occurrences: 19

Context: ...ME,     TRANSFORMERS_CACHE,     WEIGHTS_NAME,     cached_file,     has_file,     list_repo_templates, )   RANDO...

[View in documentation](test_hub_utils.py_docs.md)

### `cached_files`

Occurrences: 2

Context: ....g. ModuleNotFoundError, is properly re-raised by cached_files when hf_hub_download fails."""         with mock....

[View in documentation](test_hub_utils.py_docs.md)

### `flax_model`

Occurrences: 1

Context: ...    self.assertFalse(has_file(TINY_BERT_PT_ONLY, "flax_model.msgpack"))      def test_has_file_in_cache(self):...

[View in documentation](test_hub_utils.py_docs.md)

### `gated_file`

Occurrences: 2

Context: ... gated repo.             cached_file(GATED_REPO, "gated_file.txt", token=False)      def test_has_file_gated_r...

[View in documentation](test_hub_utils.py_docs.md)

### `has_file`

Occurrences: 7

Context: ...ERS_CACHE,     WEIGHTS_NAME,     cached_file,     has_file,     list_repo_templates, )   RANDOM_BERT = "hf-i...

[View in documentation](test_hub_utils.py_docs.md)

### `hf_hub_download`

Occurrences: 6

Context: ... pathlib import Path  from huggingface_hub import hf_hub_download from huggingface_hub.errors import HfHubHTTPError...

[View in documentation](test_hub_utils.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ed_file).read())         self.assertEqual(config["hidden_size"], 768)      def test_get_file_from_repo_local(se...

[View in documentation](test_hub_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...ttest.mock as mock from pathlib import Path  from huggingface_hub import hf_hub_download from huggingface_hub.error...

[View in documentation](test_hub_utils.py_docs.md)

### `huggingface_hub.errors`

Occurrences: 1

Context: ... from huggingface_hub import hf_hub_download from huggingface_hub.errors import HfHubHTTPError, LocalEntryNotFoundError, O...

[View in documentation](test_hub_utils.py_docs.md)

### `json`

Occurrences: 3

Context: ...sions and # limitations under the License. import json import os import tempfile import unittest import ...

[View in documentation](test_hub_utils.py_docs.md)

### `list_repo_templates`

Occurrences: 2

Context: ... WEIGHTS_NAME,     cached_file,     has_file,     list_repo_templates, )   RANDOM_BERT = "hf-internal-testing/tiny-rand...

[View in documentation](test_hub_utils.py_docs.md)

### `list_repo_tree`

Occurrences: 1

Context: ...:         with mock.patch("transformers.utils.hub.list_repo_tree", side_effect=OfflineModeIsEnabled()):           ...

[View in documentation](test_hub_utils.py_docs.md)

### `local_files_only`

Occurrences: 4

Context: ...          path = cached_file(RANDOM_BERT, "conf", local_files_only=True, _raise_exceptions_for_missing_entries=False...

[View in documentation](test_hub_utils.py_docs.md)

### `main_commit`

Occurrences: 4

Context: ...oin(CACHE_DIR, "refs", "main")) as f:             main_commit = f.read()         self.assertEqual(archive_file,...

[View in documentation](test_hub_utils.py_docs.md)

### `mock_head`

Occurrences: 2

Context: ...esponse=mock.Mock(status_code=404)),         ) as mock_head:             path = cached_file(RANDOM_BERT, "con...

[View in documentation](test_hub_utils.py_docs.md)

### `new_archive_file`

Occurrences: 2

Context: ...cached at the same place the second time.         new_archive_file = cached_file(RANDOM_BERT, CONFIG_NAME)         s...

[View in documentation](test_hub_utils.py_docs.md)

### `no_exist`

Occurrences: 1

Context: ...sertTrue(os.path.isfile(os.path.join(CACHE_DIR, ".no_exist", main_commit, "conf")))          path = cached_f...

[View in documentation](test_hub_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import unittest import unittest.mock as mock from pathlib import Path  from huggingface_hub import hf_hub_d...

[View in documentation](test_hub_utils.py_docs.md)

### `resolved_file`

Occurrences: 2

Context: ...r_connection_errors=False,             )          resolved_file = cached_file(             "google-bert/bert-base...

[View in documentation](test_hub_utils.py_docs.md)

### `side_effect`

Occurrences: 4

Context: ...nsformers.utils.hub.hf_hub_download",             side_effect=HfHubHTTPError("failed", response=mock.Mock(statu...

[View in documentation](test_hub_utils.py_docs.md)

### `snapshot_download`

Occurrences: 1

Context: ...ck.patch(                 "transformers.utils.hub.snapshot_download", side_effect=LocalEntryNotFoundError("no snapsho...

[View in documentation](test_hub_utils.py_docs.md)

### `status_code`

Occurrences: 1

Context: ...ffect=HfHubHTTPError("failed", response=mock.Mock(status_code=404)),         ) as mock_head:             path =...

[View in documentation](test_hub_utils.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...s under the License. import json import os import tempfile import unittest import unittest.mock as mock from...

[View in documentation](test_hub_utils.py_docs.md)

### `test_cached_file`

Occurrences: 1

Context: ...ass GetFromCacheTests(unittest.TestCase):     def test_cached_file(self):         archive_file = cached_file(RANDOM_...

[View in documentation](test_hub_utils.py_docs.md)

### `test_cached_file_errors`

Occurrences: 1

Context: ...pshots", FULL_COMMIT_HASH, CONFIG_NAME))      def test_cached_file_errors(self):         with self.assertRaisesRegex(Enviro...

[View in documentation](test_hub_utils.py_docs.md)

### `test_cached_files_exception_raised`

Occurrences: 1

Context: ...TED_REPO, "gated_file.txt", token=False)      def test_cached_files_exception_raised(self):         """Test that unhadled exceptions, ...

[View in documentation](test_hub_utils.py_docs.md)

### `test_get_file_from_repo_distant`

Occurrences: 1

Context: ...ocal_files_only=True, cache_dir=tmp_dir)      def test_get_file_from_repo_distant(self):         # should return None if the file d...

[View in documentation](test_hub_utils.py_docs.md)

### `test_get_file_from_repo_local`

Occurrences: 1

Context: ....assertEqual(config["hidden_size"], 768)      def test_get_file_from_repo_local(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_hub_utils.py_docs.md)

### `test_get_file_gated_repo`

Occurrences: 1

Context: ...s=False,                 )             )      def test_get_file_gated_repo(self):         """Test download file from a gated...

[View in documentation](test_hub_utils.py_docs.md)

### `test_has_file`

Occurrences: 1

Context: ...st             mock_head.assert_called()      def test_has_file(self):         self.assertTrue(has_file(TINY_BERT...

[View in documentation](test_hub_utils.py_docs.md)

### `test_has_file_gated_repo`

Occurrences: 1

Context: ...TED_REPO, "gated_file.txt", token=False)      def test_has_file_gated_repo(self):         """Test check file existence from ...

[View in documentation](test_hub_utils.py_docs.md)

### `test_has_file_in_cache`

Occurrences: 1

Context: ...INY_BERT_PT_ONLY, "flax_model.msgpack"))      def test_has_file_in_cache(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_hub_utils.py_docs.md)

### `test_list_repo_templates_w_offline`

Occurrences: 1

Context: ...lass OfflineModeTests(unittest.TestCase):     def test_list_repo_templates_w_offline(self):         with mock.patch("transformers.util...

[View in documentation](test_hub_utils.py_docs.md)

### `test_non_existence_is_cached`

Occurrences: 1

Context: ...    _ = cached_file(RANDOM_BERT, "conf")      def test_non_existence_is_cached(self):         with self.assertRaisesRegex(Enviro...

[View in documentation](test_hub_utils.py_docs.md)

### `tf_model`

Occurrences: 1

Context: ...    self.assertFalse(has_file(TINY_BERT_PT_ONLY, "tf_model.h5"))         self.assertFalse(has_file(TINY_BERT...

[View in documentation](test_hub_utils.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_dir:             # Empty cache dir + offline mode => ...

[View in documentation](test_hub_utils.py_docs.md)

### `transformers.utils`

Occurrences: 5

Context: ...calEntryNotFoundError, OfflineModeIsEnabled  from transformers.utils import (     CONFIG_NAME,     TRANSFORMERS_CACHE,...

[View in documentation](test_hub_utils.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...nse. import json import os import tempfile import unittest import unittest.mock as mock from pathlib import ...

[View in documentation](test_hub_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ... import os import tempfile import unittest import unittest.mock as mock from pathlib import Path  from huggingfac...

[View in documentation](test_hub_utils.py_docs.md)

