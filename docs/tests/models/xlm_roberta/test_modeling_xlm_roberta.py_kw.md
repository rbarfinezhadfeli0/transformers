# Keywords: test_modeling_xlm_roberta.py

**File**: `tests/models/xlm_roberta/test_modeling_xlm_roberta.py`
**Keywords extracted**: 28

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rch class XLMRobertaModelIntegrationTest(unittest.TestCase):     @slow     def test_xlm_roberta_base(self): ...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `XLMRobertaModel`

Occurrences: 4

Context: ...):     import torch      from transformers import XLMRobertaModel   @require_sentencepiece @require_tokenizers @req...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `XLMRobertaModelIntegrationTest`

Occurrences: 1

Context: ...ncepiece @require_tokenizers @require_torch class XLMRobertaModelIntegrationTest(unittest.TestCase):     @slow     def test_xlm_ro...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...ues for a slice of last dim         torch.testing.assert_close(output[:, :, -1], expected_output_values_last_dim...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...el.from_pretrained("FacebookAI/xlm-roberta-base", attn_implementation="eager")         input_ids = torch.tensor([[0, 58...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...pected_output_shape = torch.Size((1, 12, 768))  # batch_size, sequence_length, embedding_vector_dim         ex...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `embedding_vector_dim`

Occurrences: 3

Context: ...ize((1, 12, 768))  # batch_size, sequence_length, embedding_vector_dim         expected_output_values_last_dim = torch.t...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `expected_output_shape`

Occurrences: 6

Context: ...og is cute and lives in the garden house          expected_output_shape = torch.Size((1, 12, 768))  # batch_size, sequenc...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `expected_output_values_last_dim`

Occurrences: 8

Context: ...ze, sequence_length, embedding_vector_dim         expected_output_values_last_dim = torch.tensor(             [[-0.0101, 0.1218, -0...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `extract_features`

Occurrences: 2

Context: ...        #  expected_output_values_last_dim = xlmr.extract_features(input_ids[0])[:, :, -1]         with torch.no_gra...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...berta_base(self):         model = XLMRobertaModel.from_pretrained("FacebookAI/xlm-roberta-base", attn_implementatio...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...berta-base", attn_implementation="eager")         input_ids = torch.tensor([[0, 581, 10269, 83, 99942, 136, 6...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ense.   import unittest  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...no_grad():             output = model(input_ids)["last_hidden_state"].detach()         self.assertEqual(output.shape,...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...atures(input_ids[0])[:, :, -1]         with torch.no_grad():             output = model(input_ids)["last_hi...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     slow, )   if is_torch_ava...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, )   if is_torch_available():     impor...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...t_shape = torch.Size((1, 12, 768))  # batch_size, sequence_length, embedding_vector_dim         expected_output_val...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `test_xlm_roberta_base`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_xlm_roberta_base(self):         model = XLMRobertaModel.from_pretr...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `test_xlm_roberta_base_sdpa`

Occurrences: 1

Context: ...t_values_last_dim, rtol=1e-3, atol=1e-3)      def test_xlm_roberta_base_sdpa(self):         input_ids = torch.tensor([[0, 581,...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `test_xlm_roberta_large`

Occurrences: 1

Context: ...ast_dim, rtol=1e-3, atol=1e-3)      @slow     def test_xlm_roberta_large(self):         model = XLMRobertaModel.from_pretr...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `torch`

Occurrences: 18

Context: ...    slow, )   if is_torch_available():     import torch      from transformers import XLMRobertaModel   @...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ations under the License.   import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_xlm_roberta.py_docs.md)

