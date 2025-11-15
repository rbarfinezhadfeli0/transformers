# Keywords: test_image_processing_fuyu.py

**File**: `tests/models/fuyu/test_image_processing_fuyu.py`
**Keywords extracted**: 137

---

## Keyword Index

### `FuyuImageProcessingTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class FuyuImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `FuyuImageProcessor`

Occurrences: 2

Context: ...):     import torch      from transformers import FuyuImageProcessor, FuyuImageProcessorFast  if is_vision_available()...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `FuyuImageProcessorFast`

Occurrences: 2

Context: ...     from transformers import FuyuImageProcessor, FuyuImageProcessorFast  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `FuyuImageProcessorTest`

Occurrences: 1

Context: ..._torch @require_vision @require_torchvision class FuyuImageProcessorTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `Image`

Occurrences: 7

Context: ...st  if is_vision_available():     from PIL import Image   class FuyuImageProcessingTester:     def __init...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 3

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin   if is_torch_available() and is_vision_available...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...ort version  from transformers.image_utils import SizeDict from transformers.testing_utils import (     requ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...eProcessorTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = FuyuImageProcessor...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... Image   class FuyuImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ....shape, patches_slow.shape)         torch.testing.assert_close(patches_fast, patches_slow, rtol=1e-4, atol=1e-4)...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...f __init__(         self,         parent,         batch_size=3,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...,         size=None,         do_pad=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_pad=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,         rescale_factor=1 / 255,         pat...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_pad=True,    ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ... of the image processors is not defined")         dummy_image = Image.open(             io.BytesIO(            ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `encoded_images`

Occurrences: 18

Context: ...assertIsInstance(image, Image.Image)              encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `equal_resolution`

Occurrences: 6

Context: ...ze,         }      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         ""...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `expected_num_patches`

Occurrences: 2

Context: ...batch_size, channels, height, width)              expected_num_patches = image_processor.get_num_patches(image_height=he...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...age_inputs]          return image_inputs      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `fast_image_processing_class`

Occurrences: 19

Context: ...  image_processing_class = FuyuImageProcessor     fast_image_processing_class = FuyuImageProcessorFast      # Skip tests that e...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `fast_img`

Occurrences: 2

Context: ...# Compare each image tensor         for slow_img, fast_img in zip(encoding_slow.images, encoding_fast.images...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...essor_fast.pad([small_image], pad_size=size_dict, fill_value=1.0)[0]         self.assertEqual(padded.shape[1],...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...images.cocodataset.org/val2017/000000039769.jpg", follow_redirects=True).content             )         )         ima...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...   if torchify:             image_inputs = [torch.from_numpy(img) for img in image_inputs]          return ima...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `get_num_patches`

Occurrences: 1

Context: ...           expected_num_patches = image_processor.get_num_patches(image_height=height, image_width=width)          ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...import io import unittest  import httpx import numpy as np import pytest from packaging i...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_height`

Occurrences: 1

Context: ...ted_num_patches = image_processor.get_num_patches(image_height=height, image_width=width)             patches_fi...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_input`

Occurrences: 8

Context: ... height = 300             width = 300             image_input = torch.rand(batch_size, channels, height, width)...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_input_ids`

Occurrences: 2

Context: ...rtIn("images", result)             self.assertIn("image_input_ids", result)             self.assertIn("image_patche...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_inputs`

Occurrences: 19

