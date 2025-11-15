# Keywords: test_image_processing_nougat.py

**File**: `tests/models/nougat/test_image_processing_nougat.py`
**Keywords extracted**: 102

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import NougatImageProcesso...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `NougatImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class NougatImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `NougatImageProcessingTester`

Occurrences: 2

Context: ...nsformers import NougatImageProcessorFast   class NougatImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `NougatImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import NougatImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `NougatImageProcessorFast`

Occurrences: 8

Context: ...ion_available():         from transformers import NougatImageProcessorFast   class NougatImageProcessingTester:     def __in...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...ub_download  from transformers.image_utils import SizeDict, load_image from transformers.testing_utils impor...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = NougatImageProcess...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Fast   class NougatImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `align_long_axis`

Occurrences: 6

Context: ...)                 aligned_image = image_processor.align_long_axis(image, size)                 self.assertEqual(ima...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `aligned_image`

Occurrences: 12

Context: ...lass(**self.image_processor_dict)                 aligned_image = image_processor.align_long_axis(image, size)   ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `array_equal`

Occurrences: 2

Context: ..._margin(image)                 self.assertTrue(np.array_equal(image, cropped_image))      def test_crop_margin_...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...e, return_tensors="pt")             torch.testing.assert_close(inputs["pixel_values"].mean(), torch.tensor(0.490...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... License.   import unittest from functools import cached_property  import numpy as np from huggingface_hub import h...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image_std = image_std         self.data_format = "channels_first"         self.input_data_format = "channels_first...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...sors="pt",                     input_data_format="channels_last",                     image_mean=(0.0, 0.0, 0.0, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `crop_margin`

Occurrences: 6

Context: ...)                 cropped_image = image_processor.crop_margin(image)                 self.assertTrue(torch.equa...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `cropped_image`

Occurrences: 8

Context: ...lass(**self.image_processor_dict)                 cropped_image = image_processor.crop_margin(image)             ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `data_format`

Occurrences: 3

Context: ...n         self.image_std = image_std         self.data_format = "channels_first"         self.input_data_format...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `do_align_long_axis`

Occurrences: 5

Context: ...    size=None,         do_thumbnail=True,         do_align_long_axis: bool = False,         do_pad=True,         do_no...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `do_crop_margin`

Occurrences: 5

Context: ...esolution=30,         max_resolution=400,         do_crop_margin=True,         do_resize=True,         size=None, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ..._axis: bool = False,         do_pad=True,         do_normalize: bool = True,         image_mean=[0.5, 0.5, 0.5],...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...        do_align_long_axis: bool = False,         do_pad=True,         do_normalize: bool = True,         ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...olution=400,         do_crop_margin=True,         do_resize=True,         size=None,         do_thumbnail=Tru...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `do_thumbnail`

Occurrences: 5

Context: ...       do_resize=True,         size=None,         do_thumbnail=True,         do_align_long_axis: bool = False,  ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `dummy_image`

Occurrences: 5

Context: ...42})      def test_expected_output(self):         dummy_image = self.image_processor_tester.prepare_dummy_image...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `encoded_images`

Occurrences: 4

Context: ...         # Test not batched input                 encoded_images = image_processor(                     image_inpu...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `encoding_fast`

Occurrences: 3

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ... return image      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `expected_cropped`

Occurrences: 5

Context: ... * 255         image[:, 45:55, 45:55] = 0         expected_cropped = image[:, 45:55, 45:55]         for image_proces...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `expected_output_image_shape`

Occurrences: 7

Context: ...  "image_std": self.image_std,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = NougatImageProcessorFast if is_torchvision_avai...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `fixtures_docvqa`

Occurrences: 2

