# Keywords: test_image_utils.py

**File**: `tests/utils/test_image_utils.py`
**Keywords extracted**: 128

---

## Keyword Index

### `BytesIO`

Occurrences: 2

Context: ...os import tempfile import unittest from io import BytesIO  import httpx import numpy as np import pytest fr...

[View in documentation](test_image_utils.py_docs.md)

### `ChannelDimension`

Occurrences: 8

Context: ...ilable from transformers.image_utils import (     ChannelDimension,     get_channel_dimension_axis,     make_flat_li...

[View in documentation](test_image_utils.py_docs.md)

### `ConnectTimeout`

Occurrences: 1

Context: ...meout(self):         with self.assertRaises(httpx.ConnectTimeout):             load_image(INVOICE_URL, timeout=0.0...

[View in documentation](test_image_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_utils.py_docs.md)

### `INVOICE_URL`

Occurrences: 3

Context: ...test_pipelines_document_question_answering import INVOICE_URL from transformers import is_torch_available, is_v...

[View in documentation](test_image_utils.py_docs.md)

### `ImageFeatureExtractionMixin`

Occurrences: 16

Context: ...   import PIL.Image      from transformers import ImageFeatureExtractionMixin     from transformers.image_utils import get_imag...

[View in documentation](test_image_utils.py_docs.md)

### `ImageFeatureExtractionTester`

Occurrences: 1

Context: ...e.fromarray(random_array)   @require_vision class ImageFeatureExtractionTester(unittest.TestCase):     def test_conversion_image...

[View in documentation](test_image_utils.py_docs.md)

### `LoadImageTester`

Occurrences: 1

Context: ...y_array(cropped_image))))   @require_vision class LoadImageTester(unittest.TestCase):     def test_load_img_url(sel...

[View in documentation](test_image_utils.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 3

Context: ...lf):         try:             tmp_file = tempfile.NamedTemporaryFile(delete=False).name             with open(tmp_file...

[View in documentation](test_image_utils.py_docs.md)

### `NumPy`

Occurrences: 4

Context: ...          # Check we get the same results as with NumPy arrays.         resized_image2 = feature_extracto...

[View in documentation](test_image_utils.py_docs.md)

### `PIL.Image`

Occurrences: 34

Context: ...mport torch  if is_vision_available():     import PIL.Image      from transformers import ImageFeatureExtract...

[View in documentation](test_image_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...PIL Image.size is transposed compared to NumPy or PyTorch (width first instead of height first).           ...

[View in documentation](test_image_utils.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ision class ImageFeatureExtractionTester(unittest.TestCase):     def test_conversion_image_to_array(self):  ...

[View in documentation](test_image_utils.py_docs.md)

### `UtilFunctionTester`

Occurrences: 1

Context: ...ape,             (500, 333, 3),         )   class UtilFunctionTester(unittest.TestCase):     def test_get_image_size(s...

[View in documentation](test_image_utils.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ail with invalid input         with pytest.raises(ValueError):             infer_channel_dimension_format(np.r...

[View in documentation](test_image_utils.py_docs.md)

### `array_equal`

Occurrences: 62

Context: ...y2.shape, (16, 32, 3))         self.assertTrue(np.array_equal(array1, array2.transpose(2, 0, 1)))          # Co...

[View in documentation](test_image_utils.py_docs.md)

### `center_crop`

Occurrences: 5

Context: ...es:             cropped_image = feature_extractor.center_crop(image, size)             self.assertTrue(isinstan...

[View in documentation](test_image_utils.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...))         self.assertEqual(get_image_size(image, channel_dim=ChannelDimension.LAST), (3, 32))      def test_in...

[View in documentation](test_image_utils.py_docs.md)

### `channel_first`

Occurrences: 6

Context: ... array2 = feature_extractor.to_numpy_array(image, channel_first=False)         self.assertTrue(array2.dtype, np.f...

[View in documentation](test_image_utils.py_docs.md)

### `codecs`

Occurrences: 2

Context: ...ions and # limitations under the License.  import codecs import os import tempfile import unittest from io...

[View in documentation](test_image_utils.py_docs.md)

### `crop_sizes`

Occurrences: 6

Context: ...e dimensions only and on both dimensions.         crop_sizes = [8, (8, 64), 20, (32, 64)]         for size in ...

[View in documentation](test_image_utils.py_docs.md)

### `cropped_array`

Occurrences: 4

Context: ... 64)]         for size in crop_sizes:             cropped_array = feature_extractor.center_crop(array, size)     ...

[View in documentation](test_image_utils.py_docs.md)

### `cropped_image`

Occurrences: 7

Context: ... 64)]         for size in crop_sizes:             cropped_image = feature_extractor.center_crop(image, size)     ...

[View in documentation](test_image_utils.py_docs.md)

### `cropped_tensor`

Occurrences: 4

Context: ... 64)]         for size in crop_sizes:             cropped_tensor = feature_extractor.center_crop(tensor, size)    ...

