# Keywords: test_modeling_starcoder2.py

**File**: `tests/models/starcoder2/test_modeling_starcoder2.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...ort torch      from transformers import (         AutoTokenizer,         Starcoder2ForCausalLM,         Starcoder...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `BigCode`

Occurrences: 1

Context: ...# Copyright 2024 BigCode and The HuggingFace Inc. team. All rights reserve...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...der2Model,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class Starcoder2ModelTeste...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 BigCode and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Starcoder2 model."""  import unittest  import pyt...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `Starcoder2IntegrationTest`

Occurrences: 1

Context: ...elTester   @slow @require_torch_accelerator class Starcoder2IntegrationTest(unittest.TestCase):     def test_starcoder2_batch...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `Starcoder2ModelTest`

Occurrences: 1

Context: ...el_class = Starcoder2Model   @require_torch class Starcoder2ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `Starcoder2ModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class Starcoder2ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...s Starcoder2ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Starcoder2ModelTester ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...model_id, dtype=torch.float16, device_map="auto", attn_implementation="sdpa"         )         tokenizer = AutoTokenize...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Starcoder2Model   @require_torch class Starcode...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)         self.as...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...CausalLM,         Starcoder2Model,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...ained(             model_id, dtype=torch.float16, device_map="auto", attn_implementation="sdpa"         )     ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...put = model.generate(**inputs, max_new_tokens=40, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...model_id)         tokenizer.pad_token = tokenizer.eos_token          text = ["Hello my name is Younes and", "...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...t_text)      @require_flash_attn     @pytest.mark.flash_attn_test     def test_starcoder2_batched_generation_fa2(se...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...coder2-7b"          model = Starcoder2ForCausalLM.from_pretrained(             model_id, dtype=torch.float16, devic...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ... }         )         EXPECTED_TEXT = expectations.get_expectation()          model_id = "bigcode/starcoder2-7b"    ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `hello_name`

Occurrences: 5

Context: ...Hello World!'\n\n@app.route('/hello/<name>')\ndef hello_name(name):\n\treturn 'Hello %s!' % name\n\n@app",    ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `hello_world`

Occurrences: 9

Context: ... and I am currently working on",             "def hello_world():\n\treturn 'Hello World!'\n\n@app.route('/hello...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...est  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=40, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `model_id`

Occurrences: 12

Context: ...rn 'Hello %s!' % name\n\n@app",         ]         model_id = "bigcode/starcoder2-7b"          model = Starco...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Starcoder2ModelTester   @slow @require_torch_ac...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `output_text`

Occurrences: 8

Context: ...puts, max_new_tokens=40, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...nizer.from_pretrained(model_id)         tokenizer.pad_token = tokenizer.eos_token          text = ["Hello my ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rch Starcoder2 model."""  import unittest  import pytest  from transformers import BitsAndBytesConfig, is_...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...orCausalLM.from_pretrained(             model_id, quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...(     Expectations,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...hello_world():"]         inputs = tokenizer(text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT, out...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `test_starcoder2_batched_generation_4bit`

Occurrences: 1

Context: ..., output_text)      @require_bitsandbytes     def test_starcoder2_batched_generation_4bit(self):         expectations = Expectations(      ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `test_starcoder2_batched_generation_eager`

Occurrences: 1

Context: ....assertEqual(EXPECTED_TEXT, output_text)      def test_starcoder2_batched_generation_eager(self):         EXPECTED_TEXT = [             "Hel...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `test_starcoder2_batched_generation_fa2`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_starcoder2_batched_generation_fa2(self):         EXPECTED_TEXT = [             "Hel...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `test_starcoder2_batched_generation_sdpa`

Occurrences: 1

Context: ...coder2IntegrationTest(unittest.TestCase):     def test_starcoder2_batched_generation_sdpa(self):         EXPECTED_TEXT = [             "Hel...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...BytesConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `torch`

Occurrences: 4

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...2 model."""  import unittest  import pytest  from transformers import BitsAndBytesConfig, is_torch_available fro...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_starcoder2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...uite for the PyTorch Starcoder2 model."""  import unittest  import pytest  from transformers import BitsAndB...

[View in documentation](test_modeling_starcoder2.py_docs.md)

