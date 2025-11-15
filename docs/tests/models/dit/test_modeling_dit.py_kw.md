# Keywords: test_modeling_dit.py

**File**: `tests/models/dit/test_modeling_dit.py`
**Keywords extracted**: 25

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import AutoImageProcessor   @require_torch @require_vision class DiTIntegra...

[View in documentation](test_modeling_dit.py_docs.md)

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...):     import torch      from transformers import AutoModelForImageClassification  if is_vision_available():     from transformers ...

[View in documentation](test_modeling_dit.py_docs.md)

### `DiTIntegrationTest`

Occurrences: 1

Context: ...eProcessor   @require_torch @require_vision class DiTIntegrationTest(unittest.TestCase):     @slow     def test_for_im...

[View in documentation](test_modeling_dit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_dit.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...@require_vision class DiTIntegrationTest(unittest.TestCase):     @slow     def test_for_image_classification...

[View in documentation](test_modeling_dit.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...type=torch.float,         )         torch.testing.assert_close(logits[0, :3], expected_slice, rtol=1e-4, atol=1e...

[View in documentation](test_modeling_dit.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ip")         model.to(torch_device)          from datasets import load_dataset          dataset = load_datas...

[View in documentation](test_modeling_dit.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...uts)             logits = outputs.logits          expected_shape = torch.Size((1, 16))         self.assertEqual(lo...

[View in documentation](test_modeling_dit.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(logits.shape, expected_shape)          expected_slice = torch.tensor(             [-0.4158, -0.4092, -0...

[View in documentation](test_modeling_dit.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...lf):         image_processor = AutoImageProcessor.from_pretrained("microsoft/dit-base-finetuned-rvlcdip")         m...

[View in documentation](test_modeling_dit.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ... def test_for_image_classification(self):         image_processor = AutoImageProcessor.from_pretrained("microsoft/d...

[View in documentation](test_modeling_dit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...cense.  import unittest  from transformers import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_dit.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...est  from transformers import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_dit.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...el.to(torch_device)          from datasets import load_dataset          dataset = load_dataset("nielsr/rvlcdip-d...

[View in documentation](test_modeling_dit.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_dit.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, require_vision, slow, torch_device   if is_torch...

[View in documentation](test_modeling_dit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device   if is_torch_available():   ...

[View in documentation](test_modeling_dit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...t("RGB")          inputs = image_processor(image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_dit.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_for_image_classification(self):         image_processor = AutoImageProcess...

[View in documentation](test_modeling_dit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_dit.py_docs.md)

### `torch`

Occurrences: 6

Context: ...orch_device   if is_torch_available():     import torch      from transformers import AutoModelForImageCl...

[View in documentation](test_modeling_dit.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...utils import require_torch, require_vision, slow, torch_device   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_dit.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_dit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_dit.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import is_torch_available, is_...

[View in documentation](test_modeling_dit.py_docs.md)

