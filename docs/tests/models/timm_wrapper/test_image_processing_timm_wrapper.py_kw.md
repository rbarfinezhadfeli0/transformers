# Keywords: test_image_processing_timm_wrapper.py

**File**: `tests/models/timm_wrapper/test_image_processing_timm_wrapper.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import TimmWrapperConfig, ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... super().setUp()         self.temp_dir = tempfile.TemporaryDirectory()         config = TimmWrapperConfig.from_pretrai...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ion class TimmWrapperImageProcessingTest(unittest.TestCase):     image_processing_class = TimmWrapperImagePr...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 2

Context: ...om PIL import Image      from transformers import TimmWrapperConfig, TimmWrapperImageProcessor   @require_torch @requ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `TimmWrapperImageProcessingTest`

Occurrences: 1

Context: ..._torch @require_vision @require_torchvision class TimmWrapperImageProcessingTest(unittest.TestCase):     image_processing_class = ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `TimmWrapperImageProcessor`

Occurrences: 10

Context: ...      from transformers import TimmWrapperConfig, TimmWrapperImageProcessor   @require_torch @require_vision @require_torchvi...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `batch_images`

Occurrences: 6

Context: ...(256, size=(256, 256, 3), dtype=np.uint8)         batch_images = [single_image, single_image, single_image]     ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `data_config`

Occurrences: 1

Context: ...        self.assertTrue(hasattr(image_processor, "data_config"))         self.assertTrue(hasattr(image_processo...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...self.temp_dir.name)          single_image = torch.from_numpy(np.random.randint(256, size=(3, 256, 256), dtype=...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...aryDirectory()         config = TimmWrapperConfig.from_pretrained("timm/resnet18.a1_in1k")         config.save_pret...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `image_processing_class`

Occurrences: 1

Context: ...rapperImageProcessingTest(unittest.TestCase):     image_processing_class = TimmWrapperImageProcessor if is_vision_availabl...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `image_processor`

Occurrences: 17

Context: ...anup()      def test_load_from_hub(self):         image_processor = TimmWrapperImageProcessor.from_pretrained("timm...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...on, require_vision from transformers.utils import is_torch_available, is_vision_available   if is_torch_available():  ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...License.  import tempfile import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...ge, single_image]          # single image         pixel_values = image_processor(single_image).pixel_values     ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ..._utils import require_torch, require_torchvision, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...retrained("timm/resnet18.a1_in1k")         config.save_pretrained(self.temp_dir.name)      def tearDown(self):     ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.temp_...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `single_image`

Occurrences: 15

Context: ...ssor.from_pretrained(self.temp_dir.name)          single_image = np.random.randint(256, size=(256, 256, 3), dtyp...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...nfig.save_pretrained(self.temp_dir.name)      def tearDown(self):         self.temp_dir.cleanup()      def t...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `temp_dir`

Occurrences: 8

Context: ...setUp(self):         super().setUp()         self.temp_dir = tempfile.TemporaryDirectory()         config = ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `test_image_processor_call_numpy`

Occurrences: 1

Context: ...tr(image_processor, "train_transforms"))      def test_image_processor_call_numpy(self):         image_processor = TimmWrapperImage...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `test_image_processor_call_pil`

Occurrences: 1

Context: ...al(pixel_values.shape, (3, 3, 224, 224))      def test_image_processor_call_pil(self):         image_processor = TimmWrapperImage...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `test_image_processor_call_tensor`

Occurrences: 1

Context: ...al(pixel_values.shape, (3, 3, 224, 224))      def test_image_processor_call_tensor(self):         image_processor = TimmWrapperImage...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...ge_processor, TimmWrapperImageProcessor)      def test_image_processor_properties(self):         image_processor = TimmWrapperImage...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `test_load_from_hub`

Occurrences: 1

Context: ...n(self):         self.temp_dir.cleanup()      def test_load_from_hub(self):         image_processor = TimmWrapperImage...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `test_load_from_local_dir`

Occurrences: 1

Context: ...ge_processor, TimmWrapperImageProcessor)      def test_load_from_local_dir(self):         image_processor = TimmWrapperImage...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `torch`

Occurrences: 2

Context: ...n_available   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `train_transforms`

Occurrences: 1

Context: ...        self.assertTrue(hasattr(image_processor, "train_transforms"))      def test_image_processor_call_numpy(self)...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torch...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torch_available, is_vision_available   ...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ations under the License.  import tempfile import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

### `val_transforms`

Occurrences: 1

Context: ...        self.assertTrue(hasattr(image_processor, "val_transforms"))         self.assertTrue(hasattr(image_processo...

[View in documentation](test_image_processing_timm_wrapper.py_docs.md)

