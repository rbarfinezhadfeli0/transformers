# Keywords: test_image_processing_efficientloftr.py

**File**: `tests/models/efficientloftr/test_image_processing_efficientloftr.py`
**Keywords extracted**: 58

---

## Keyword Index

### `EfficientLoFTRImageProcessingTest`

Occurrences: 1

Context: ...es=scores)   @require_torch @require_vision class EfficientLoFTRImageProcessingTest(SuperGlueImageProcessingTest, unittest.TestCase):...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `EfficientLoFTRImageProcessingTester`

Occurrences: 2

Context: ...tensor(size):     return torch.rand(size)   class EfficientLoFTRImageProcessingTester(SuperGlueImageProcessingTester):     """Tester fo...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `EfficientLoFTRImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import EfficientLoFTRImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `EfficientLoFTRImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import EfficientLoFTRImageProcessorFast   def random_array(size):     return np.random.ra...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `KeypointMatchingOutput`

Occurrences: 2

Context: ...els.efficientloftr.modeling_efficientloftr import KeypointMatchingOutput  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `SuperGlueImageProcessingTest`

Occurrences: 2

Context: ...glue.test_image_processing_superglue import (     SuperGlueImageProcessingTest,     SuperGlueImageProcessingTester, ) from trans...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `SuperGlueImageProcessingTester`

Occurrences: 2

Context: ...ue import (     SuperGlueImageProcessingTest,     SuperGlueImageProcessingTester, ) from transformers.testing_utils import (     r...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...essingTest(SuperGlueImageProcessingTest, unittest.TestCase):     image_processing_class = EfficientLoFTRImag...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ster for EfficientLoFTRImageProcessor"""      def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=6,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `do_grayscale`

Occurrences: 2

Context: ...       do_resize=True,         size=None,         do_grayscale=True,     ):         super().__init__(           ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `do_resize`

Occurrences: 2

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_grayscale=Tru...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ...      # Create image pairs for speed test         dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `equal_resolution`

Occurrences: 1

Context: ... self.image_processor_tester.prepare_image_inputs(equal_resolution=False, torchify=False)         image_processor_sl...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = EfficientLoFTRImageProcessorFast if is_torchvis...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `fast_time`

Occurrences: 2

Context: ...r_fast(dummy_images, return_tensors="pt")         fast_time = time.time() - start_time          # Fast should...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `image_processing_class`

Occurrences: 3

Context: ...rGlueImageProcessingTest, unittest.TestCase):     image_processing_class = EfficientLoFTRImageProcessor if is_vision_avail...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `image_processor_dict`

Occurrences: 2

Context: ...ocessor_slow = self.image_processing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_p...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...s(equal_resolution=False, torchify=False)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...lf) -> None:         super().setUp()         self.image_processor_tester = EfficientLoFTRImageProcessingTester(self)      ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...    batch_size=6,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available   ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available   if is_torch_available():  ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available   if is_torch_available():     import torch      ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `matching_scores`

Occurrences: 1

Context: ...chingOutput(keypoints=keypoints, matches=matches, matching_scores=scores)   @require_torch @require_vision class Ef...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `max_number_keypoints`

Occurrences: 6

Context: ...atches between 50 keypoints per image."""         max_number_keypoints = 50         batch_size = len(pixel_values)      ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `max_resolution`

Occurrences: 2

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `min_resolution`

Occurrences: 2

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `modeling_efficientloftr`

Occurrences: 1

Context: ...orch      from transformers.models.efficientloftr.modeling_efficientloftr import KeypointMatchingOutput  if is_vision_avail...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...lf,         parent,         batch_size=6,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... the License. import time import unittest  import numpy as np  from tests.models.superglue.test_image_pro...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...)      def prepare_keypoint_matching_output(self, pixel_values):         """Prepare a fake output for the keypoi...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...       dummy_images = self.image_processor_tester.prepare_image_inputs(equal_resolution=False, torchify=False)         i...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `prepare_keypoint_matching_output`

Occurrences: 1

Context: ... do_resize, size, do_grayscale         )      def prepare_keypoint_matching_output(self, pixel_values):         """Prepare a fake ou...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `random_array`

Occurrences: 1

Context: ...ers import EfficientLoFTRImageProcessorFast   def random_array(size):     return np.random.randint(255, size=siz...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `random_number_matches`

Occurrences: 5

Context: ...dom.randint(10, max_number_keypoints)             random_number_matches = np.random.randint(5, min(random_number_keypoint...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `random_tensor`

Occurrences: 1

Context: ...   return np.random.randint(255, size=size)   def random_tensor(size):     return torch.rand(size)   class Effici...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...r, ) from transformers.testing_utils import (     require_torch,     require_vision, ) from transformers.utils im...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...           _ = image_processor_slow(dummy_images, return_tensors="pt")         slow_time = time.time() - start_tim...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self) -> None:         super().setUp()         se...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `slow_time`

Occurrences: 2

Context: ...r_slow(dummy_images, return_tensors="pt")         slow_time = time.time() - start_time          # Time fast p...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `start_time`

Occurrences: 4

Context: ...ssor_dict)          # Time slow processor         start_time = time.time()         for _ in range(10):        ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `test_fast_is_faster_than_slow`

Occurrences: 1

Context: ...s test needs a more deep investigation.")     def test_fast_is_faster_than_slow(self):         """Override the generic test since...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `test_image_processing_superglue`

Occurrences: 1

Context: ...  import numpy as np  from tests.models.superglue.test_image_processing_superglue import (     SuperGlueImageProcessingTest,     Su...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...oFTR requires image pairs."""         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...perGlueImageProcessingTester, ) from transformers.testing_utils import (     require_torch,     require_vision, )...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `tests.models.superglue.test_image_processing_superglue`

Occurrences: 1

Context: ...rt time import unittest  import numpy as np  from tests.models.superglue.test_image_processing_superglue import (     SuperGlueImageProcessingTest,     Su...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `time`

Occurrences: 9

Context: ...sions and # limitations under the License. import time import unittest  import numpy as np  from tests.m...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `torch`

Occurrences: 14

Context: ...n_available   if is_torch_available():     import torch      from transformers.models.efficientloftr.mode...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...gTest,     SuperGlueImageProcessingTester, ) from transformers.testing_utils import (     require_torch,     req...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `transformers.models.efficientloftr.modeling_efficientloftr`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.efficientloftr.modeling_efficientloftr import KeypointMatchingOutput  if is_vision_avail...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...gTest,     SuperGlueImageProcessingTester, ) from transformers.testing_utils import (     require_torch,     require_vision, )...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...t (     require_torch,     require_vision, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...limitations under the License. import time import unittest  import numpy as np  from tests.models.superglue....

[View in documentation](test_image_processing_efficientloftr.py_docs.md)

