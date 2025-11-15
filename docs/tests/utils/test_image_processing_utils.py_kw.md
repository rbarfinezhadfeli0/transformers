# Keywords: test_image_processing_utils.py

**File**: `tests/utils/test_image_processing_utils.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 5

Context: ...port Path  import httpx  from transformers import AutoImageProcessor, ViTImageProcessor, ViTImageProcessorFast from tr...

[View in documentation](test_image_processing_utils.py_docs.md)

### `CustomImageProcessor`

Occurrences: 6

Context: ...  from test_module.custom_image_processing import CustomImageProcessor  # noqa E402   SAMPLE_IMAGE_PROCESSING_CONFIG_DIR...

[View in documentation](test_image_processing_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_utils.py_docs.md)

### `ImageProcessingUtilsTester`

Occurrences: 1

Context: ...class__.__name__, "CustomImageProcessor")   class ImageProcessingUtilsTester(unittest.TestCase):     def test_get_size_dict(se...

[View in documentation](test_image_processing_utils.py_docs.md)

### `ImageProcessorPushToHubTester`

Occurrences: 1

Context: ....assertIsNotNone(config)   @is_staging_test class ImageProcessorPushToHubTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_image_processing_utils.py_docs.md)

### `ImageProcessorUtilTester`

Occurrences: 1

Context: ...NG_CONFIG_DIR = get_tests_dir("fixtures")   class ImageProcessorUtilTester(unittest.TestCase):     def test_cached_files_are...

[View in documentation](test_image_processing_utils.py_docs.md)

### `Path`

Occurrences: 2

Context: ... import unittest.mock as mock from pathlib import Path  import httpx  from transformers import AutoImage...

[View in documentation](test_image_processing_utils.py_docs.md)

### `TOKEN`

Occurrences: 2

Context: ..._size_dict from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test...

[View in documentation](test_image_processing_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ...hub via save_pretrained             with tempfile.TemporaryDirectory() as tmp_dir:                 image_processor.sav...

[View in documentation](test_image_processing_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 10

Context: ...ict from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test   sys.path.append...

[View in documentation](test_image_processing_utils.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...tures")   class ImageProcessorUtilTester(unittest.TestCase):     def test_cached_files_are_used_when_interne...

[View in documentation](test_image_processing_utils.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...{"wrong_key": 224}         with self.assertRaises(ValueError):             get_size_dict(inputs)          inpu...

[View in documentation](test_image_processing_utils.py_docs.md)

### `assert_called`

Occurrences: 1

Context: ... call the fake head request             mock_head.assert_called()      def test_image_processor_from_pretrained_s...

[View in documentation](test_image_processing_utils.py_docs.md)

### `auto_map`

Occurrences: 2

Context: ...._token)              # This has added the proper auto_map field to the config             self.assertDictEq...

[View in documentation](test_image_processing_utils.py_docs.md)

### `custom_image_processing`

Occurrences: 2

Context: ...arent.parent.parent / "utils"))  from test_module.custom_image_processing import CustomImageProcessor  # noqa E402   SAMPLE...

[View in documentation](test_image_processing_utils.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ...hortest edge         outputs = get_size_dict(224, default_to_square=False)         self.assertEqual(outputs, {"shorte...

[View in documentation](test_image_processing_utils.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...esting/stable-diffusion-all-variants", subfolder="feature_extractor"         )          self.assertIsNotNone(config) ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `from_pretrained`

Occurrences: 24

Context: ... it's in the cache.         _ = ViTImageProcessor.from_pretrained("hf-internal-testing/tiny-random-vit")         _ ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `get_size_dict`

Occurrences: 13

Context: ...t from transformers.image_processing_utils import get_size_dict from transformers.testing_utils import TOKEN, Tem...

[View in documentation](test_image_processing_utils.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...ers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test   sys.path.append(str(Path(__fil...

[View in documentation](test_image_processing_utils.py_docs.md)

### `height_width_order`

Occurrences: 1

Context: ...ight)         outputs = get_size_dict((150, 200), height_width_order=False)         self.assertEqual(outputs, {"height...

[View in documentation](test_image_processing_utils.py_docs.md)

### `httpx`

Occurrences: 3

Context: ...est.mock as mock from pathlib import Path  import httpx  from transformers import AutoImageProcessor, ViT...

[View in documentation](test_image_processing_utils.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...rocessor, ViTImageProcessorFast from transformers.image_processing_utils import get_size_dict from transformers.testing_ut...

[View in documentation](test_image_processing_utils.py_docs.md)

### `image_processor`

Occurrences: 27

Context: ...bRepo(token=self._token) as tmp_repo:             image_processor = ViTImageProcessor.from_pretrained(SAMPLE_IMAGE_...

[View in documentation](test_image_processing_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...ls import TOKEN, TemporaryHubRepo, get_tests_dir, is_staging_test   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_image_processing_utils.py_docs.md)

### `longest_edge`

Occurrences: 3

Context: ...puts, {"shortest_edge": 224})          inputs = {"longest_edge": 224, "shortest_edge": 224}         outputs = ge...

[View in documentation](test_image_processing_utils.py_docs.md)

### `max_size`

Occurrences: 4

Context: ... # Test an int representing the shortest edge and max_size which represents the longest edge         outputs...

[View in documentation](test_image_processing_utils.py_docs.md)

### `mock_head`

Occurrences: 2

Context: ...x.Client.request", return_value=response_mock) as mock_head:             _ = ViTImageProcessor.from_pretraine...

[View in documentation](test_image_processing_utils.py_docs.md)

### `new_image_processor`

Occurrences: 19

Context: ...tmp_repo.repo_id, token=self._token)              new_image_processor = ViTImageProcessor.from_pretrained(tmp_repo.repo...

[View in documentation](test_image_processing_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import unittest import unittest.mock as mock from pathlib import Path  import httpx  from transformers impo...

[View in documentation](test_image_processing_utils.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...ROCESSING_CONFIG_DIR)             image_processor.push_to_hub(tmp_repo.repo_id, token=self._token)             ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `raise_for_status`

Occurrences: 1

Context: ... response_mock.headers = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...en) as tmp_repo:             CustomImageProcessor.register_for_auto_class()             image_processor = CustomImageProces...

[View in documentation](test_image_processing_utils.py_docs.md)

### `repo_id`

Occurrences: 22

Context: ...             image_processor.push_to_hub(tmp_repo.repo_id, token=self._token)              new_image_proces...

[View in documentation](test_image_processing_utils.py_docs.md)

### `response_mock`

Occurrences: 6

Context: ... HTTP head request to emulate server down         response_mock = mock.Mock()         response_mock.status_code =...

[View in documentation](test_image_processing_utils.py_docs.md)

### `return_value`

Occurrences: 2

Context: ...=mock.Mock()         )         response_mock.json.return_value = {}          # Download this model to make sure ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...CESSING_CONFIG_DIR)             # Push to hub via save_pretrained             with tempfile.TemporaryDirectory() as...

[View in documentation](test_image_processing_utils.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ster(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_image_processing_utils.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ...ze_dict(inputs)          inputs = {"width": 224, "shortest_edge": 224}         with self.assertRaises(ValueError)...

[View in documentation](test_image_processing_utils.py_docs.md)

### `side_effect`

Occurrences: 1

Context: ...aders = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             "failed", re...

[View in documentation](test_image_processing_utils.py_docs.md)

### `status_code`

Occurrences: 1

Context: ...response_mock = mock.Mock()         response_mock.status_code = 500         response_mock.headers = {}         ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...limitations under the License.  import sys import tempfile import unittest import unittest.mock as mock from...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_cached_files_are_used_when_internet_is_down`