Context: ...sting"""         if equal_resolution:             image_inputs = [                 np.random.randint(           ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...  do_pad=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_newline_id`

Occurrences: 1

Context: ...        image_placeholder_id=100,                 image_newline_id=101,                 variable_sized=True,        ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_patch_indices_per_batch`

Occurrences: 1

Context: ...mage_patches", result)             self.assertIn("image_patch_indices_per_batch", result)             self.assertIn("image_patch_...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_patch_indices_per_subsequence`

Occurrences: 1

Context: ...es_per_batch", result)             self.assertIn("image_patch_indices_per_subsequence", result)              # Check batch structure   ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_patches`

Occurrences: 2

Context: ...ge_input_ids", result)             self.assertIn("image_patches", result)             self.assertIn("image_patch_...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_placeholder_id`

Occurrences: 1

Context: ...mage_unpadded_w=image_unpadded_w,                 image_placeholder_id=100,                 image_newline_id=101,       ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_present`

Occurrences: 3

Context: ...ch_size, subseq_size, channels, 180, 360)         image_present = torch.ones(batch_size, subseq_size, dtype=torch...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processing`

Occurrences: 9

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processing_class`

Occurrences: 31

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = FuyuImageProcessor     fast_image_processing_cl...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processor`

Occurrences: 30

Context: ...0, 255, (3, 224, 224), dtype=torch.uint8)         image_processor = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processor_dict`

Occurrences: 26

Context: ...er = FuyuImageProcessingTester(self)         self.image_processor_dict = self.image_processor_tester.prepare_image_proce...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processor_fast`

Occurrences: 13

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processor_list`

Occurrences: 16

Context: ...pare_image_processor_dict()          # Initialize image_processor_list (from ImageProcessingTestMixin)         image_pro...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...cts=True).content             )         )         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_processor_tester`

Occurrences: 9

Context: ...t_dtype = None      def setUp(self):         self.image_processor_tester = FuyuImageProcessingTester(self)         self.im...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_scale_factors`

Occurrences: 2

Context: ...added_widths", result)             self.assertIn("image_scale_factors", result)              self.assertEqual(len(resul...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=3,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,        ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_unpadded_h`

Occurrences: 3

Context: ...atch_size, subseq_size, dtype=torch.bool)         image_unpadded_h = torch.tensor([[180], [180]])         image_unpa...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_unpadded_heights`

Occurrences: 2

Context: ...rtIn("images", result)             self.assertIn("image_unpadded_heights", result)             self.assertIn("image_unpadd...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_unpadded_w`

Occurrences: 3

Context: ...unpadded_h = torch.tensor([[180], [180]])         image_unpadded_w = torch.tensor([[360], [360]])          for image...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_unpadded_widths`

Occurrences: 2

Context: ...dded_heights", result)             self.assertIn("image_unpadded_widths", result)             self.assertIn("image_scale_...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ... from packaging import version  from transformers.image_utils import SizeDict from transformers.testing_utils i...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `image_width`

Occurrences: 1

Context: ...ge_processor.get_num_patches(image_height=height, image_width=width)             patches_final = image_processo...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...self.image_processor_dict)          if torch.cuda.is_available():             result_cuda = image_processor_fast...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `max_resolution`

Occurrences: 6

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `mean_atol`

Occurrences: 1

Context: ...tput_compiled.images[0][0], atol=1e-4, rtol=1e-4, mean_atol=1e-5         )      def test_image_processor_prop...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `min_resolution`

Occurrences: 4

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=3,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import io import unittest  import httpx import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...sertTrue(torch.allclose(padded[:, 100:, :], torch.ones_like(padded[:, 100:, :])))         self.assertTrue(tor...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...mport httpx import numpy as np import pytest from packaging import version  from transformers.image_utils imp...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `pad_size`

Occurrences: 1

Context: ... padded = image_processor_fast.pad([small_image], pad_size=size_dict, fill_value=1.0)[0]         self.assert...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...ale=True,         rescale_factor=1 / 255,         patch_size=None,     ):         size = size if size is not N...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `patches_fast`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          patches_fast = processor_fast.patchify_image(image=image_input...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `patches_final`

Occurrences: 2

Context: ...age_height=height, image_width=width)             patches_final = image_processor.patchify_image(image=image_inpu...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `patches_slow`

Occurrences: 3

Context: ...or_fast.patchify_image(image=image_input)         patches_slow = processor_slow.patchify_image(image=image_input...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `patchify_image`

Occurrences: 4

Context: ...     def test_patches(self):         """Test that patchify_image produces the expected number of patches."""      ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...uImageProcessorFast      # Skip tests that expect pixel_values output     test_cast_dtype = None      def setUp(...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `prepare_image_inputs`

Occurrences: 5

Context: ..."patch_size": self.patch_size,         }      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torc...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...tor         self.patch_size = patch_size      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `preprocess_with_tokenizer_info`

Occurrences: 2

Context: ...rocess_with_tokenizer_info(self):         """Test preprocess_with_tokenizer_info functionality."""         batch_size = 2         ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `processor_slow`

Occurrences: 2

Context: ...and(batch_size, channels, height, width)          processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `pytest`

Occurrences: 2

Context: ... unittest  import httpx import numpy as np import pytest from packaging import version  from transformers....

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...Dict from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torchvision,     require_vision,    ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torchvision,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...e_torch_accelerator,     require_torchvision,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...[0.5, 0.5, 0.5],         do_rescale=True,         rescale_factor=1 / 255,         patch_size=None,     ):         ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `result_cpu`

Occurrences: 2

Context: ...t_cuda.images[0][0].device.type, "cuda")          result_cpu = image_processor_fast.preprocess(sample_image, d...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `result_cuda`

Occurrences: 2

Context: ...        if torch.cuda.is_available():             result_cuda = image_processor_fast.preprocess(sample_image, d...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt")             self.assertIn("images", encoded...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `sample_image`

Occurrences: 15

Context: ...size maintains aspect ratio correctly."""         sample_image = np.zeros((450, 210, 3), dtype=np.uint8)        ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `sample_image_pil`

Occurrences: 4

Context: ...= np.zeros((450, 210, 3), dtype=np.uint8)         sample_image_pil = Image.fromarray(sample_image)          for imag...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `sample_tensor`

Occurrences: 2

Context: ...ng_class(**self.image_processor_dict)             sample_tensor = torch.from_numpy(sample_image).permute(2, 0, 1)...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `scaled_image`

Occurrences: 6

