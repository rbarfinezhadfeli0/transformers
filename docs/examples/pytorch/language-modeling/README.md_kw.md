# Keywords: README.md

**File**: `examples/pytorch/language-modeling/README.md`
**Keywords extracted**: 37

---

## Keyword Index

### `HuggingFace`

Occurrences: 4

Context: ...<!--- Copyright 2020 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `WikiText`

Occurrences: 6

Context: ...deling  The following example fine-tunes GPT-2 on WikiText-2. We're using the raw WikiText-2 (no tokens were...

[View in documentation](README.md_docs.md)

### `config_overrides`

Occurrences: 2

Context: ...tion values may be overridden with the help of `--config_overrides`:   ```bash python run_clm.py --model_type gpt2 -...

[View in documentation](README.md_docs.md)

### `dataset_config_name`

Occurrences: 7

Context: ...munity/gpt2 \     --dataset_name wikitext \     --dataset_config_name wikitext-2-raw-v1 \     --per_device_train_batch_...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 7

Context: ...-model_name_or_path openai-community/gpt2 \     --dataset_name wikitext \     --dataset_config_name wikitext-2-r...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 8

Context: ...device_eval_batch_size 8 \     --do_train \     --do_eval \     --output_dir /tmp/test-clm ```  This takes ...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 8

Context: ...ze 8 \     --per_device_eval_batch_size 8 \     --do_train \     --do_eval \     --output_dir /tmp/test-clm ...

[View in documentation](README.md_docs.md)

### `fim_rate`

Occurrences: 3

Context: ...ze 8 \     --per_device_eval_batch_size 8 \     --fim_rate 0.5 \     --fim_spm_rate 0.2 \     --do_train \  ...

[View in documentation](README.md_docs.md)

### `fim_spm_rate`

Occurrences: 3

Context: ...ce_eval_batch_size 8 \     --fim_rate 0.5 \     --fim_spm_rate 0.2 \     --do_train \     --do_eval \     --outp...

[View in documentation](README.md_docs.md)

### `line_by_line`

Occurrences: 4

Context: ...ized with one sample per line, you can use the `--line_by_line` flag (otherwise the script concatenates all text...

[View in documentation](README.md_docs.md)

### `max_span_length`

Occurrences: 1

Context: ...length for permutation language modeling.  The `--max_span_length` flag may also be used to limit the length of a s...

[View in documentation](README.md_docs.md)

### `mlm_wwm`

Occurrences: 1

Context: ...gingface/transformers-research-projects/tree/main/mlm_wwm.  ### XLNet and permutation language modeling  XL...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 12

Context: ...uage modeling.  ```bash python run_clm.py \     --model_name_or_path openai-community/gpt2 \     --dataset_name wikite...

[View in documentation](README.md_docs.md)

### `model_summary`

Occurrences: 1

Context: ...odel summary](https://huggingface.co/transformers/model_summary.html).  There are two sets of scripts provided. T...

[View in documentation](README.md_docs.md)

### `model_type`

Occurrences: 1

Context: ...-config_overrides`:   ```bash python run_clm.py --model_type gpt2 --tokenizer_name openai-community/gpt2 \ --c...

[View in documentation](README.md_docs.md)

### `n_embd`

Occurrences: 1

Context: ..._name openai-community/gpt2 \ --config_overrides="n_embd=1024,n_head=16,n_layer=48,n_positions=102" \ [......

[View in documentation](README.md_docs.md)

### `n_head`

Occurrences: 1

Context: ...-community/gpt2 \ --config_overrides="n_embd=1024,n_head=16,n_layer=48,n_positions=102" \ [...] ```  This ...

[View in documentation](README.md_docs.md)

### `n_layer`

Occurrences: 1

Context: .../gpt2 \ --config_overrides="n_embd=1024,n_head=16,n_layer=48,n_positions=102" \ [...] ```  This feature is ...

[View in documentation](README.md_docs.md)

### `n_positions`

Occurrences: 1

Context: ...onfig_overrides="n_embd=1024,n_head=16,n_layer=48,n_positions=102" \ [...] ```  This feature is only available ...

[View in documentation](README.md_docs.md)

### `no_trainer`

Occurrences: 1

Context: ...t leverages the Trainer API. The second set with `no_trainer` in the suffix uses a custom training loop and le...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 11

Context: ...h_size 8 \     --do_train \     --do_eval \     --output_dir /tmp/test-clm ```  This takes about half an hour ...

[View in documentation](README.md_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...```  **Note:** On TPU, you should use the flag `--pad_to_max_length` in conjunction with the `--line_by_line` flag to...

[View in documentation](README.md_docs.md)

### `path_to_train_file`

Occurrences: 4

Context: ..._or_path openai-community/gpt2 \     --train_file path_to_train_file \     --validation_file path_to_validation_file \...

[View in documentation](README.md_docs.md)

### `path_to_validation_file`

Occurrences: 4

Context: ...n_file path_to_train_file \     --validation_file path_to_validation_file \     --per_device_train_batch_size 8 \     --per...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 8

Context: ...-v1 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --do_train \     --do_eval \     --output...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 8

Context: ...  --dataset_config_name wikitext-2-raw-v1 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --do...

[View in documentation](README.md_docs.md)

### `plm_probability`

Occurrences: 1

Context: ...nput sequence factorization order.  We use the `--plm_probability` flag to define the ratio of length of a span of ...

[View in documentation](README.md_docs.md)

### `run_clm`

Occurrences: 5

Context: ...that of causal language modeling.  ```bash python run_clm.py \     --model_name_or_path openai-community/gp...

[View in documentation](README.md_docs.md)

### `run_clm_no_trainer`

Occurrences: 2

Context: ...stom training loop, you can utilize or adapt the `run_clm_no_trainer.py` script. Take a look at the script for a list ...

[View in documentation](README.md_docs.md)

### `run_fim`

Occurrences: 4

Context: ...that of causal language modeling.  ```bash python run_fim.py \     --model_name_or_path gpt2 \     --datase...

[View in documentation](README.md_docs.md)

### `run_fim_no_trainer`

Occurrences: 2

Context: ...stom training loop, you can utilize or adapt the `run_fim_no_trainer.py` script. Take a look at the script for a list ...

[View in documentation](README.md_docs.md)

### `run_mlm`

Occurrences: 4

Context: ...(over-fitting takes more epochs).  ```bash python run_mlm.py \     --model_name_or_path FacebookAI/roberta-...

[View in documentation](README.md_docs.md)

### `run_mlm_no_trainer`

Occurrences: 2

Context: ...stom training loop, you can utilize or adapt the `run_mlm_no_trainer.py` script. Take a look at the script for a list ...

[View in documentation](README.md_docs.md)

### `run_plm`

Occurrences: 3

Context: ...to fine-tune XLNet on wikitext-2:  ```bash python run_plm.py \     --model_name_or_path=xlnet/xlnet-base-ca...

[View in documentation](README.md_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...:   ```bash python run_clm.py --model_type gpt2 --tokenizer_name openai-community/gpt2 \ --config_overrides="n_emb...

[View in documentation](README.md_docs.md)

### `train_file`

Occurrences: 4

Context: ...-model_name_or_path openai-community/gpt2 \     --train_file path_to_train_file \     --validation_file path_t...

[View in documentation](README.md_docs.md)

### `validation_file`

Occurrences: 4

Context: ...pt2 \     --train_file path_to_train_file \     --validation_file path_to_validation_file \     --per_device_train_...

[View in documentation](README.md_docs.md)

