# Keywords: test_modeling_megatron_gpt2.py

**File**: `tests/models/megatron_gpt2/test_modeling_megatron_gpt2.py`
**Keywords extracted**: 20

---

## Keyword Index

### `GPT2LMHeadModel`

Occurrences: 2

Context: ...):     import torch      from transformers import GPT2LMHeadModel   @require_torch @require_sentencepiece @require_...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `MegatronGPT2IntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MegatronGPT2IntegrationTest(unittest.TestCase):     @slow     @unittest.skip(...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...nizers class MegatronGPT2IntegrationTest(unittest.TestCase):     @slow     @unittest.skip(reason="Model is n...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `expected_diag`

Occurrences: 2

Context: ...ssertEqual(output.shape, expected_shape)          expected_diag = torch.tensor(             [                 4.9...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...        output = model(input_ids).logits          expected_shape = torch.Size((1, 9, 50257))         self.assertEq...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...DIR"], directory)         model = GPT2LMHeadModel.from_pretrained(directory)         model.to(torch_device)        ...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...el.to(torch_device)         model.half()          input_ids = torch.tensor(             [[101, 7110, 1005, 10...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port os import unittest  from transformers import is_torch_available from transformers.testing_utils import require_se...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...  dtype=torch.long,         )          with torch.no_grad():             output = model(input_ids).logits  ...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_d...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device   if is_torch_...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device   if is_torch_available():   ...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...st.skip(reason="Model is not available.")     def test_inference_no_head(self):         directory = "nvidia/megatron-gpt2-...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `torch`

Occurrences: 7

Context: ...orch_device   if is_torch_available():     import torch      from transformers import GPT2LMHeadModel   @...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...cepiece, require_tokenizers, require_torch, slow, torch_device   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...der the License.  import os import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... limitations under the License.  import os import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_megatron_gpt2.py_docs.md)