Context: ...ng_class(**self.image_processor_dict)             scaled_image = image_processor.resize(sample_image, size=self....

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...values output     test_cast_dtype = None      def setUp(self):         self.image_processor_tester = Fuyu...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `size_dict`

Occurrences: 6

Context: ...mple_image).permute(2, 0, 1).float()              size_dict = SizeDict(                 height=self.image_pro...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `slow_img`

Occurrences: 2

Context: ...          # Compare each image tensor         for slow_img, fast_img in zip(encoding_slow.images, encoding_f...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `small_image`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          small_image = torch.rand(3, 100, 100)         size_dict = Siz...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `subseq_size`

Occurrences: 3

Context: ... functionality."""         batch_size = 2         subseq_size = 1         channels = 3         image_input = to...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_apply_transformation_numpy`

Occurrences: 1

Context: ...f.assertEqual(scaled_image.shape[2], 84)      def test_apply_transformation_numpy(self):         """Test preprocessing with numpy i...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_apply_transformation_pil`

Occurrences: 1

Context: ...rtEqual(transformed_image.shape[2], 360)      def test_apply_transformation_pil(self):         """Test preprocessing with PIL inp...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_batch_processing`

Occurrences: 1

Context: ...qual(len(result.image_scale_factors), 1)      def test_batch_processing(self):         """Test processing multiple images...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ... self.image_processor_tester.batch_size)      def test_call_numpy(self):         """Override to handle Fuyu's custo...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... self.image_processor_tester.batch_size)      def test_call_numpy_4_channels(self):         """Skip this test as Fuyu doesn't ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...ge_processor_list = image_processor_list      def test_call_pil(self):         """Override to handle Fuyu's custo...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ... self.image_processor_tester.batch_size)      def test_call_pytorch(self):         """Override to handle Fuyu's custo...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_cast_dtype`

Occurrences: 1

Context: ... # Skip tests that expect pixel_values output     test_cast_dtype = None      def setUp(self):         self.image_p...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_device_handling_fast`

Occurrences: 1

Context: ...l(len(result.image_patches), batch_size)      def test_device_handling_fast(self):         """Test that fast processor can ha...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_do_not_resize_if_smaller`

Occurrences: 1

Context: ...ult_cpu.images[0][0].device.type, "cpu")      def test_do_not_resize_if_smaller(self):         """Test that images smaller than t...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_fast_image_processor`

Occurrences: 8

Context: ...pend(self.image_processing_class)         if self.test_fast_image_processor and self.fast_image_processing_class:            ...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin   if is_torch_ava...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...e-4, rtol=1e-4, mean_atol=1e-5         )      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_pad_image_fast`

Occurrences: 1

Context: ...  self.assertEqual(img[0].shape[2], 360)      def test_pad_image_fast(self):         """Test that padding works correct...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_patches`

Occurrences: 1

Context: ...(hasattr(image_processor, "patch_size"))      def test_patches(self):         """Test that patchify_image produc...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_patches_match_slow_fast`

Occurrences: 1

Context: ...es_final.shape[1], expected_num_patches)      def test_patches_match_slow_fast(self):         """Test that fast processor produc...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_preprocess_output_structure`

Occurrences: 1

Context: ...rtEqual(transformed_image.shape[2], 360)      def test_preprocess_output_structure(self):         """Test that preprocess returns co...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_preprocess_with_tokenizer_info`

Occurrences: 1

Context: ...], torch.ones_like(padded[:, :, 100:])))      def test_preprocess_with_tokenizer_info(self):         """Test preprocess_with_tokenizer_...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_scale_to_target_aspect_ratio`

Occurrences: 1

Context: ...ast, patches_slow, rtol=1e-4, atol=1e-4)      def test_scale_to_target_aspect_ratio(self):         """Test that resize maintains aspe...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...r is designed for 3-channel RGB images")      def test_slow_fast_equivalence(self):         """Override to handle Fuyu's custo...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...mages[0][0], encoding_fast.images[0][0])      def test_slow_fast_equivalence_batched(self):         """Override to handle Fuyu's custo...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `test_slow_image_processor`

Occurrences: 5

Context: ...        image_processor_list = []         if self.test_slow_image_processor and self.image_processing_class:             imag...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers.image_utils import SizeDict from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `torch`

Occurrences: 25

Context: ...available() and is_vision_available():     import torch      from transformers import FuyuImageProcessor,...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...re_torchvision,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `transformed_image`

Occurrences: 6

Context: ...ng_class(**self.image_processor_dict)             transformed_image = image_processor.preprocess(sample_image).images...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import pytest from packaging import version  from transformers.image_utils import SizeDict from transformers.tes...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `transformers.image_utils`

Occurrences: 2

Context: ...import pytest from packaging import version  from transformers.image_utils import SizeDict from transformers.testing_utils i...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers.image_utils import SizeDict from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import io import unittest  import httpx import numpy as np import pytest fr...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `variable_sized`

Occurrences: 1

Context: ...            image_newline_id=101,                 variable_sized=True,             )              # Check output s...

[View in documentation](test_image_processing_fuyu.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers.image_utils import SizeDict fr...

[View in documentation](test_image_processing_fuyu.py_docs.md)

