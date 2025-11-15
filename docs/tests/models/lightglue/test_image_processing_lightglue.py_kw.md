# Keywords: test_image_processing_lightglue.py

**File**: `tests/models/lightglue/test_image_processing_lightglue.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `LightGlueImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class LightGlueImageProcessingTest(SuperGlueImageProcessingTest, unittest.TestCase):...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `LightGlueImageProcessingTester`

Occurrences: 2

Context: ...tensor(size):     return torch.rand(size)   class LightGlueImageProcessingTester(SuperGlueImageProcessingTester):     """Tester fo...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `LightGlueImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import LightGlueImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `LightGlueImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import LightGlueImageProcessorFast   def random_array(size):     return np.random.ra...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `LightGlueKeypointMatchingOutput`

Occurrences: 2

Context: ...ormers.models.lightglue.modeling_lightglue import LightGlueKeypointMatchingOutput  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `SuperGlueImageProcessingTest`

Occurrences: 2

Context: ...glue.test_image_processing_superglue import (     SuperGlueImageProcessingTest,     SuperGlueImageProcessingTester, ) from trans...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `SuperGlueImageProcessingTester`

Occurrences: 2

Context: ...ue import (     SuperGlueImageProcessingTest,     SuperGlueImageProcessingTester, ) from transformers.testing_utils import require...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...essingTest(SuperGlueImageProcessingTest, unittest.TestCase):     image_processing_class = LightGlueImageProc...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."""Tester for LightGlueImageProcessor"""      def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=6,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `do_grayscale`

Occurrences: 2

Context: ...       do_resize=True,         size=None,         do_grayscale=True,     ):         super().__init__(           ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `do_resize`

Occurrences: 2

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_grayscale=Tru...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = LightGlueImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `image_processing_class`

Occurrences: 1

Context: ...rGlueImageProcessingTest, unittest.TestCase):     image_processing_class = LightGlueImageProcessor if is_vision_available(...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `image_processor_tester`

Occurrences: 1

Context: ...lf) -> None:         super().setUp()         self.image_processor_tester = LightGlueImageProcessingTester(self) ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...    batch_size=6,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available   ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available   if is_torch_available():  ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available   if is_torch_available():     import numpy as np...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `matching_scores`

Occurrences: 1

Context: ... mask=mask, keypoints=keypoints, matches=matches, matching_scores=scores, prune=prune         )   @require_torch @r...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `max_number_keypoints`

Occurrences: 8

Context: ...atches between 50 keypoints per image."""         max_number_keypoints = 50         batch_size = len(pixel_values)      ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `max_resolution`

Occurrences: 2

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `min_resolution`

Occurrences: 2

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `modeling_lightglue`

Occurrences: 1

Context: ...ort torch      from transformers.models.lightglue.modeling_lightglue import LightGlueKeypointMatchingOutput  if is_vis...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...lf,         parent,         batch_size=6,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...n_available   if is_torch_available():     import numpy as np     import torch      from transformers.mod...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...)      def prepare_keypoint_matching_output(self, pixel_values):         """Prepare a fake output for the keypoi...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `prepare_keypoint_matching_output`

Occurrences: 1

Context: ... do_resize, size, do_grayscale         )      def prepare_keypoint_matching_output(self, pixel_values):         """Prepare a fake ou...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `random_array`

Occurrences: 1

Context: ...sformers import LightGlueImageProcessorFast   def random_array(size):     return np.random.randint(255, size=siz...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `random_number_matches`

Occurrences: 5

Context: ...dom.randint(10, max_number_keypoints)             random_number_matches = np.random.randint(5, min(random_number_keypoint...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `random_tensor`

Occurrences: 1

Context: ...   return np.random.randint(255, size=size)   def random_tensor(size):     return torch.rand(size)   class LightG...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...gTester, ) from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self) -> None:         super().setUp()         se...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `test_image_processing_superglue`

Occurrences: 1

Context: ...nse. import unittest  from tests.models.superglue.test_image_processing_superglue import (     SuperGlueImageProcessingTest,     Su...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...perGlueImageProcessingTester, ) from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `tests.models.superglue.test_image_processing_superglue`

Occurrences: 1

Context: ...itations under the License. import unittest  from tests.models.superglue.test_image_processing_superglue import (     SuperGlueImageProcessingTest,     Su...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `torch`

Occurrences: 18

Context: ...ch_available():     import numpy as np     import torch      from transformers.models.lightglue.modeling_...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...gTest,     SuperGlueImageProcessingTester, ) from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `transformers.models.lightglue.modeling_lightglue`

Occurrences: 1

Context: ...    import numpy as np     import torch      from transformers.models.lightglue.modeling_lightglue import LightGlueKeypointMatchingOutput  if is_vis...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...gTest,     SuperGlueImageProcessingTester, ) from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_lightglue.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...sions and # limitations under the License. import unittest  from tests.models.superglue.test_image_processin...

[View in documentation](test_image_processing_lightglue.py_docs.md)

