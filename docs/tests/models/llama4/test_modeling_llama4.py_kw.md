# Keywords: test_modeling_llama4.py

**File**: `tests/models/llama4/test_modeling_llama4.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_llama4.py_docs.md)

### `Llama4IntegrationTest`

Occurrences: 1

Context: ...torch_large_accelerator @require_read_token class Llama4IntegrationTest(unittest.TestCase):     model_id = "meta-llama/Ll...

[View in documentation](test_modeling_llama4.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Llama4 model."""  import unittest  from transform...

[View in documentation](test_modeling_llama4.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...e_read_token class Llama4IntegrationTest(unittest.TestCase):     model_id = "meta-llama/Llama-4-Scout-17B-16...

[View in documentation](test_modeling_llama4.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...late(             self.messages_1, tokenize=True, add_generation_prompt=True, return_tensors="pt", return_dict=True      ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...et_expectation()          inputs = self.processor.apply_chat_template(             self.messages_1, tokenize=True, add_...

[View in documentation](test_modeling_llama4.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...to",             dtype=torch.float32,             attn_implementation="eager",         )      def setUp(self):         ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...ample=False)         output_text = self.processor.batch_decode(output, skip_special_tokens=True)          print(...

[View in documentation](test_modeling_llama4.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...  "meta-llama/Llama-4-Scout-17B-16E",             device_map="auto",             dtype=torch.float32,         ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ... self.model.generate(**inputs, max_new_tokens=30, do_sample=False)         output_text = self.processor.batch...

[View in documentation](test_modeling_llama4.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...       cls.model = Llama4ForConditionalGeneration.from_pretrained(             "meta-llama/Llama-4-Scout-17B-16E", ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_model_17b_16e_fp32(self):    ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ... fmt: skip         EXPECTED_TEXT = EXPECTED_TEXTS.get_expectation()          inputs = self.processor.apply_chat_tem...

[View in documentation](test_modeling_llama4.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_llama4.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...e)         output = self.model.generate(**inputs, max_new_tokens=30, do_sample=False)         output_text = self.p...

[View in documentation](test_modeling_llama4.py_docs.md)

### `model_id`

Occurrences: 1

Context: ...ass Llama4IntegrationTest(unittest.TestCase):     model_id = "meta-llama/Llama-4-Scout-17B-16E"      @classm...

[View in documentation](test_modeling_llama4.py_docs.md)

### `output_text`

Occurrences: 5

Context: ...puts, max_new_tokens=30, do_sample=False)         output_text = self.processor.batch_decode(output, skip_specia...

[View in documentation](test_modeling_llama4.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...om_pretrained("meta-llama/Llama-4-Scout-17B-16E", padding_side="left")          url = "https://huggingface.co/da...

[View in documentation](test_modeling_llama4.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_read_token,     require_torch_large_accelerator,     slow,  ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...tations,     cleanup,     require_read_token,     require_torch_large_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_llama4.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ... add_generation_prompt=True, return_tensors="pt", return_dict=True         ).to(device=torch_device, dtype=self...

[View in documentation](test_modeling_llama4.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ges_1, tokenize=True, add_generation_prompt=True, return_tensors="pt", return_dict=True         ).to(device=torch_...

[View in documentation](test_modeling_llama4.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  attn_implementation="eager",         )      def setUp(self):         self.processor = Llama4Processor.f...

[View in documentation](test_modeling_llama4.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: .../Llama-4-Scout-17B-16E"      @classmethod     def setUpClass(cls):         cls.model = Llama4ForConditionalGen...

[View in documentation](test_modeling_llama4.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...output_text = self.processor.batch_decode(output, skip_special_tokens=True)          print(output_text)         self.as...

[View in documentation](test_modeling_llama4.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...             ],             },         ]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llama4.py_docs.md)

### `test_model_17b_16e_batch`

Occurrences: 1

Context: ....assertEqual(output_text, EXPECTED_TEXT)      def test_model_17b_16e_batch(self):         inputs = self.processor.apply_chat...

[View in documentation](test_modeling_llama4.py_docs.md)

### `test_model_17b_16e_fp32`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model_17b_16e_fp32(self):         EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llama4.py_docs.md)

### `torch`

Occurrences: 3

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         Llama4For...

[View in documentation](test_modeling_llama4.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...   require_torch_large_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_llama4.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...e PyTorch Llama4 model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_llama4.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llama4.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ng suite for the PyTorch Llama4 model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_llama4.py_docs.md)