Context: ...ownload(             repo_id="hf-internal-testing/fixtures_docvqa",             filename="nougat_pdf.png",         ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `from_numpy`

Occurrences: 7

Context: ...ImageProcessorFast:                 image = torch.from_numpy(image)                 image_processor = image_pr...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `functools`

Occurrences: 1

Context: ...tations under the License.   import unittest from functools import cached_property  import numpy as np from h...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...y  import numpy as np from huggingface_hub import hf_hub_download  from transformers.image_utils import SizeDict, l...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...s import cached_property  import numpy as np from huggingface_hub import hf_hub_download  from transformers.image_u...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_cropped_python`

Occurrences: 6

Context: ...lass(**self.image_processor_dict)                 image_cropped_python = image_processor.crop_margin(image)             ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...processor_tester.num_channels = 4                 image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ...=True,         do_normalize: bool = True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processing`

Occurrences: 7

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processing_class`

Occurrences: 39

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = NougatImageProcessor if is_vision_available() e...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processor`

Occurrences: 35

Context: ...ge_processor_dict()      @cached_property     def image_processor(self):         return self.image_processing_class...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processor_dict`

Occurrences: 22

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processor_list`

Occurrences: 10

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...codataset.org/val2017/000000039769.jpg"))         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_processor_tester`

Occurrences: 8

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = NougatImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ace_hub import hf_hub_download  from transformers.image_utils import SizeDict, load_image from transformers.tes...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `input_data_format`

Occurrences: 3

Context: ... self.data_format = "channels_first"         self.input_data_format = "channels_first"      def prepare_image_process...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...d  from transformers.image_utils import SizeDict, load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_crop_margin=True,         do_resi...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_crop_m...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `nougat_pdf`

Occurrences: 2

Context: ...l-testing/fixtures_docvqa",             filename="nougat_pdf.png",             repo_type="dataset",           ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...est from functools import cached_property  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...")             torch.testing.assert_close(inputs["pixel_values"].mean(), torch.tensor(0.4906), rtol=1e-3, atol=1...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `prepare_dummy_image`

Occurrences: 2

Context: ... self.size["height"], self.size["width"]      def prepare_dummy_image(self):         revision = "ec57bf8c8b1653a209c13f...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `prepare_dummy_np_image`

Occurrences: 2

Context: ...qual((3, 100, 200), aligned_image.shape)      def prepare_dummy_np_image(self):         revision = "ec57bf8c8b1653a209c13f...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...elf.input_data_format = "channels_first"      def prepare_image_processor_dict(self):         return {             "do_crop_marg...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `reducing_gap`

Occurrences: 1

Context: ...n usual tolerance because the slow processor uses reducing_gap=2.0 during resizing.         torch.testing.assert...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ..."         filepath = hf_hub_download(             repo_id="hf-internal-testing/fixtures_docvqa",           ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...           filename="nougat_pdf.png",             repo_type="dataset",             revision=revision,        ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...            inputs = image_processor(dummy_image, return_tensors="pt")             torch.testing.assert_close(inpu...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_align_long_axis_data_format`

Occurrences: 1

Context: ...qual((3, 200, 100), aligned_image.shape)      def test_align_long_axis_data_format(self):         image = np.uint8(np.ones((3, 100, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_align_long_axis_no_rotation`

Occurrences: 1

Context: ..._equal(expected_cropped, cropped_image))      def test_align_long_axis_no_rotation(self):         image = np.uint8(np.ones((3, 100, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_align_long_axis_with_rotation`

Occurrences: 1

Context: ...tEqual(image.shape, aligned_image.shape)      def test_align_long_axis_with_rotation(self):         image = np.uint8(np.ones((3, 200, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...mean(), 237.43881150708458, delta=0.001)      def test_call_numpy_4_channels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_crop_margin_all_white`

Occurrences: 1

Context: ...ch.tensor(0.4906), rtol=1e-3, atol=1e-3)      def test_crop_margin_all_white(self):         image = np.uint8(np.ones((3, 100, ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_crop_margin_centered_black_square`

Occurrences: 1

Context: ...ue(np.array_equal(image, cropped_image))      def test_crop_margin_centered_black_square(self):         image = np.ones((3, 100, 100), dty...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_crop_margin_equality_cv2_python`

Occurrences: 1

Context: ...eturn np.array(image).transpose(2, 0, 1)      def test_crop_margin_equality_cv2_python(self):         image = self.prepare_dummy_np_imag...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_expected_output`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_expected_output(self):         dummy_image = self.image_processor...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "image_std"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ..._equivalence_batched(self):         pass      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...ed_output_image_shape)                 )      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...   @unittest.skip(reason="FIXME: @yoni.")     def test_slow_fast_equivalence_batched(self):         pass      def test_image_processor...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ils import SizeDict, load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `torch`

Occurrences: 18

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...from huggingface_hub import hf_hub_download  from transformers.image_utils import SizeDict, load_image from tran...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers.image_utils import SizeDict, load_image from transformers.tes...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers.image_utils import SizeDict, load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest from functools import cached_property  import num...

[View in documentation](test_image_processing_nougat.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_nougat.py_docs.md)

