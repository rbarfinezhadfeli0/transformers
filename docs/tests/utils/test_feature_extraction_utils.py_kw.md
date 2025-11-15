# Keywords: test_feature_extraction_utils.py

**File**: `tests/utils/test_feature_extraction_utils.py`
**Keywords extracted**: 49

---

## Keyword Index

### `AutoFeatureExtractor`

Occurrences: 3

Context: ...port Path  import httpx  from transformers import AutoFeatureExtractor, Wav2Vec2FeatureExtractor from transformers.testi...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `CustomFeatureExtractor`

Occurrences: 6

Context: ...from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402   SAMPLE_FEATURE_EXTRACTION_CONFIG_D...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `FeatureExtractorPushToHubTester`

Occurrences: 1

Context: ...ock_head.assert_called()   @is_staging_test class FeatureExtractorPushToHubTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `FeatureExtractorUtilTester`

Occurrences: 1

Context: ...ON_CONFIG_DIR = get_tests_dir("fixtures")   class FeatureExtractorUtilTester(unittest.TestCase):     def test_cached_files_are...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `Path`

Occurrences: 2

Context: ... import unittest.mock as mock from pathlib import Path  import httpx  from transformers import AutoFeatu...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `TOKEN`

Occurrences: 2

Context: ...eExtractor from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...hub via save_pretrained             with tempfile.TemporaryDirectory() as tmp_dir:                 feature_extractor.s...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 6

Context: ...tor from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test   sys.path.append...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...res")   class FeatureExtractorUtilTester(unittest.TestCase):     def test_cached_files_are_used_when_interne...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `assert_called`

Occurrences: 1

Context: ... call the fake head request             mock_head.assert_called()   @is_staging_test class FeatureExtractorPushTo...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `auto_map`

Occurrences: 2

Context: ...._token)              # This has added the proper auto_map field to the config             self.assertDictEq...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `custom_feature_extraction`

Occurrences: 2

Context: ...arent.parent.parent / "utils"))  from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402   SAMP...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `feature_extractor`

Occurrences: 15

Context: ...bRepo(token=self._token) as tmp_repo:             feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(SAMPLE...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...n the cache.         _ = Wav2Vec2FeatureExtractor.from_pretrained("hf-internal-testing/tiny-random-wav2vec2")      ...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...ers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test   sys.path.append(str(Path(__fil...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `httpx`

Occurrences: 3

Context: ...est.mock as mock from pathlib import Path  import httpx  from transformers import AutoFeatureExtractor, W...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...ls import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `mock_head`

Occurrences: 2

Context: ...x.Client.request", return_value=response_mock) as mock_head:             _ = Wav2Vec2FeatureExtractor.from_pr...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `new_feature_extractor`

Occurrences: 11

Context: ...tmp_repo.repo_id, token=self._token)              new_feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(tmp_re...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import unittest import unittest.mock as mock from pathlib import Path  import httpx  from transformers impo...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...RACTION_CONFIG_DIR)             feature_extractor.push_to_hub(tmp_repo.repo_id, token=self._token)             ...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `raise_for_status`

Occurrences: 1

Context: ... response_mock.headers = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             ...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...) as tmp_repo:             CustomFeatureExtractor.register_for_auto_class()             feature_extractor = CustomFeatureEx...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ...           feature_extractor.push_to_hub(tmp_repo.repo_id, token=self._token)              new_feature_extr...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `response_mock`

Occurrences: 6

Context: ... HTTP head request to emulate server down         response_mock = mock.Mock()         response_mock.status_code =...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `return_value`

Occurrences: 2

Context: ...=mock.Mock()         )         response_mock.json.return_value = {}          # Download this model to make sure ...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...RACTION_CONFIG_DIR)             # Push to hub via save_pretrained             with tempfile.TemporaryDirectory() as...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ster(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `side_effect`

Occurrences: 1

Context: ...aders = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             "failed", re...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `status_code`

Occurrences: 1

Context: ...response_mock = mock.Mock()         response_mock.status_code = 500         response_mock.headers = {}         ...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...imitations under the License.   import sys import tempfile import unittest import unittest.mock as mock from...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_cached_files_are_used_when_internet_is_down`

Occurrences: 1

Context: ...reExtractorUtilTester(unittest.TestCase):     def test_cached_files_are_used_when_internet_is_down(self):         # A mock response for an HTTP head...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_module`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_feature_extraction import CustomFeatureExt...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_module.custom_feature_extraction`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402   SAMP...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_push_to_hub_dynamic_feature_extractor`

Occurrences: 1

Context: ...al(v, getattr(new_feature_extractor, k))      def test_push_to_hub_dynamic_feature_extractor(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...al(v, getattr(new_feature_extractor, k))      def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...al(v, getattr(new_feature_extractor, k))      def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...al(v, getattr(new_feature_extractor, k))      def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...actor, Wav2Vec2FeatureExtractor from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `tmp_dir`

Occurrences: 4

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 feature_extractor.save_pretraine...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `tmp_repo`

Occurrences: 15

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             feature_extractor = Wav2Vec2FeatureE...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mock from pathlib import Path  import httpx  from transformers import AutoFeatureExtractor, Wav2Vec2FeatureExtra...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...toFeatureExtractor, Wav2Vec2FeatureExtractor from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...eatureExtractor.from_pretrained(tmp_repo.repo_id, trust_remote_code=True)             # Can't make an isinstance chec...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... the License.   import sys import tempfile import unittest import unittest.mock as mock from pathlib import ...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import sys import tempfile import unittest import unittest.mock as mock from pathlib import Path  import httpx  f...

[View in documentation](test_feature_extraction_utils.py_docs.md)

### `valid_org`

Occurrences: 2

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             fea...

[View in documentation](test_feature_extraction_utils.py_docs.md)

