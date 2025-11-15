# Keywords: test_flash_attention_parity.py

**File**: `tests/generation/test_flash_attention_parity.py`
**Keywords extracted**: 44

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...ort pytest import torch  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.testing_utils im...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...h  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.testing_utils import require_fl...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `FlashAttentionParityTest`

Occurrences: 1

Context: ...ire_flash_attn_3, require_torch_gpu, slow   class FlashAttentionParityTest(unittest.TestCase):     # From https://github.com...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...u, slow   class FlashAttentionParityTest(unittest.TestCase):     # From https://github.com/sgl-project/sglan...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `_benchmark_generation`

Occurrences: 3

Context: ...fmeasure)          return rouge_l_scores      def _benchmark_generation(self, model, inputs, n_warmup=3, n_runs=5):      ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `_calculate_rouge_l`

Occurrences: 2

Context: ...lob/main/python/sglang/test/test_utils.py     def _calculate_rouge_l(self, output_strs_list1, output_strs_list2):     ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `_lcs`

Occurrences: 2

Context: ...lob/main/python/sglang/test/test_utils.py     def _lcs(self, X, Y):         m = len(X)         n = len(Y...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...orch.stack(output_3.scores)         torch.testing.assert_close(logits_2, logits_3, atol=1e-3, rtol=1e-3)        ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...id,             dtype=torch.bfloat16,             attn_implementation="flash_attention_2",         ).to("cuda")        ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...      model.generate(**inputs, max_new_tokens=20, do_sample=False)         torch.cuda.synchronize()          ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `elapsed_time`

Occurrences: 1

Context: ...rch.cuda.synchronize()          return start_time.elapsed_time(end_time) / n_runs      @pytest.mark.flash_attn_3...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `enable_timing`

Occurrences: 2

Context: ...chronize()          start_time = torch.cuda.Event(enable_timing=True)         end_time = torch.cuda.Event(enable_...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `end_time`

Occurrences: 3

Context: ...me = torch.cuda.Event(enable_timing=True)         end_time = torch.cuda.Event(enable_timing=True)          s...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...el_id)         tokenizer.pad_token_id = tokenizer.eos_token_id          # 2. Generate with both models         i...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...nd tokenizer         model = AutoModelForCausalLM.from_pretrained(             model_id,             dtype=torch.bf...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `lcs_len`

Occurrences: 3

Context: ...utput_strs_list1, output_strs_list2):             lcs_len = self._lcs(s1, s2)             precision = lcs_l...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...ol=1e-3)         logprobs_2 = torch.nn.functional.log_softmax(logits_2, dim=-1)         logprobs_3 = torch.nn.f...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `max_logprob_diff`

Occurrences: 2

Context: ....functional.log_softmax(logits_3, dim=-1)         max_logprob_diff = torch.max(torch.abs(logprobs_2 - logprobs_3)).i...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...e(n_warmup):             model.generate(**inputs, max_new_tokens=20, do_sample=False)         torch.cuda.synchroni...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...ef test_flash_attention_2_3_parity(self):         model_id = "meta-llama/Llama-3.2-1B-Instruct"         prom...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `n_runs`

Occurrences: 3

Context: ...hmark_generation(self, model, inputs, n_warmup=3, n_runs=5):         for _ in range(n_warmup):            ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `n_warmup`

Occurrences: 2

Context: ...   def _benchmark_generation(self, model, inputs, n_warmup=3, n_runs=5):         for _ in range(n_warmup):  ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...turn_tensors="pt").to("cuda")          with torch.no_grad():             output_2 = model.generate(        ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ...    **inputs, max_new_tokens=20, do_sample=False, output_scores=True, return_dict_in_generate=True             ) ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...nizer.from_pretrained(model_id)         tokenizer.pad_token_id = tokenizer.eos_token_id          # 2. Generate w...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...         inputs = tokenizer(prompt, padding=True, padding_side="left", return_tensors="pt").to("cuda")          ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...ations under the License. # # Usage: # RUN_SLOW=1 pytest -s tests/generation/test_flash_attention_parity.p...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...oTokenizer from transformers.testing_utils import require_flash_attn, require_flash_attn_3, require_torch_gpu, slow   ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ... import require_flash_attn, require_flash_attn_3, require_torch_gpu, slow   class FlashAttentionParityTest(unittest.T...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...w_tokens=20, do_sample=False, output_scores=True, return_dict_in_generate=True             )             model.set_attn_imp...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...enizer(prompt, padding=True, padding_side="left", return_tensors="pt").to("cuda")          with torch.no_grad():  ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `rouge_l_scores`

Occurrences: 3

Context: ...f, output_strs_list1, output_strs_list2):         rouge_l_scores = []          for s1, s2 in zip(output_strs_list1...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `rouge_scores`

Occurrences: 5

Context: ...sequences[i], skip_special_tokens=True))          rouge_scores = self._calculate_rouge_l(text_2s, text_3s)      ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `set_attn_implementation`

Occurrences: 2

Context: ..._in_generate=True             )             model.set_attn_implementation("flash_attention_3")             output_3 = model...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...2s.append(tokenizer.decode(output_2.sequences[i], skip_special_tokens=True))             text_3s.append(tokenizer.decod...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `start_time`

Occurrences: 3

Context: ...=False)         torch.cuda.synchronize()          start_time = torch.cuda.Event(enable_timing=True)         en...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `test_flash_attention_2_3_parity`

Occurrences: 1

Context: ..._attn     @require_flash_attn_3     @slow     def test_flash_attention_2_3_parity(self):         model_id = "meta-llama/Llama-3.2-1...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `test_flash_attention_parity`

Occurrences: 1

Context: ... # Usage: # RUN_SLOW=1 pytest -s tests/generation/test_flash_attention_parity.py  import unittest  import pytest import torch  ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `test_utils`

Occurrences: 2

Context: ...m/sgl-project/sglang/blob/main/python/sglang/test/test_utils.py     def _lcs(self, X, Y):         m = len(X)  ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ModelForCausalLM, AutoTokenizer from transformers.testing_utils import require_flash_attn, require_flash_attn_3, ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `torch`

Occurrences: 15

Context: ..._parity.py  import unittest  import pytest import torch  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...import unittest  import pytest import torch  from transformers import AutoModelForCausalLM, AutoTokenizer from t...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s import AutoModelForCausalLM, AutoTokenizer from transformers.testing_utils import require_flash_attn, require_flash_attn_3, ...

[View in documentation](test_flash_attention_parity.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...generation/test_flash_attention_parity.py  import unittest  import pytest import torch  from transformers im...

[View in documentation](test_flash_attention_parity.py_docs.md)

