# Keywords: test_image_processing_seggpt.py

**File**: `tests/models/seggpt/test_image_processing_seggpt.py`
**Keywords extracted**: 92

---

## Keyword Index

### `EduardoPacheco`

Occurrences: 2

Context: ...   )   def prepare_mask():     ds = load_dataset("EduardoPacheco/seggpt-example-data")["train"]     return ds[0]["...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ut  if is_vision_available():     from PIL import Image      from transformers import SegGptImageProcesso...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `SegGptImageProcessingTest`

Occurrences: 1

Context: ...ges, masks   @require_torch @require_vision class SegGptImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `SegGptImageProcessingTester`

Occurrences: 2

Context: ... transformers import SegGptImageProcessor   class SegGptImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `SegGptImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import SegGptImageProcessor   class SegGptImageProcessingTester:     def __in...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `SegGptImageSegmentationOutput`

Occurrences: 2

Context: ...transformers.models.seggpt.modeling_seggpt import SegGptImageSegmentationOutput  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SegGptImageProcess...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ssor   class SegGptImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...],             ]         )          torch.testing.assert_close(inputs.pixel_values[0, :, :3, :3], expected_pixel...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `check_two_colors`

Occurrences: 3

Context: ...  mask = (mask > 0).astype(np.uint8)          def check_two_colors(image, color1=(0, 0, 0), color2=(255, 255, 255)):...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...icense.  import unittest  import numpy as np from datasets import load_dataset  from transformers.testing_ut...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `do_convert_rgb`

Occurrences: 7

Context: ...None, prompt_masks=mask_rgb, return_tensors="pt", do_convert_rgb=False)          self.assertTrue((inputs_binary["p...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ..."])         )      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_batched_shape`

Occurrences: 3

Context: ...single_shape)          # Batched Examples         expected_batched_shape = [2, 3, image_size, image_size]          # Batch...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...            "size": self.size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_pixel_values`

Occurrences: 2