Occurrences: 1

Context: ...geProcessorUtilTester(unittest.TestCase):     def test_cached_files_are_used_when_internet_is_down(self):         # A mock response for an HTTP head...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_get_size_dict`

Occurrences: 1

Context: ...ProcessingUtilsTester(unittest.TestCase):     def test_get_size_dict(self):         # Test a dict with the wrong keys ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_image_processor_from_pretrained_subfolder`

Occurrences: 1

Context: ...st             mock_head.assert_called()      def test_image_processor_from_pretrained_subfolder(self):         with self.assertRaises(OSError):  ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_module`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_image_processing import CustomImageProcess...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_module.custom_image_processing`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_image_processing import CustomImageProcessor  # noqa E402   SAMPLE...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_dynamic_image_processor`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_dynamic_image_processor(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_fast`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_fast(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_in_organization_fast`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_in_organization_fast(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained_fast`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_in_organization_via_save_pretrained_fast(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_image_processing_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained_fast`

Occurrences: 1

Context: ...qual(v, getattr(new_image_processor, k))      def test_push_to_hub_via_save_pretrained_fast(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_image_processing_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sing_utils import get_size_dict from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is...

[View in documentation](test_image_processing_utils.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 image_processor.save_pretrained(...

[View in documentation](test_image_processing_utils.py_docs.md)

### `tmp_repo`

Occurrences: 27

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             image_processor = ViTImageProcessor....

[View in documentation](test_image_processing_utils.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mock from pathlib import Path  import httpx  from transformers import AutoImageProcessor, ViTImageProcessor, ViT...

[View in documentation](test_image_processing_utils.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...or, ViTImageProcessor, ViTImageProcessorFast from transformers.image_processing_utils import get_size_dict from transformers.testing_ut...

[View in documentation](test_image_processing_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....image_processing_utils import get_size_dict from transformers.testing_utils import TOKEN, TemporaryHubRepo, get_tests_dir, is...

[View in documentation](test_image_processing_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...oImageProcessor.from_pretrained(tmp_repo.repo_id, trust_remote_code=True)             # Can't make an isinstance chec...

[View in documentation](test_image_processing_utils.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...r the License.  import sys import tempfile import unittest import unittest.mock as mock from pathlib import ...

[View in documentation](test_image_processing_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import sys import tempfile import unittest import unittest.mock as mock from pathlib import Path  import httpx  f...

[View in documentation](test_image_processing_utils.py_docs.md)

### `valid_org`

Occurrences: 4

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             ima...

[View in documentation](test_image_processing_utils.py_docs.md)

### `wrong_key`

Occurrences: 1

Context: ...the wrong keys raises an error         inputs = {"wrong_key": 224}         with self.assertRaises(ValueError)...

[View in documentation](test_image_processing_utils.py_docs.md)

