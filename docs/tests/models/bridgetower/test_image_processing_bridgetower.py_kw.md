# Keywords: test_image_processing_bridgetower.py

**File**: `tests/models/bridgetower/test_image_processing_bridgetower.py`
**Keywords extracted**: 67

---

## Keyword Index

### `BridgeTowerImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class BridgeTowerImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `BridgeTowerImageProcessingTester`

Occurrences: 2

Context: ...mers import BridgeTowerImageProcessorFast   class BridgeTowerImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `BridgeTowerImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import BridgeTowerImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `BridgeTowerImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import BridgeTowerImageProcessorFast   class BridgeTowerImageProcessingTester:     def...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Authors, The Microsoft Research Team Authors and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = BridgeTowerImagePr...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class BridgeTowerImageProcessingTester:     def __init__(         self,         parent,         do_resize:...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...0.27577711],         do_pad: bool = True,         batch_size=7,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: .../ 255,         do_normalize: bool = True,         do_center_crop: bool = True,         image_mean: float | list[fl...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...   rescale_factor: int | float = 1 / 255,         do_normalize: bool = True,         do_center_crop: bool = True...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...e = [0.26862954, 0.26130258, 0.27577711],         do_pad: bool = True,         batch_size=7,         min_r...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...e = None,         size_divisor: int = 32,         do_rescale: bool = True,         rescale_factor: int | float...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...f __init__(         self,         parent,         do_resize: bool = True,         size: dict[str, int] | None...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `encoding_fast`

Occurrences: 6

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `encoding_slow`

Occurrences: 6

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...height, width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...rtest_edge"], self.size["shortest_edge"]      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = BridgeTowerImageProcessorFast if is_torchvision...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `get_expected_values`

Occurrences: 2

Context: ...e_divisor": self.size_divisor,         }      def get_expected_values(self, image_inputs, batched=False):         retur...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_inputs`

Occurrences: 1

Context: ...sor,         }      def get_expected_values(self, image_inputs, batched=False):         return self.size["shorte...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...rue,         do_center_crop: bool = True,         image_mean: float | list[float] | None = [0.48145466, 0.4578...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processing`

Occurrences: 7

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processing_class`

Occurrences: 7

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = BridgeTowerImageProcessor if is_vision_availabl...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processor_list`

Occurrences: 1

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...codataset.org/val2017/000000039769.jpg"))         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_processor_tester`

Occurrences: 5

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = BridgeTowerImageProcessingTester(self)      @pr...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...ne = [0.48145466, 0.4578275, 0.40821073],         image_std: float | list[float] | None = [0.26862954, 0.2613...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...rt unittest  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ... batch_size=7,         min_resolution=30,         max_resolution=400,         num_channels=3,     ):         self....

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...o_pad: bool = True,         batch_size=7,         min_resolution=30,         max_resolution=400,         num_chann...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         num_channels=3,     ):         self.parent = parent         se...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `pixel_mask`

Occurrences: 4

Context: ...ssert_slow_fast_tensors_equivalence(encoding_slow.pixel_mask.float(), encoding_fast.pixel_mask.float())      @...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ssert_slow_fast_tensors_equivalence(encoding_slow.pixel_values, encoding_fast.pixel_values)         self._assert...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.max_resolution = max_resolution      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...nt = 32,         do_rescale: bool = True,         rescale_factor: int | float = 1 / 255,         do_normalize: boo...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...encoding_slow = image_processor_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...      self.size = size if size is not None else {"shortest_edge": 288}         self.size_divisor = size_divisor  ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `size_divisor`

Occurrences: 6

Context: ...      size: dict[str, int] | None = None,         size_divisor: int = 32,         do_rescale: bool = True,      ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_vision_available...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ations under the License.   import unittest  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_bridgetower.py_docs.md)

