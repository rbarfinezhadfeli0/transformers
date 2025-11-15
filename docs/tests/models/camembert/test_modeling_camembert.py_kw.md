# Keywords: test_modeling_camembert.py

**File**: `tests/models/camembert/test_modeling_camembert.py`
**Keywords extracted**: 24

---

## Keyword Index

### `CamembertModel`

Occurrences: 3

Context: ...):     import torch      from transformers import CamembertModel   @require_torch @require_sentencepiece @require_...

[View in documentation](test_modeling_camembert.py_docs.md)

### `CamembertModelIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CamembertModelIntegrationTest(unittest.TestCase):     @slow     def test_output...

[View in documentation](test_modeling_camembert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_camembert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...zers class CamembertModelIntegrationTest(unittest.TestCase):     @slow     def test_output_embeds_base_model...

[View in documentation](test_modeling_camembert.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ds)[0][:, :3, :3].detach()          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_camembert.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...tModel.from_pretrained("almanach/camembert-base", attn_implementation="eager")         model.to(torch_device)          ...

[View in documentation](test_modeling_camembert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...t = model(input_ids)["last_hidden_state"]         expected_shape = torch.Size((1, 10, 768))         self.assertEqu...

[View in documentation](test_modeling_camembert.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ... # compare the actual values for a slice.         expected_slice = torch.tensor(             [[[-0.0254, 0.0235, 0...

[View in documentation](test_modeling_camembert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..._base_model(self):         model = CamembertModel.from_pretrained("almanach/camembert-base", attn_implementation="e...

[View in documentation](test_modeling_camembert.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...="eager")         model.to(torch_device)          input_ids = torch.tensor(             [[5, 121, 11, 660, 16...

[View in documentation](test_modeling_camembert.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...cense.  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_camembert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...no_grad():             output = model(input_ids)["last_hidden_state"]         expected_shape = torch.Size((1, 10, 768...

[View in documentation](test_modeling_camembert.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    )  # J'aime le camembert !         with torch.no_grad():             output = model(input_ids)["last_hi...

[View in documentation](test_modeling_camembert.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_modeling_camembert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_camembert.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_camembert.py_docs.md)

### `test_output_embeds_base_model`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_output_embeds_base_model(self):         model = CamembertModel.from_pretra...

[View in documentation](test_modeling_camembert.py_docs.md)

### `test_output_embeds_base_model_sdpa`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_output_embeds_base_model_sdpa(self):         input_ids = torch.tensor(         ...

[View in documentation](test_modeling_camembert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_camembert.py_docs.md)

### `torch`

Occurrences: 15

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import CamembertModel   @r...

[View in documentation](test_modeling_camembert.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_camembert.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_camembert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_camembert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_camembert.py_docs.md)