[View in documentation](test_image_utils.py_docs.md)

### `dataset_id`

Occurrences: 2

Context: ...rmat, load_image   def get_image_from_hub_dataset(dataset_id: str, filename: str, revision: str | None = None)...

[View in documentation](test_image_utils.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...mage = feature_extractor.resize(image, size=size, default_to_square=False, max_size=max_size)                 self.as...

[View in documentation](test_image_utils.py_docs.md)

### `exp_h`

Occurrences: 11

Context: ...    if height < width:                     exp_w, exp_h = (int(size * width / height), size)             ...

[View in documentation](test_image_utils.py_docs.md)

### `exp_w`

Occurrences: 11

Context: ...           if height < width:                     exp_w, exp_h = (int(size * width / height), size)      ...

[View in documentation](test_image_utils.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...)         masks_list = make_list_of_images(masks, expected_ndims=2)         self.assertEqual(len(masks_list), 4)  ...

[View in documentation](test_image_utils.py_docs.md)

### `expected_size`

Occurrences: 6

Context: ...width first instead of height first).             expected_size = (size, size) if isinstance(size, int) else (siz...

[View in documentation](test_image_utils.py_docs.md)

### `feature_extractor`

Occurrences: 68

Context: ...def test_conversion_image_to_array(self):         feature_extractor = ImageFeatureExtractionMixin()         image = g...

[View in documentation](test_image_utils.py_docs.md)

### `file_download`

Occurrences: 1

Context: ...rt numpy as np import pytest from huggingface_hub.file_download import hf_hub_url, http_get  from tests.pipelines...

[View in documentation](test_image_utils.py_docs.md)

### `fixtures_image_utils`

Occurrences: 8

Context: ...     # https://hf.co/datasets/hf-internal-testing/fixtures_image_utils/discussions/1         img = get_image_from_hub_da...

[View in documentation](test_image_utils.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...     return PIL.Image.open(BytesIO(httpx.get(url, follow_redirects=True).content))   def get_random_image(height, wi...

[View in documentation](test_image_utils.py_docs.md)

### `get_channel_dimension_axis`

Occurrences: 6

Context: ...rs.image_utils import (     ChannelDimension,     get_channel_dimension_axis,     make_flat_list_of_images,     make_list_of_i...

[View in documentation](test_image_utils.py_docs.md)

### `get_image_from_hub_dataset`

Occurrences: 5

Context: ... infer_channel_dimension_format, load_image   def get_image_from_hub_dataset(dataset_id: str, filename: str, revision: str | N...

[View in documentation](test_image_utils.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...ionMixin     from transformers.image_utils import get_image_size, infer_channel_dimension_format, load_image   def...

[View in documentation](test_image_utils.py_docs.md)

### `get_random_image`

Occurrences: 17

Context: ...x.get(url, follow_redirects=True).content))   def get_random_image(height, width):     random_array = np.random.rand...

[View in documentation](test_image_utils.py_docs.md)

### `heights_widths`

Occurrences: 2

Context: ...xtractor = ImageFeatureExtractionMixin()          heights_widths = [             # height, width             # squ...

[View in documentation](test_image_utils.py_docs.md)

### `hf_hub_url`

Occurrences: 2

Context: ... pytest from huggingface_hub.file_download import hf_hub_url, http_get  from tests.pipelines.test_pipelines_do...

[View in documentation](test_image_utils.py_docs.md)

### `http_get`

Occurrences: 4

Context: ... huggingface_hub.file_download import hf_hub_url, http_get  from tests.pipelines.test_pipelines_document_que...

[View in documentation](test_image_utils.py_docs.md)

### `httpx`

Occurrences: 3

Context: ...le import unittest from io import BytesIO  import httpx import numpy as np import pytest from huggingface...

[View in documentation](test_image_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport httpx import numpy as np import pytest from huggingface_hub.file_download import hf_hub_url, http_get  from t...

[View in documentation](test_image_utils.py_docs.md)

### `huggingface_hub.file_download`

Occurrences: 1

Context: ...mport httpx import numpy as np import pytest from huggingface_hub.file_download import hf_hub_url, http_get  from tests.pipelines...

[View in documentation](test_image_utils.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ..._available, is_vision_available from transformers.image_utils import (     ChannelDimension,     get_channel_di...

[View in documentation](test_image_utils.py_docs.md)

### `images_list`

Occurrences: 154

Context: ...     pil_image = get_random_image(16, 32)         images_list = make_list_of_images(pil_image)         self.ass...

[View in documentation](test_image_utils.py_docs.md)

### `img_arr`

Occurrences: 16

Context: ...f):         img = load_image(INVOICE_URL)         img_arr = np.array(img)          self.assertEqual(img_arr...

[View in documentation](test_image_utils.py_docs.md)

### `img_arr_with_exif_transpose`

Occurrences: 2

Context: ... = load_image(img_without_exif_transpose)         img_arr_with_exif_transpose = np.array(img_with_exif_transpose)          self...

[View in documentation](test_image_utils.py_docs.md)

### `img_arr_without_exif_transpose`

Occurrences: 2

Context: ...ated.jpg", revision="refs/pr/1"         )         img_arr_without_exif_transpose = np.array(img_without_exif_transpose)          s...

[View in documentation](test_image_utils.py_docs.md)

### `img_with_exif_transpose`

Occurrences: 2

Context: ...pe,             (333, 500, 3),         )          img_with_exif_transpose = load_image(img_without_exif_transpose)         ...

[View in documentation](test_image_utils.py_docs.md)

### `img_without_exif_transpose`

Occurrences: 3

Context: ...sting/fixtures_image_utils/discussions/1          img_without_exif_transpose = get_image_from_hub_dataset(             "hf-int...

[View in documentation](test_image_utils.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 10

Context: ...m transformers.image_utils import get_image_size, infer_channel_dimension_format, load_image   def get_image_from_hub_dataset(data...

[View in documentation](test_image_utils.py_docs.md)

### `inferred_axis`

Occurrences: 10

Context: ...ge = np.random.randint(0, 256, (3, 4, 5))         inferred_axis = get_channel_dimension_axis(image)         self....

[View in documentation](test_image_utils.py_docs.md)

### `inferred_dim`

Occurrences: 12

Context: ... of the number of channels to 50 it works         inferred_dim = infer_channel_dimension_format(np.random.randin...

[View in documentation](test_image_utils.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ..._images, ) from transformers.testing_utils import is_flaky, require_torch, require_vision   if is_torch_avai...

[View in documentation](test_image_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ering import INVOICE_URL from transformers import is_torch_available, is_vision_available from transformers.image_util...

[View in documentation](test_image_utils.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ..._URL from transformers import is_torch_available, is_vision_available from transformers.image_utils import (     Channe...

[View in documentation](test_image_utils.py_docs.md)

### `load_image`

Occurrences: 11

Context: ...t get_image_size, infer_channel_dimension_format, load_image   def get_image_from_hub_dataset(dataset_id: str,...

[View in documentation](test_image_utils.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 14

Context: ...nelDimension,     get_channel_dimension_axis,     make_flat_list_of_images,     make_list_of_images,     make_nested_list_of...

[View in documentation](test_image_utils.py_docs.md)

### `make_list_of_images`

Occurrences: 10

Context: ...dimension_axis,     make_flat_list_of_images,     make_list_of_images,     make_nested_list_of_images, ) from transform...

[View in documentation](test_image_utils.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 14

Context: ...flat_list_of_images,     make_list_of_images,     make_nested_list_of_images, ) from transformers.testing_utils import is_flak...

[View in documentation](test_image_utils.py_docs.md)

### `masks_list`

Occurrences: 4

Context: ...ks = np.random.randint(0, 2, (4, 16, 32))         masks_list = make_list_of_images(masks, expected_ndims=2)   ...

[View in documentation](test_image_utils.py_docs.md)

### `max_size`

Occurrences: 17

Context: ...ze in zip(heights_widths, sizes):             for max_size in (None, 37, 1000):                 image = get_...

[View in documentation](test_image_utils.py_docs.md)

### `normalized_array`

Occurrences: 8

Context: ... (array - np.array(mean)) / np.array(std)         normalized_array = feature_extractor.normalize(array, mean, std)  ...

[View in documentation](test_image_utils.py_docs.md)

### `normalized_image`

Occurrences: 4

Context: ...ted to NumPy arrays for the normalization         normalized_image = feature_extractor.normalize(image, mean, std)  ...

[View in documentation](test_image_utils.py_docs.md)

### `normalized_tensor`

Occurrences: 8

Context: ...- torch.tensor(mean)) / torch.tensor(std)         normalized_tensor = feature_extractor.normalize(tensor, mean, std) ...

[View in documentation](test_image_utils.py_docs.md)

### `np_mean`

Occurrences: 2

Context: ...2, 0, 1).astype(np.float32) * (1 / 255.0)         np_mean = np.array(mean).astype(np.float32)[:, None, None...

[View in documentation](test_image_utils.py_docs.md)

### `np_std`

Occurrences: 2

Context: ...y(mean).astype(np.float32)[:, None, None]         np_std = np.array(std).astype(np.float32)[:, None, None]...

[View in documentation](test_image_utils.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...on_format(np.random.randint(0, 256, (10, 1, 50)), num_channels=50)         self.assertEqual(inferred_dim, Channe...

[View in documentation](test_image_utils.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ttest from io import BytesIO  import httpx import numpy as np import pytest from huggingface_hub.file_dow...

[View in documentation](test_image_utils.py_docs.md)

### `pil_image`

Occurrences: 6

Context: ...e image is converted to a list of 1 image         pil_image = get_random_image(16, 32)         images_list = ...

[View in documentation](test_image_utils.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...t BytesIO  import httpx import numpy as np import pytest from huggingface_hub.file_download import hf_hub_...

[View in documentation](test_image_utils.py_docs.md)

### `random_array`

Occurrences: 2

Context: ...tent))   def get_random_image(height, width):     random_array = np.random.randint(0, 256, (height, width, 3), d...

[View in documentation](test_image_utils.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...mage":     url = hf_hub_url(dataset_id, filename, repo_type="dataset", revision=revision)     return PIL.Imag...

[View in documentation](test_image_utils.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ... from transformers.testing_utils import is_flaky, require_torch, require_vision   if is_torch_available():     im...

[View in documentation](test_image_utils.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...ers.testing_utils import is_flaky, require_torch, require_vision   if is_torch_available():     import torch  if i...

[View in documentation](test_image_utils.py_docs.md)

### `resized_image`

Occurrences: 12

Context: ... # Size can be an int or a tuple of ints.         resized_image = feature_extractor.resize(image, 8)         self...

[View in documentation](test_image_utils.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nder the License.  import codecs import os import tempfile import unittest from io import BytesIO  import ht...

[View in documentation](test_image_utils.py_docs.md)

### `test_center_crop_array`

Occurrences: 1

Context: ...Equal(cropped_image.size, expected_size)      def test_center_crop_array(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_center_crop_image`

Occurrences: 1

Context: ...orch.equal(normalized_tensor, expected))      def test_center_crop_image(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_center_crop_tensor`

Occurrences: 1

Context: ...rray(cropped_image)))      @require_torch     def test_center_crop_tensor(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_conversion_array_to_array`

Occurrences: 1

Context: ...rray4.astype(np.float32) * (1 / 255.0)))      def test_conversion_array_to_array(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_conversion_array_to_image`

Occurrences: 1

Context: ...qual(np.array(image), np.array(image1)))      def test_conversion_array_to_image(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_conversion_image_to_array`

Occurrences: 1

Context: ...atureExtractionTester(unittest.TestCase):     def test_conversion_image_to_array(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_conversion_image_to_image`

Occurrences: 1

Context: ...sertTrue(np.array_equal(array5, array1))      def test_conversion_image_to_image(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_conversion_tensor_to_image`

Occurrences: 1

Context: ...rray(image5), array))      @require_torch     def test_conversion_tensor_to_image(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_conversion_torch_to_array`

Occurrences: 1

Context: ...0][0], images[0][0]))      @require_torch     def test_conversion_torch_to_array(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_get_channel_dimension_axis`

Occurrences: 1

Context: ...al(inferred_dim, ChannelDimension.FIRST)      def test_get_channel_dimension_axis(self):         # Test we correctly identify the c...

[View in documentation](test_image_utils.py_docs.md)

### `test_get_image_size`

Occurrences: 1

Context: ...ss UtilFunctionTester(unittest.TestCase):     def test_get_image_size(self):         # Test we can infer the size and c...

[View in documentation](test_image_utils.py_docs.md)

### `test_infer_channel_dimension`

Occurrences: 1

Context: ...nel_dim=ChannelDimension.LAST), (3, 32))      def test_infer_channel_dimension(self):         # Test we fail with invalid input ...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_base64`

Occurrences: 1

Context: ....assertEqual(img_arr.shape, (64, 32, 3))      def test_load_img_base64(self):         try:             tmp_file = tempfi...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_base64_encoded_bytes`

Occurrences: 1

Context: ....assertEqual(img_arr.shape, (64, 32, 3))      def test_load_img_base64_encoded_bytes(self):         try:             tmp_file = tempfi...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_base64_prefix`

Occurrences: 1

Context: ...pe,             (480, 640, 3),         )      def test_load_img_base64_prefix(self):         try:             tmp_file = tempfi...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_exif_transpose`

Occurrences: 1

Context: ...pe,             (381, 225, 3),         )      def test_load_img_exif_transpose(self):         # we use revision="refs/pr/1" unti...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_l`

Occurrences: 1

Context: ...pe,             (512, 768, 3),         )      def test_load_img_l(self):         # we use revision="refs/pr/1" unti...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_la`

Occurrences: 1

Context: ...pe,             (512, 512, 3),         )      def test_load_img_la(self):         # we use revision="refs/pr/1" unti...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_local`

Occurrences: 1

Context: ...  load_image(INVOICE_URL, timeout=0.001)      def test_load_img_local(self):         img = load_image("./tests/fixtures...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_rgba`

Occurrences: 1

Context: ...ssertEqual(img_arr.shape, (256, 256, 3))      def test_load_img_rgba(self):         # we use revision="refs/pr/1" unti...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_url`

Occurrences: 1

Context: ...class LoadImageTester(unittest.TestCase):     def test_load_img_url(self):         img = load_image(INVOICE_URL)     ...

[View in documentation](test_image_utils.py_docs.md)

### `test_load_img_url_timeout`

Occurrences: 1

Context: ...r.shape, (1061, 750, 3))      @is_flaky()     def test_load_img_url_timeout(self):         with self.assertRaises(httpx.Conne...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_flat_list_of_images_numpy`

Occurrences: 1

Context: ...nstance(images_list[0], PIL.Image.Image)      def test_make_flat_list_of_images_numpy(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_flat_list_of_images_pil`

Occurrences: 1

Context: ...self.assertIsInstance(images_list, list)      def test_make_flat_list_of_images_pil(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_flat_list_of_images_torch`

Occurrences: 1

Context: ...ce(images_list, list)      @require_torch     def test_make_flat_list_of_images_torch(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_list_of_images_numpy`

Occurrences: 1

Context: ...nstance(images_list[0], PIL.Image.Image)      def test_make_list_of_images_numpy(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_list_of_images_pil`

Occurrences: 1

Context: ...sertTrue(np.array_equal(array5, array1))      def test_make_list_of_images_pil(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_list_of_images_torch`

Occurrences: 1

Context: ...nce(masks_list, list)      @require_torch     def test_make_list_of_images_torch(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_nested_list_of_images_numpy`

Occurrences: 1

Context: ...ance(images_list[0][0], PIL.Image.Image)      def test_make_nested_list_of_images_numpy(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_nested_list_of_images_pil`

Occurrences: 1

Context: ...self.assertIsInstance(images_list, list)      def test_make_nested_list_of_images_pil(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_make_nested_list_of_images_torch`

Occurrences: 1

Context: ...0][0], images[0][0]))      @require_torch     def test_make_nested_list_of_images_torch(self):         # Test a single image is converted...

[View in documentation](test_image_utils.py_docs.md)

### `test_normalize_array`

Occurrences: 1

Context: ...array_equal(normalized_image, expected))      def test_normalize_array(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_normalize_image`

Occurrences: 1

Context: ...ized_image1), np.array(resized_image3)))      def test_normalize_image(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_normalize_tensor`

Occurrences: 1

Context: ...zed_array, expected))      @require_torch     def test_normalize_tensor(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_pipelines_document_question_answering`

Occurrences: 1

Context: ...import hf_hub_url, http_get  from tests.pipelines.test_pipelines_document_question_answering import INVOICE_URL from transformers import is_to...

[View in documentation](test_image_utils.py_docs.md)

### `test_resize_image_and_array`

Occurrences: 1

Context: ...np.array_equal(np.array(image5), array))      def test_resize_image_and_array(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_resize_image_and_array_non_default_to_square`

Occurrences: 1

Context: ...ized_image1), np.array(resized_image3)))      def test_resize_image_and_array_non_default_to_square(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `test_resize_tensor`

Occurrences: 1

Context: ...ray(resized_image2)))      @require_torch     def test_resize_tensor(self):         feature_extractor = ImageFeatureEx...

[View in documentation](test_image_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...  make_nested_list_of_images, ) from transformers.testing_utils import is_flaky, require_torch, require_vision   ...

[View in documentation](test_image_utils.py_docs.md)

### `tests.pipelines.test_pipelines_document_question_answering`

Occurrences: 1

Context: ...b.file_download import hf_hub_url, http_get  from tests.pipelines.test_pipelines_document_question_answering import INVOICE_URL from transformers import is_to...

[View in documentation](test_image_utils.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...self):         img = load_image("./tests/fixtures/tests_samples/COCO/000000039769.png")         img_arr = np.arra...

[View in documentation](test_image_utils.py_docs.md)

### `tmp_file`

Occurrences: 12

Context: ...img_base64_prefix(self):         try:             tmp_file = tempfile.NamedTemporaryFile(delete=False).name ...

[View in documentation](test_image_utils.py_docs.md)

### `to_numpy_array`

Occurrences: 18

Context: ...channel first)         array1 = feature_extractor.to_numpy_array(image)         self.assertTrue(array1.dtype, np.f...

[View in documentation](test_image_utils.py_docs.md)

### `to_pil_image`

Occurrences: 11

Context: ...e1` is a noop.         image1 = feature_extractor.to_pil_image(image)         self.assertTrue(isinstance(image, ...

[View in documentation](test_image_utils.py_docs.md)

### `torch`

Occurrences: 39

Context: ...uire_vision   if is_torch_available():     import torch  if is_vision_available():     import PIL.Image  ...

[View in documentation](test_image_utils.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...cument_question_answering import INVOICE_URL from transformers import is_torch_available, is_vision_available fr...

[View in documentation](test_image_utils.py_docs.md)

### `transformers.image_utils`

Occurrences: 2

Context: ...port is_torch_available, is_vision_available from transformers.image_utils import (     ChannelDimension,     get_channel_di...

[View in documentation](test_image_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...of_images,     make_nested_list_of_images, ) from transformers.testing_utils import is_flaky, require_torch, require_vision   ...

[View in documentation](test_image_utils.py_docs.md)

### `unicode_escape`

Occurrences: 1

Context: ...             with codecs.open(tmp_file, encoding="unicode_escape") as b64:                 img = load_image(b64.re...

[View in documentation](test_image_utils.py_docs.md)

### `unittest`

Occurrences: 4

Context: ....  import codecs import os import tempfile import unittest from io import BytesIO  import httpx import numpy...

[View in documentation](test_image_utils.py_docs.md)

