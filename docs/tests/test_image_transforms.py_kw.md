# Keywords: test_image_transforms.py

**File**: `tests/test_image_transforms.py`
**Keywords extracted**: 82

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_transforms.py_docs.md)

### `ImageTransformsTester`

Occurrences: 1

Context: ...)     return random_array   @require_vision class ImageTransformsTester(unittest.TestCase):     @parameterized.expand(   ...

[View in documentation](test_image_transforms.py_docs.md)

### `PIL.Image`

Occurrences: 11

Context: ...mport torch  if is_vision_available():     import PIL.Image      from transformers.image_transforms import ( ...

[View in documentation](test_image_transforms.py_docs.md)

### `PaddingMode`

Occurrences: 4

Context: ...])         # fmt: on          # Test padding with PaddingMode.REFLECT         # fmt: off         expected_image...

[View in documentation](test_image_transforms.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...quire_vision class ImageTransformsTester(unittest.TestCase):     @parameterized.expand(         [           ...

[View in documentation](test_image_transforms.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... numpy array image         with self.assertRaises(TypeError):             normalize(5, 5, 5)          # Numbe...

[View in documentation](test_image_transforms.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ape).astype(dtype)         with self.assertRaises(ValueError):             to_pil_image(image)      @require_v...

[View in documentation](test_image_transforms.py_docs.md)

### `bbox_center`

Occurrences: 4

Context: ... def test_center_to_corners_format(self):         bbox_center = np.array([[10, 20, 4, 8], [15, 16, 3, 4]])     ...

[View in documentation](test_image_transforms.py_docs.md)

### `bbox_corners`

Occurrences: 4

Context: ... def test_corners_to_center_format(self):         bbox_corners = np.array([[8, 16, 12, 24], [13.5, 14, 16.5, 18]...

[View in documentation](test_image_transforms.py_docs.md)

### `cast_mean`

Occurrences: 2

Context: ...ast to match the dtype of the input image         cast_mean = np.array(mean, dtype=np.float16)         cast_s...

[View in documentation](test_image_transforms.py_docs.md)

### `cast_std`

Occurrences: 2

Context: ...t_mean = np.array(mean, dtype=np.float16)         cast_std = np.array(std, dtype=np.float16)         expecte...

[View in documentation](test_image_transforms.py_docs.md)

### `center_crop`

Occurrences: 6

Context: ...om transformers.image_transforms import (         center_crop,         center_to_corners_format,         conver...

[View in documentation](test_image_transforms.py_docs.md)

### `center_to_corners_format`

Occurrences: 4

Context: ..._transforms import (         center_crop,         center_to_corners_format,         convert_to_rgb,         corners_to_cente...

[View in documentation](test_image_transforms.py_docs.md)

### `channels_first`

Occurrences: 13

Context: ...f get_random_image(height, width, num_channels=3, channels_first=True):     shape = (num_channels, height, width) ...

[View in documentation](test_image_transforms.py_docs.md)

### `channels_last`

Occurrences: 14

Context: ...      image = to_channel_dimension_format(image, "channels_last")         self.assertEqual(image.shape, (4, 5, 3)...

[View in documentation](test_image_transforms.py_docs.md)

### `constant_values`

Occurrences: 2

Context: ...lose(expected_image, pad(image, ((2, 1), (0, 0)), constant_values=9)))          # Test padding with a constant valu...

[View in documentation](test_image_transforms.py_docs.md)

### `convert_to_rgb`

Occurrences: 4

Context: ...r_crop,         center_to_corners_format,         convert_to_rgb,         corners_to_center_format,         flip_c...

[View in documentation](test_image_transforms.py_docs.md)

### `corners_to_center_format`

Occurrences: 4

Context: ...o_corners_format,         convert_to_rgb,         corners_to_center_format,         flip_channel_order,         get_resize_o...

[View in documentation](test_image_transforms.py_docs.md)

### `cropped_image`

Occurrences: 10

Context: ...age[:, 52:172, 82:142].transpose(1, 2, 0)         cropped_image = center_crop(image, (120, 60), data_format="chan...

[View in documentation](test_image_transforms.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...))         resized_image = resize(image, (3, 20), data_format="channels_last")         self.assertEqual(resized...

[View in documentation](test_image_transforms.py_docs.md)

### `default_to_square`

Occurrences: 5

Context: ...ual(get_resize_output_image_size(image, (10, 20), default_to_square=True), (10, 20))         # To match pytorch behav...

[View in documentation](test_image_transforms.py_docs.md)

### `expected_image`

Occurrences: 37

Context: ..., 0.6, 0.7)         std = (0.1, 0.2, 0.3)         expected_image = ((image - mean) / std).transpose((2, 0, 1))    ...

[View in documentation](test_image_transforms.py_docs.md)

### `flip_channel_order`

Occurrences: 6

Context: ...to_rgb,         corners_to_center_format,         flip_channel_order,         get_resize_output_image_size,         id...

[View in documentation](test_image_transforms.py_docs.md)

### `flipped_img_channels_first`

Occurrences: 6

Context: ...channels_first, 0, -1)         # fmt: off         flipped_img_channels_first = np.array([             [[16, 17, 18, 19],      ...

[View in documentation](test_image_transforms.py_docs.md)

### `flipped_img_channels_last`

Occurrences: 3

Context: ...5,  6,  7]],         ])         # fmt: on         flipped_img_channels_last = np.moveaxis(flipped_img_channels_first, 0, -1) ...

[View in documentation](test_image_transforms.py_docs.md)

### `get_random_image`

Occurrences: 1

Context: ...mension_format,         to_pil_image,     )   def get_random_image(height, width, num_channels=3, channels_first=Tru...

[View in documentation](test_image_transforms.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 12

Context: ...enter_format,         flip_channel_order,         get_resize_output_image_size,         id_to_rgb,         normalize,         pa...

[View in documentation](test_image_transforms.py_docs.md)

### `id_array`

Occurrences: 2

Context: ...125, 4, 255])          # test array input         id_array = np.array([[10827477, 2608984, 8416412], [306450...

[View in documentation](test_image_transforms.py_docs.md)

### `id_to_rgb`

Occurrences: 3

Context: ...er,         get_resize_output_image_size,         id_to_rgb,         normalize,         pad,         resize, ...

[View in documentation](test_image_transforms.py_docs.md)

### `image_shape`

Occurrences: 5

Context: ...uire_vision     def test_to_pil_image(self, name, image_shape, dtype):         image = np.random.randint(0, 256...

[View in documentation](test_image_transforms.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...le():     import PIL.Image      from transformers.image_transforms import (         center_crop,         center_to_c...

[View in documentation](test_image_transforms.py_docs.md)

### `img_channels_first`

Occurrences: 7

Context: ...p_channel_order(self):         # fmt: off         img_channels_first = np.array([             [[ 0,  1,  2,  3],      ...

[View in documentation](test_image_transforms.py_docs.md)

### `img_channels_last`

Occurrences: 3

Context: ...1, 22, 23]],         ])         # fmt: on         img_channels_last = np.moveaxis(img_channels_first, 0, -1)         ...

[View in documentation](test_image_transforms.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ire_torch, require_vision from transformers.utils.import_utils import is_torch_available, is_vision_available   ...

[View in documentation](test_image_transforms.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...channel_dimension_format(image, "channels_first", input_channel_dim="channels_last")         self.assertEqual(image.s...

[View in documentation](test_image_transforms.py_docs.md)

### `input_data_format`

Occurrences: 8

Context: ...al(image.shape, (3, 4, 5))          # Can pass in input_data_format and works if data format is ambiguous or unknown....

[View in documentation](test_image_transforms.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ision from transformers.utils.import_utils import is_torch_available, is_vision_available   if is_torch_available():  ...

[View in documentation](test_image_transforms.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ers.utils.import_utils import is_torch_available, is_vision_available   if is_torch_available():     import torch  if i...

[View in documentation](test_image_transforms.py_docs.md)

### `max_size`

Occurrences: 4

Context: ..., (10, 20))         # To match pytorch behaviour, max_size is only relevant if size is an int         self.a...

[View in documentation](test_image_transforms.py_docs.md)

### `normalized_image`

Occurrences: 13

Context: ...mage - mean) / std).transpose((2, 0, 1))          normalized_image = normalize(image, mean=mean, std=std, data_forma...

[View in documentation](test_image_transforms.py_docs.md)

### `np_img`

Occurrences: 6

Context: ...self.assertEqual(pil_image.size, (5, 4))          np_img = np.asarray(pil_image)         self.assertTrue(n...

[View in documentation](test_image_transforms.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...mage,     )   def get_random_image(height, width, num_channels=3, channels_first=True):     shape = (num_channel...

[View in documentation](test_image_transforms.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...tions under the License.  import unittest  import numpy as np from parameterized import parameterized  fr...

[View in documentation](test_image_transforms.py_docs.md)

### `numpy_float_channels_first`

Occurrences: 4

Context: ...   @parameterized.expand(         [             ("numpy_float_channels_first", (3, 4, 5), np.float32),             ("numpy_flo...

[View in documentation](test_image_transforms.py_docs.md)

### `numpy_float_channels_last`

Occurrences: 4

Context: ...els_first", (3, 4, 5), np.float32),             ("numpy_float_channels_last", (4, 5, 3), np.float32),             ("numpy_flo...

[View in documentation](test_image_transforms.py_docs.md)

### `numpy_int_channels_first`

Occurrences: 1

Context: ...nels_last", (4, 5, 3), np.float64),             ("numpy_int_channels_first", (3, 4, 5), np.int32),             ("numpy_uint_...

[View in documentation](test_image_transforms.py_docs.md)

### `numpy_uint_channels_first`

Occurrences: 1

Context: ...nnels_first", (3, 4, 5), np.int32),             ("numpy_uint_channels_first", (3, 4, 5), np.uint8),         ]     )     @requ...

[View in documentation](test_image_transforms.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...# Test the left and right of each axis is padded (pad_left, pad_right)         # fmt: off         expected_i...

[View in documentation](test_image_transforms.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ... left and right of each axis is padded (pad_left, pad_right)         # fmt: off         expected_image = np.a...

[View in documentation](test_image_transforms.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...icense.  import unittest  import numpy as np from parameterized import parameterized  from transformers.testing_u...

[View in documentation](test_image_transforms.py_docs.md)

### `pil_image`

Occurrences: 30

Context: ...andint(0, 256, image_shape).astype(dtype)         pil_image = to_pil_image(image)         self.assertIsInstan...

[View in documentation](test_image_transforms.py_docs.md)

### `random_array`

Occurrences: 2

Context: ...nels_first else (height, width, num_channels)     random_array = np.random.randint(0, 256, shape, dtype=np.uint8...

[View in documentation](test_image_transforms.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...meterized  from transformers.testing_utils import require_torch, require_vision from transformers.utils.import_ut...

[View in documentation](test_image_transforms.py_docs.md)

### `require_vision`

Occurrences: 6

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils.import_utils import is_to...

[View in documentation](test_image_transforms.py_docs.md)

### `resized_image`

Occurrences: 25

Context: ... = np.random.randint(0, 256, (3, 18, 97))         resized_image = resize(image, (3, 20))         self.assertEqual...

[View in documentation](test_image_transforms.py_docs.md)

### `return_numpy`

Occurrences: 2

Context: ...)          # Check PIL.Image.Image is returned if return_numpy=False         resized_image = resize(image, (30, ...

[View in documentation](test_image_transforms.py_docs.md)

### `rgb_image`

Occurrences: 11

Context: ...e moment, numpy images are returned as is         rgb_image = convert_to_rgb(image)         self.assertEqual(...

[View in documentation](test_image_transforms.py_docs.md)

### `rgb_to_id`

Occurrences: 3

Context: ...  normalize,         pad,         resize,         rgb_to_id,         to_channel_dimension_format,         to_...

[View in documentation](test_image_transforms.py_docs.md)

### `test_center_crop`

Occurrences: 1

Context: ...lized_image, expected_image, atol=1e-6))      def test_center_crop(self):         image = np.random.randint(0, 256, ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_center_to_corners_format`

Occurrences: 1

Context: ...ormat="channels_last"), expected_image))      def test_center_to_corners_format(self):         bbox_center = np.array([[10, 20, 4...

[View in documentation](test_image_transforms.py_docs.md)

### `test_convert_to_rgb`

Occurrences: 1

Context: ...         )         )      @require_vision     def test_convert_to_rgb(self):         # Test that an RGBA image is conve...

[View in documentation](test_image_transforms.py_docs.md)

### `test_corners_to_center_format`

Occurrences: 1

Context: ...ners_format(bbox_center)), bbox_center))      def test_corners_to_center_format(self):         bbox_corners = np.array([[8, 16, 1...

[View in documentation](test_image_transforms.py_docs.md)

### `test_flip_channel_order`

Occurrences: 1

Context: ...0], [255, 255, 255]]], dtype=np.uint8)))      def test_flip_channel_order(self):         # fmt: off         img_channels_fi...

[View in documentation](test_image_transforms.py_docs.md)

### `test_get_resize_output_image_size`

Occurrences: 1

Context: ...self.assertEqual(image.shape, (6, 4, 5))      def test_get_resize_output_image_size(self):         image = np.random.randint(0, 256, ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_id_to_rgb`

Occurrences: 1

Context: ...np.allclose(rgb_to_id(color), expected))      def test_id_to_rgb(self):         # test int input         self.asse...

[View in documentation](test_image_transforms.py_docs.md)

### `test_normalize`

Occurrences: 1

Context: ...tEqual(resized_image.shape, (4, 30, 40))      def test_normalize(self):         image = np.random.randint(0, 256, ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_pad`

Occurrences: 1

Context: ...np.allclose(id_to_rgb(id_array), color))      def test_pad(self):         # fmt: off         image = np.arra...

[View in documentation](test_image_transforms.py_docs.md)

### `test_resize`

Occurrences: 1

Context: ...rtEqual(resized_image.shape, (3, 3, 20))      def test_resize(self):         image = np.random.randint(0, 256, ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_rgb_to_id`

Occurrences: 1

Context: ...er_format(bbox_corners)), bbox_corners))      def test_rgb_to_id(self):         # test list input         rgb = [1...

[View in documentation](test_image_transforms.py_docs.md)

### `test_to_channel_dimension_format`

Occurrences: 1

Context: ...self.assertEqual(pil_image.size, (5, 4))      def test_to_channel_dimension_format(self):         # Test that function doesn't reord...

[View in documentation](test_image_transforms.py_docs.md)

### `test_to_pil_image`

Occurrences: 1

Context: ...nt8),         ]     )     @require_vision     def test_to_pil_image(self, name, image_shape, dtype):         image = ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_to_pil_image_from_float`

Occurrences: 1

Context: ...t64),         ]     )     @require_vision     def test_to_pil_image_from_float(self, name, image_shape, dtype):         image = ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_to_pil_image_from_mask`

Occurrences: 1

Context: ... to_pil_image(image)      @require_vision     def test_to_pil_image_from_mask(self):         # Make sure binary mask remains a ...

[View in documentation](test_image_transforms.py_docs.md)

### `test_to_pil_image_from_torch`

Occurrences: 1

Context: ...ue(np_img.max() == 1)      @require_torch     def test_to_pil_image_from_torch(self):         # channels first         image = t...

[View in documentation](test_image_transforms.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...meterized import parameterized  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_transforms.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 6

Context: ...  pad,         resize,         rgb_to_id,         to_channel_dimension_format,         to_pil_image,     )   def get_random_ima...

[View in documentation](test_image_transforms.py_docs.md)

### `to_pil_image`

Occurrences: 8

Context: ..._id,         to_channel_dimension_format,         to_pil_image,     )   def get_random_image(height, width, num_...

[View in documentation](test_image_transforms.py_docs.md)

### `torch`

Occurrences: 3

Context: ...n_available   if is_torch_available():     import torch  if is_vision_available():     import PIL.Image  ...

[View in documentation](test_image_transforms.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...ision_available():     import PIL.Image      from transformers.image_transforms import (         center_crop,         center_to_c...

[View in documentation](test_image_transforms.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... np from parameterized import parameterized  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_transforms.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils.import_utils import is_torch_available, is_vision_available   ...

[View in documentation](test_image_transforms.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np from parameterized import par...

[View in documentation](test_image_transforms.py_docs.md)

