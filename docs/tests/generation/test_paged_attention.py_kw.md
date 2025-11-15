# Keywords: test_paged_attention.py

**File**: `tests/generation/test_paged_attention.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...ed import parameterized  from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig from transformer...

[View in documentation](test_paged_attention.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...d  from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig from transformers.testing_utils...

[View in documentation](test_paged_attention.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig from transformers.testing_utils import require_fl...

[View in documentation](test_paged_attention.py_docs.md)

### `TestBatchGeneration`

Occurrences: 1

Context: ...slow @require_flash_attn @require_torch_gpu class TestBatchGeneration(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_paged_attention.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...uire_torch_gpu class TestBatchGeneration(unittest.TestCase):     @classmethod     def setUpClass(cls):      ...

[View in documentation](test_paged_attention.py_docs.md)

### `attn_impl`

Occurrences: 10

Context: ...  )     def test_generate_batch_consistency(self, attn_impl, num_blocks, block_size, max_batch_tokens):      ...

[View in documentation](test_paged_attention.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...ize, max_batch_tokens):         self.model.config.attn_implementation = attn_impl          generation_config = Generati...

[View in documentation](test_paged_attention.py_docs.md)

### `batch_inputs`

Occurrences: 5

Context: ...PROMPTS, truncation=True, max_length=512)         batch_inputs = list(tokenized["input_ids"])          start = t...

[View in documentation](test_paged_attention.py_docs.md)

### `batch_outputs`

Occurrences: 8

Context: ...input_ids"])          start = time.time()         batch_outputs = self.model.generate_batch(             inputs=b...

[View in documentation](test_paged_attention.py_docs.md)

### `block_size`

Occurrences: 10

Context: ...te_batch_consistency(self, attn_impl, num_blocks, block_size, max_batch_tokens):         self.model.config.att...

[View in documentation](test_paged_attention.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...a-llama/Llama-3.2-3b-Instruct", dtype="bfloat16", device_map="auto"         ).eval()          cls.tokenizer = ...

[View in documentation](test_paged_attention.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...onfig(             max_new_tokens=30,             do_sample=True,             top_k=50,             top_p=0.9...

[View in documentation](test_paged_attention.py_docs.md)

### `do_sampling`

Occurrences: 1

Context: ...ch_tokens):         """Test batch generation with do_sampling=True to verify sampling works correctly."""      ...

[View in documentation](test_paged_attention.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...          cls.tokenizer.pad_token = cls.tokenizer.eos_token             cls.model.config.pad_token_id = cls.m...

[View in documentation](test_paged_attention.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ... cls.model.config.pad_token_id = cls.model.config.eos_token_id          cls.model.use_cache = False      @parame...

[View in documentation](test_paged_attention.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ..._attention_2", 16, 512, 256),             ("paged|flex_attention", 64, 128, 64),         ]     )     def test_gene...

[View in documentation](test_paged_attention.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ss(cls):         cls.model = AutoModelForCausalLM.from_pretrained(             "meta-llama/Llama-3.2-3b-Instruct", ...

[View in documentation](test_paged_attention.py_docs.md)

### `generate_batch`

Occurrences: 2

Context: ... = time.time()         batch_outputs = self.model.generate_batch(             inputs=batch_inputs,             gen...

[View in documentation](test_paged_attention.py_docs.md)

### `generated_tokens`

Occurrences: 5

Context: ...zer.decode(                 batch_outputs[req_id].generated_tokens, skip_special_tokens=False             ).strip() ...

[View in documentation](test_paged_attention.py_docs.md)

### `generation_config`

Occurrences: 6

Context: ...l.config.attn_implementation = attn_impl          generation_config = GenerationConfig(             max_new_tokens=50...

[View in documentation](test_paged_attention.py_docs.md)

### `greedy`

Occurrences: 1

Context: ...pty         # 3. Generated text is different from greedy (demonstrating sampling is working)         self....

[View in documentation](test_paged_attention.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...ength=512)         batch_inputs = list(tokenized["input_ids"])          start = time.time()         batch_out...

[View in documentation](test_paged_attention.py_docs.md)

### `max_batch_tokens`

Occurrences: 10

Context: ...sistency(self, attn_impl, num_blocks, block_size, max_batch_tokens):         self.model.config.attn_implementation =...

[View in documentation](test_paged_attention.py_docs.md)

### `max_length`

Occurrences: 2

Context: ... = self.tokenizer(_TEST_PROMPTS, truncation=True, max_length=512)         batch_inputs = list(tokenized["input...

[View in documentation](test_paged_attention.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...generation_config = GenerationConfig(             max_new_tokens=50,             top_k=0,             eos_token_id...

[View in documentation](test_paged_attention.py_docs.md)

### `num_blocks`

Occurrences: 8

Context: ... test_generate_batch_consistency(self, attn_impl, num_blocks, block_size, max_batch_tokens):         self.mode...

[View in documentation](test_paged_attention.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...", padding_side="left")          if cls.tokenizer.pad_token is None:             cls.tokenizer.pad_token = cl...

[View in documentation](test_paged_attention.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ....tokenizer.eos_token             cls.model.config.pad_token_id = cls.model.config.eos_token_id          cls.mode...

[View in documentation](test_paged_attention.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...om_pretrained("meta-llama/Llama-3.2-3b-Instruct", padding_side="left")          if cls.tokenizer.pad_token is No...

[View in documentation](test_paged_attention.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...import time import unittest  from parameterized import parameterized  from transformers import Au...

[View in documentation](test_paged_attention.py_docs.md)

### `req_id`

Occurrences: 5

Context: ...ens={max_batch_tokens}"         )          for i, req_id in enumerate(batch_outputs):             generate...

[View in documentation](test_paged_attention.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...tionConfig from transformers.testing_utils import require_flash_attn, require_torch_gpu, slow   _TEST_PROMPTS = [     ...

[View in documentation](test_paged_attention.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...sformers.testing_utils import require_flash_attn, require_torch_gpu, slow   _TEST_PROMPTS = [     "A man is a walking...

[View in documentation](test_paged_attention.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...tion(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model = AutoModelForCausalLM.fr...

[View in documentation](test_paged_attention.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...          batch_outputs[req_id].generated_tokens, skip_special_tokens=False             ).strip()             expected ...

[View in documentation](test_paged_attention.py_docs.md)

### `test_generate_batch_consistency`

Occurrences: 1

Context: ...attention", 64, 128, 64),         ]     )     def test_generate_batch_consistency(self, attn_impl, num_blocks, block_size, max_batc...

[View in documentation](test_paged_attention.py_docs.md)

### `test_generate_batch_with_sampling`

Occurrences: 1

Context: ...attention", 64, 128, 64),         ]     )     def test_generate_batch_with_sampling(self, attn_impl, num_blocks, block_size, max_batc...

[View in documentation](test_paged_attention.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...AutoTokenizer, GenerationConfig from transformers.testing_utils import require_flash_attn, require_torch_gpu, slo...

[View in documentation](test_paged_attention.py_docs.md)

### `time`

Occurrences: 9

Context: ...import time import unittest  from parameterized import parame...

[View in documentation](test_paged_attention.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...onfig(             max_new_tokens=50,             top_k=0,             eos_token_id=self.tokenizer.eos_to...

[View in documentation](test_paged_attention.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...do_sample=True,             top_k=50,             top_p=0.9,             temperature=0.8,             eos...

[View in documentation](test_paged_attention.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...st  from parameterized import parameterized  from transformers import AutoModelForCausalLM, AutoTokenizer, Gener...

[View in documentation](test_paged_attention.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ForCausalLM, AutoTokenizer, GenerationConfig from transformers.testing_utils import require_flash_attn, require_torch_gpu, slo...

[View in documentation](test_paged_attention.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import time import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_paged_attention.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ... cls.model.config.eos_token_id          cls.model.use_cache = False      @parameterized.expand(         [    ...

[View in documentation](test_paged_attention.py_docs.md)

