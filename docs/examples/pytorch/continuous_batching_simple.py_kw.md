# Keywords: continuous_batching_simple.py

**File**: `examples/pytorch/continuous_batching_simple.py`
**Keywords extracted**: 41

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...__main__":     # Parse args     parser = argparse.ArgumentParser()     parser.add_argument("--num-blocks", "-n", t...

[View in documentation](continuous_batching_simple.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...t datasets import torch  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.generation impor...

[View in documentation](continuous_batching_simple.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...h  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.generation import GenerationCon...

[View in documentation](continuous_batching_simple.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...AutoTokenizer from transformers.generation import GenerationConfig   MODEL_ID = "Qwen/Qwen3-4B-Instruct-2507" DISPLA...

[View in documentation](continuous_batching_simple.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team # # Licensed under the Apache License, ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--num-blocks", "-n", type=int, default=None)    ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import time  import datasets import torch  from t...

[View in documentation](continuous_batching_simple.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...usalLM.from_pretrained(         MODEL_ID,         attn_implementation=args.attn,         device_map="cuda",         dty...

[View in documentation](continuous_batching_simple.py_docs.md)

### `batch_outputs`

Occurrences: 5

Context: ...on Example ---")     start_time = time.time()     batch_outputs = model.generate_batch(         inputs=simple_bat...

[View in documentation](continuous_batching_simple.py_docs.md)

### `datasets`

Occurrences: 2

Context: ... the License. import argparse import time  import datasets import torch  from transformers import AutoModelF...

[View in documentation](continuous_batching_simple.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...D,         attn_implementation=args.attn,         device_map="cuda",         dtype=torch.bfloat16,     )     m...

[View in documentation](continuous_batching_simple.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...     pad_token_id=tokenizer.pad_token_id,         do_sample=False,         num_blocks=args.num_blocks,       ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `end_time`

Occurrences: 2

Context: ...   generation_config=generation_config,     )     end_time = time.time()     print("Done with batch generati...

[View in documentation](continuous_batching_simple.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...alse,  # Not supported for simple version         eos_token_id=tokenizer.eos_token_id,         pad_token_id=toke...

[View in documentation](continuous_batching_simple.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... # Prepare model     model = AutoModelForCausalLM.from_pretrained(         MODEL_ID,         attn_implementation=ar...

[View in documentation](continuous_batching_simple.py_docs.md)

### `gen_time`

Occurrences: 3

Context: ...!")      # Compute stats and maybe print them     gen_time = end_time - start_time     tok_per_sec = token_c...

[View in documentation](continuous_batching_simple.py_docs.md)

### `generate_batch`

Occurrences: 2

Context: ...ens,     )      # Warmup iterations     _ = model.generate_batch(         inputs=simple_batch_inputs[: min(5, args...

[View in documentation](continuous_batching_simple.py_docs.md)

### `generated_tokens`

Occurrences: 2

Context: ...ut_text = tokenizer.decode(batch_outputs[request].generated_tokens, skip_special_tokens=True)             token_coun...

[View in documentation](continuous_batching_simple.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ed_datasets]      # Prepare generation config     generation_config = GenerationConfig(         max_new_tokens=args.m...

[View in documentation](continuous_batching_simple.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...), batched=True)     simple_batch_inputs = [item["input_ids"] for item in tokenized_datasets]      # Prepare ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...r i, request in enumerate(batch_outputs):         input_text = tokenizer.decode(batch_outputs[request].prompt_...

[View in documentation](continuous_batching_simple.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...L_ID, padding_side="left")     dataset = datasets.load_dataset("openai/gsm8k", "socratic", split="test")     dat...

[View in documentation](continuous_batching_simple.py_docs.md)

### `max_batch_tokens`

Occurrences: 2

Context: ...alse,         num_blocks=args.num_blocks,         max_batch_tokens=args.max_batch_tokens,     )      # Warmup iterat...

[View in documentation](continuous_batching_simple.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...    generation_config = GenerationConfig(         max_new_tokens=args.max_new_tokens,         use_cuda_graph=False...

[View in documentation](continuous_batching_simple.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...er.pad_token_id,         do_sample=False,         num_blocks=args.num_blocks,         max_batch_tokens=args.ma...

[View in documentation](continuous_batching_simple.py_docs.md)

### `output_text`

Occurrences: 3

Context: ...Try to decode the output         try:             output_text = tokenizer.decode(batch_outputs[request].generat...

[View in documentation](continuous_batching_simple.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...     eos_token_id=tokenizer.eos_token_id,         pad_token_id=tokenizer.pad_token_id,         do_sample=False, ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(MODEL_ID, padding_side="left")     dataset = datasets.load_dataset("open...

[View in documentation](continuous_batching_simple.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...tokens", type=int, default=32)      args = parser.parse_args()      # Prepare model     model = AutoModelForCa...

[View in documentation](continuous_batching_simple.py_docs.md)

### `prompt_ids`

Occurrences: 1

Context: ...ut_text = tokenizer.decode(batch_outputs[request].prompt_ids, skip_special_tokens=True)         # Try to decod...

[View in documentation](continuous_batching_simple.py_docs.md)

### `simple_batch_inputs`

Occurrences: 3

Context: ...da x: tokenizer(x["question"]), batched=True)     simple_batch_inputs = [item["input_ids"] for item in tokenized_datase...

[View in documentation](continuous_batching_simple.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...kenizer.decode(batch_outputs[request].prompt_ids, skip_special_tokens=True)         # Try to decode the output         ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `start_time`

Occurrences: 2

Context: ...rint("--- Running CB Generation Example ---")     start_time = time.time()     batch_outputs = model.generate_...

[View in documentation](continuous_batching_simple.py_docs.md)

### `time`

Occurrences: 5

Context: ...tations under the License. import argparse import time  import datasets import torch  from transformers ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `tok_per_sec`

Occurrences: 2

Context: ...int them     gen_time = end_time - start_time     tok_per_sec = token_count / gen_time     print("-" * 20)     ...

[View in documentation](continuous_batching_simple.py_docs.md)

### `token_count`

Occurrences: 4

Context: ...ith batch generation.")      # Decode outputs     token_count = 0     for i, request in enumerate(batch_outputs...

[View in documentation](continuous_batching_simple.py_docs.md)

### `tokenized_datasets`

Occurrences: 2

Context: ...dataset = dataset.select(range(args.samples))     tokenized_datasets = dataset.map(lambda x: tokenizer(x["question"]),...

[View in documentation](continuous_batching_simple.py_docs.md)

### `torch`

Occurrences: 2

Context: ...port argparse import time  import datasets import torch  from transformers import AutoModelForCausalLM, A...

[View in documentation](continuous_batching_simple.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...e import time  import datasets import torch  from transformers import AutoModelForCausalLM, AutoTokenizer from t...

[View in documentation](continuous_batching_simple.py_docs.md)

### `transformers.generation`

Occurrences: 1

Context: ...s import AutoModelForCausalLM, AutoTokenizer from transformers.generation import GenerationConfig   MODEL_ID = "Qwen/Qwen3-...

[View in documentation](continuous_batching_simple.py_docs.md)

### `use_cuda_graph`

Occurrences: 1

Context: ...      max_new_tokens=args.max_new_tokens,         use_cuda_graph=False,  # Not supported for simple version       ...

[View in documentation](continuous_batching_simple.py_docs.md)

