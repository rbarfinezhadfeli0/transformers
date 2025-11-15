# Keywords: test_image_processing_lfm2_vl.py

**File**: `tests/models/lfm2_vl/test_image_processing_lfm2_vl.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `Image`

Occurrences: 3

Context: ...s   if is_vision_available():     from PIL import Image   if is_torch_available():     import torch      ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `Lfm2VlImageProcessingTest`

Occurrences: 1

Context: ...in images]   @require_torch @require_vision class Lfm2VlImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `Lfm2VlImageProcessingTester`

Occurrences: 2

Context: ..._vl_fast import find_closest_aspect_ratio   class Lfm2VlImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `Lfm2VlImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Lfm2VlImageProcessorFast         from transformers.models.lfm2_vl.image_pr...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     test_slow_image_processor = False     fast_...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...atio   class Lfm2VlImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_images=1, ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `do_image_splitting`

Occurrences: 5

Context: ...lution=1024,         downsample_factor=2,         do_image_splitting=False,         min_tiles=2,         max_tiles=10,...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 10

Context: ...olution=256,         max_resolution=1024,         downsample_factor=2,         do_image_splitting=False,         min_...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...darray)          # Test not batched input         encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `encoder_patch_size`

Occurrences: 18

Context: ..._tokens=64,         max_image_tokens=256,         encoder_patch_size=16,         tile_size=512,         max_pixels_tol...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...ce,         }      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         im...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `fast_image_processing_class`

Occurrences: 7

Context: ...tCase):     test_slow_image_processor = False     fast_image_processing_class = Lfm2VlImageProcessorFast if is_torchvision_avai...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `find_closest_aspect_ratio`

Occurrences: 3

Context: ...dels.lfm2_vl.image_processing_lfm2_vl_fast import find_closest_aspect_ratio   class Lfm2VlImageProcessingTester:     def __in...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_inputs`

Occurrences: 16

Context: ...ct)         # create random numpy tensors         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_processing`

Occurrences: 57

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_processing_class`

Occurrences: 2

Context: ...est_image_processor_properties(self):         for image_processing_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...ting a 512×512 image into tiles of size processor.image_processor.tile_size         image_processing = self.fast_im...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_processor_list`

Occurrences: 1

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_processor_tester`

Occurrences: 10

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Lfm2VlImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...tio(1.0, [(1, 1), (2, 1)], width=100, height=100, image_size=100)         self.assertEqual(result, (1, 1))    ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `max_image_tokens`

Occurrences: 8

Context: ...mbnail=True,         min_image_tokens=64,         max_image_tokens=256,         encoder_patch_size=16,         tile_...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `max_num_patches`

Occurrences: 8

Context: ...d_images.shape),             (1, image_processing.max_num_patches, 3 * image_processing.encoder_patch_size**2),    ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `max_pixels_tolerance`

Occurrences: 6

Context: ...der_patch_size=16,         tile_size=512,         max_pixels_tolerance=2.0,     ):         self.parent = parent         ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...num_images=1,         min_resolution=256,         max_resolution=1024,         downsample_factor=2,         do_ima...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `max_tiles`

Occurrences: 9

Context: ...age_splitting=False,         min_tiles=2,         max_tiles=10,         use_thumbnail=True,         min_image...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `min_image_tokens`

Occurrences: 8

Context: ...max_tiles=10,         use_thumbnail=True,         min_image_tokens=64,         max_image_tokens=256,         encoder...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    num_channels=3,         num_images=1,         min_resolution=256,         max_resolution=1024,         downsam...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `min_tiles`

Occurrences: 9

Context: ...ctor=2,         do_image_splitting=False,         min_tiles=2,         max_tiles=10,         use_thumbnail=Tr...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_images=1,         min_resolution=2...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         num_images=1,         min_resolution=256,         max_resolu...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...f.image_processor_dict)         rows, cols, _, _, num_patches = image_processing._get_grid_layout(             ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values         self.assertEqual(             tuple(encod...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._pixels_tolerance = max_pixels_tolerance      def prepare_image_processor_dict(self):         return {             "downsample_f...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values         self.assertEqual(     ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `sample_images`

Occurrences: 4

Context: ...equal_resolution=False, numpify=True)         for sample_images in image_inputs:             for image in sample_...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `smart_resize`

Occurrences: 1

Context: ...or_dict)         width, height = image_processing.smart_resize(             height=500,             width=300,  ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...        self.assertEqual(result, (1, 2))      def test_call_numpy(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ..._patch_size**2,             ),         )      def test_call_numpy_4_channels(self):         # Lfm2Vl always processes images a...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ..._patch_size**2,             ),         )      def test_call_pil(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ..._patch_size**2,             ),         )      def test_call_pytorch(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_find_closest_aspect_ratio`

Occurrences: 1

Context: ...lf.assertEqual(num_patches, rows * cols)      def test_find_closest_aspect_ratio(self):         # should pick (1,1) over (2,1) for...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_get_grid_layout`

Occurrences: 1

Context: ...ual(height % mod, 0)      @require_vision     def test_get_grid_layout(self):         # splitting a 512×512 image into t...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...ImageProcessingTestMixin, unittest.TestCase):     test_slow_image_processor = False     fast_image_processing_class = Lfm2VlI...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `test_smart_resize`

Occurrences: 1

Context: ..._pixels_tolerance"))      @require_vision     def test_smart_resize(self):         # verify that smart resize output ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `tile_size`

Occurrences: 11

Context: ...okens=256,         encoder_patch_size=16,         tile_size=512,         max_pixels_tolerance=2.0,     ):    ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mport Image   if is_torch_available():     import torch      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `transformers.models.lfm2_vl.image_processing_lfm2_vl_fast`

Occurrences: 1

Context: ...mers import Lfm2VlImageProcessorFast         from transformers.models.lfm2_vl.image_processing_lfm2_vl_fast import find_closest_aspect_ratio   class Lfm2VlIm...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

### `use_thumbnail`

Occurrences: 6

Context: ...       min_tiles=2,         max_tiles=10,         use_thumbnail=True,         min_image_tokens=64,         max_im...

[View in documentation](test_image_processing_lfm2_vl.py_docs.md)

