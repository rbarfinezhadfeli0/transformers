# Keywords: test_image_processing_poolformer.py

**File**: `tests/models/poolformer/test_image_processing_poolformer.py`
**Keywords extracted**: 46

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessingNoCropPctTest`

Occurrences: 1

Context: ...dth": 84})   @require_torch @require_vision class PoolFormerImageProcessingNoCropPctTest(PoolFormerImageProcessingTest):     def setUp(sel...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessingTest`

Occurrences: 2

Context: ...         )   @require_torch @require_vision class PoolFormerImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessingTester`

Occurrences: 3

Context: ...rmers import PoolFormerImageProcessorFast   class PoolFormerImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import PoolFormerImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import PoolFormerImageProcessorFast   class PoolFormerImageProcessingTester:     def ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PoolFormerImagePro...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class PoolFormerImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `crop_pct`

Occurrences: 7

Context: ..._and_center_crop=True,         size=None,         crop_pct=0.9,         crop_size=None,         do_normalize...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ...         size=None,         crop_pct=0.9,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...    crop_pct=0.9,         crop_size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `do_resize_and_center_crop`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize_and_center_crop=True,         size=None,         crop_pct=0.9,   ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  "image_std": self.image_std,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = PoolFormerImageProcessorFast if is_torchvision_...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...rop_size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_processing`

Occurrences: 7

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_processing_class`

Occurrences: 6

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PoolFormerImageProcessor if is_vision_available...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_processor_tester`

Occurrences: 3

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = PoolFormerImageProcessingTester(self)      @pro...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         do_resize_and_center_crop=True,     ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "size": self....

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `setUp`

Occurrences: 4

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...):         size = size if size is not None else {"shortest_edge": 30}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "image_std"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... the License.  import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_poolformer.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_poolformer.py_docs.md)