Context: ....3088, 2.3088]],             ]         )          expected_pixel_values = torch.tensor(             [                 [[1...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_post_processed_shape`

Occurrences: 2

Context: ... self.size["height"], self.size["width"]      def expected_post_processed_shape(self):         return self.size["height"] // 2, s...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_prompt_masks`

Occurrences: 2

Context: ....6291, 1.6291]],             ]         )          expected_prompt_masks = torch.tensor(             [                 [[-...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_prompt_pixel_values`

Occurrences: 2

Context: ...         )          # Verify pixel values         expected_prompt_pixel_values = torch.tensor(             [                 [[-...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_semantic_map_shape`

Occurrences: 2

Context: ... self.image_processor_tester.batch_size)          expected_semantic_map_shape = self.image_processor_tester.expected_post_proce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `expected_single_shape`

Occurrences: 3

Context: ...mage_size          # Single Mask Examples         expected_single_shape = [1, 3, image_size, image_size]          # Singl...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...    image_processor = self.image_processing_class.from_dict(self.image_processor_dict)         self.assertEqu...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...]          image_processor = SegGptImageProcessor.from_pretrained("BAAI/seggpt-vit-large")          inputs = image_...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `get_fake_image_segmentation_output`

Occurrences: 2

Context: ....size["height"] // 2, self.size["width"]      def get_fake_image_segmentation_output(self):         torch.manual_seed(42)         retu...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `get_palette`

Occurrences: 2

Context: ...rocessor_dict)         palette = image_processing.get_palette(num_labels)         self.assertEqual(len(palette)...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_processing`

Occurrences: 12

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_processing_class`

Occurrences: 8

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SegGptImageProcessor if is_vision_available() e...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_processor`

Occurrences: 22

Context: ...ge_processor_from_dict_with_kwargs(self):         image_processor = self.image_processing_class.from_dict(self.imag...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_processor_tester`

Occurrences: 6

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = SegGptImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_size`

Occurrences: 25

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `indices`

Occurrences: 1

Context: ...ls)          # Should only duplicate repeat class indices map, hence only (0,0,0) and (1,1,1)         mask_...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...f):         images, masks = prepare_img()         input_image = images[1]         prompt_image = images[0]     ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `inputs_binary`

Occurrences: 2

Context: ...   mask_rgb = mask_binary.convert("RGB")          inputs_binary = image_processor(images=None, prompt_masks=mask_...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `inputs_rgb`

Occurrences: 2

Context: ...t_masks=mask_binary, return_tensors="pt")         inputs_rgb = image_processor(images=None, prompt_masks=mask_...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...quire_vision, slow from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ke_image_segmentation_output(self):         torch.manual_seed(42)         return SegGptImageSegmentationOutput(...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `mask_binary`

Occurrences: 3

Context: ...image_processor = SegGptImageProcessor()          mask_binary = prepare_mask()         mask_rgb = mask_binary.c...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `mask_duplicated`

Occurrences: 2

Context: ...dices map, hence only (0,0,0) and (1,1,1)         mask_duplicated = image_processing.mask_to_rgb(mask)         # Ma...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `mask_painted`

Occurrences: 2

Context: ... we have colors (0,0,0) and (255,255,255)         mask_painted = image_processing.mask_to_rgb(mask, palette=pale...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `mask_rgb`

Occurrences: 2

Context: ...r()          mask_binary = prepare_mask()         mask_rgb = mask_binary.convert("RGB")          inputs_bina...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `mask_to_rgb`

Occurrences: 2

Context: ...1,1,1)         mask_duplicated = image_processing.mask_to_rgb(mask)         # Mask using palette, since only 1 ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `modeling_seggpt`

Occurrences: 1

Context: ...import torch      from transformers.models.seggpt.modeling_seggpt import SegGptImageSegmentationOutput  if is_visio...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...  def test_image_processor_palette(self):         num_labels = 3         image_processing = self.image_process...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...     )          torch.testing.assert_close(inputs.pixel_values[0, :, :3, :3], expected_pixel_values, rtol=1e-4, ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...output()         post_processed = image_processor.post_process_semantic_segmentation(outputs)          self.assertEqual(len(post_proce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `post_processed`

Occurrences: 3

Context: ...ster.get_fake_image_segmentation_output()         post_processed = image_processor.post_process_semantic_segmentat...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `pred_masks`

Occurrences: 1

Context: ...return SegGptImageSegmentationOutput(             pred_masks=torch.rand(self.batch_size, self.num_channels, se...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch      ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...ain"]     return ds[0]["mask"].convert("L")   def prepare_img():     ds = load_dataset("EduardoPacheco/seggpt-e...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prepare_mask`

Occurrences: 3

Context: ...y,             torchify=torchify,         )   def prepare_mask():     ds = load_dataset("EduardoPacheco/seggpt-e...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prompt_image`

Occurrences: 2

Context: ...are_img()         input_image = images[1]         prompt_image = images[0]         prompt_mask = masks[0]       ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prompt_images`

Occurrences: 1

Context: ...ssor(             images=input_image,             prompt_images=prompt_image,             prompt_masks=prompt_mas...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prompt_mask`

Occurrences: 2

Context: ...mages[1]         prompt_image = images[0]         prompt_mask = masks[0]          image_processor = SegGptImage...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prompt_masks`

Occurrences: 42

Context: ...     inputs_binary = image_processor(images=None, prompt_masks=mask_binary, return_tensors="pt")         inputs_...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `prompt_pixel_values`

Occurrences: 1

Context: ...   torch.testing.assert_close(             inputs.prompt_pixel_values[0, :, :3, :3], expected_prompt_pixel_values, rtol...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...d_dataset  from transformers.testing_utils import require_torch, require_vision, slow from transformers.utils imp...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow from transformers.utils import is_torch_ava...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ..._processor(images=None, prompt_masks=mask_binary, return_tensors="pt")         inputs_rgb = image_processor(images...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tTrue(hasattr(image_processing, "size"))      def test_image_processor_from_dict_with_kwargs(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_image_processor_palette`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_image_processor_palette(self):         num_labels = 3         image_proce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_mask_equivalence`

Occurrences: 1

Context: ... self.assertEqual(palette[0], (0, 0, 0))      def test_mask_equivalence(self):         image_processor = SegGptImageProce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_mask_to_rgb`

Occurrences: 1

Context: ...nputs_rgb["prompt_masks"]).all().item())      def test_mask_to_rgb(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_pixel_values`

Occurrences: 1

Context: ..., expected_semantic_map_shape)      @slow     def test_pixel_values(self):         images, masks = prepare_img()     ...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_post_processing_semantic_segmentation`

Occurrences: 1

Context: ...s(mask_painted, color2=(255, 255, 255)))      def test_post_processing_semantic_segmentation(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `test_prompt_mask_equivalence`

Occurrences: 1

Context: ...cted_prompt_masks, rtol=1e-4, atol=1e-4)      def test_prompt_mask_equivalence(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.testing_utils import require_torch, require_vision, slow from t...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `torch`

Occurrences: 13

Context: ...mage_inputs   if is_torch_available():     import torch      from transformers.models.seggpt.modeling_seg...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mpy as np from datasets import load_dataset  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `transformers.models.seggpt.modeling_seggpt`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.seggpt.modeling_seggpt import SegGptImageSegmentationOutput  if is_visio...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mpy as np from datasets import load_dataset  from transformers.testing_utils import require_torch, require_vision, slow from t...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...s import require_torch, require_vision, slow from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `unique_colors`

Occurrences: 4

Context: ...age.transpose(1, 2, 0).reshape(-1, 3)             unique_colors = np.unique(pixels, axis=0)             if len(un...

[View in documentation](test_image_processing_seggpt.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_image_processing_seggpt.py_docs.md)

