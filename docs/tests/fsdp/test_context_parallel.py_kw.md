# Keywords: test_context_parallel.py

**File**: `tests/fsdp/test_context_parallel.py`
**Keywords extracted**: 81

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...rs import (         AutoModelForCausalLM,         AutoTokenizer,         DataCollatorForLanguageModeling,        ...

[View in documentation](test_context_parallel.py_docs.md)

### `DataCollatorForLanguageModeling`

Occurrences: 3

Context: ...oModelForCausalLM,         AutoTokenizer,         DataCollatorForLanguageModeling,         HfArgumentParser,         Trainer,      ...

[View in documentation](test_context_parallel.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...         DataCollatorForLanguageModeling,         HfArgumentParser,         Trainer,         TrainingArguments,     ...

[View in documentation](test_context_parallel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_context_parallel.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ..._STATE_DICT   fsdp_transformer_layer_cls_to_wrap: LlamaDecoderLayer   fsdp_version: 2 mixed_precision: bf16 num_proce...

[View in documentation](test_context_parallel.py_docs.md)

### `ParallelismConfig`

Occurrences: 1

Context: ...orch context parallelism enabled via accelerate's ParallelismConfig."""      @require_torch_multi_accelerator     @re...

[View in documentation](test_context_parallel.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ense.  import json import sys from pathlib import Path  from transformers import is_torch_available from...

[View in documentation](test_context_parallel.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     execute_subprocess_async,     require_accele...

[View in documentation](test_context_parallel.py_docs.md)

### `TestContextParallel`

Occurrences: 1

Context: ...Trainer,         TrainingArguments,     )   class TestContextParallel(TestCasePlus):     """Test Trainer with Torch con...

[View in documentation](test_context_parallel.py_docs.md)

### `TrainingArguments`

Occurrences: 3

Context: ...       HfArgumentParser,         Trainer,         TrainingArguments,     )   class TestContextParallel(TestCasePlus):...

[View in documentation](test_context_parallel.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...tensor(cp_no_losses)          # Use torch.testing.assert_close with rtol=2% and atol=0.02         # Testing show...

[View in documentation](test_context_parallel.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...alLM.from_pretrained(         model_name,         attn_implementation="sdpa",  # CP requires SDPA     )      # Create s...

[View in documentation](test_context_parallel.py_docs.md)

### `cmd_cp_no`

Occurrences: 2

Context: ... bf16 num_processes: 1 """             )          cmd_cp_no = f"""             accelerate launch             ...

[View in documentation](test_context_parallel.py_docs.md)

### `cmd_cp_yes`

Occurrences: 2

Context: ...omm_strategy: alltoall """             )          cmd_cp_yes = f"""             accelerate launch             ...

[View in documentation](test_context_parallel.py_docs.md)

### `config_file`

Occurrences: 2

Context: ... f"""             accelerate launch             --config_file {cp_yes_config_path}             {script_path}   ...

[View in documentation](test_context_parallel.py_docs.md)

### `context_parallel_config`

Occurrences: 2

Context: ...        cp_yes_config_path = cp_yes_output_dir / "context_parallel_config.yaml"         cp_yes_losses_path = cp_yes_output_...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_no_config_path`

Occurrences: 3

Context: ...self.get_auto_remove_tmp_dir()).resolve()         cp_no_config_path = cp_no_output_dir / "context_parallel_config.yam...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_no_losses`

Occurrences: 6

Context: ..."         cp_no_losses_path = cp_no_output_dir / "cp_no_losses.json"          # Write config file inline (self-c...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_no_losses_path`

Occurrences: 3

Context: ...tput_dir / "context_parallel_config.yaml"         cp_no_losses_path = cp_no_output_dir / "cp_no_losses.json"         ...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_no_losses_tensor`

Occurrences: 2

Context: ...sses_tensor = torch.tensor(cp_yes_losses)         cp_no_losses_tensor = torch.tensor(cp_no_losses)          # Use torch...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_no_output_dir`

Occurrences: 4

Context: ...h num_processes=1, no parallelism_config)         cp_no_output_dir = Path(self.get_auto_remove_tmp_dir()).resolve() ...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_size`

Occurrences: 3

Context: ... __file__          # Step 1: Run with CP enabled (cp_size=world_size)         cp_yes_output_dir = Path(self...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_yes_config_path`

Occurrences: 3

Context: ...self.get_auto_remove_tmp_dir()).resolve()         cp_yes_config_path = cp_yes_output_dir / "context_parallel_config.ya...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_yes_losses`

Occurrences: 6

Context: ...        cp_yes_losses_path = cp_yes_output_dir / "cp_yes_losses.json"          # Write config file inline (self-c...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_yes_losses_path`

Occurrences: 3

Context: ...tput_dir / "context_parallel_config.yaml"         cp_yes_losses_path = cp_yes_output_dir / "cp_yes_losses.json"       ...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_yes_losses_tensor`

Occurrences: 2

Context: ...quence splitting and gathering in CP mode         cp_yes_losses_tensor = torch.tensor(cp_yes_losses)         cp_no_losse...

[View in documentation](test_context_parallel.py_docs.md)

### `cp_yes_output_dir`

Occurrences: 4

Context: ... Run with CP enabled (cp_size=world_size)         cp_yes_output_dir = Path(self.get_auto_remove_tmp_dir()).resolve() ...

[View in documentation](test_context_parallel.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...erate position_ids and shift_labels as needed     data_collator = DataCollatorForLanguageModeling(         tokeni...

[View in documentation](test_context_parallel.py_docs.md)

### `distributed_type`

Occurrences: 2

Context: ...") as f:             f.write(                 f"""distributed_type: FSDP fsdp_config:   fsdp_auto_wrap_policy: TRANS...

[View in documentation](test_context_parallel.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ... is None:         tokenizer.pad_token = tokenizer.eos_token      model = AutoModelForCausalLM.from_pretrained...

[View in documentation](test_context_parallel.py_docs.md)

### `execute_subprocess_async`

Occurrences: 3

Context: ...mers.testing_utils import (     TestCasePlus,     execute_subprocess_async,     require_accelerate,     require_torch_multi_...

[View in documentation](test_context_parallel.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...FaceTB/SmolLM-135M"     tokenizer = AutoTokenizer.from_pretrained(model_name)     if tokenizer.pad_token is None:  ...

[View in documentation](test_context_parallel.py_docs.md)

### `fsdp_auto_wrap_policy`

Occurrences: 2

Context: ...        f"""distributed_type: FSDP fsdp_config:   fsdp_auto_wrap_policy: TRANSFORMER_BASED_WRAP   fsdp_state_dict_type: S...

[View in documentation](test_context_parallel.py_docs.md)

### `fsdp_config`

Occurrences: 2

Context: ...write(                 f"""distributed_type: FSDP fsdp_config:   fsdp_auto_wrap_policy: TRANSFORMER_BASED_WRAP ...

[View in documentation](test_context_parallel.py_docs.md)

### `fsdp_state_dict_type`

Occurrences: 2

Context: ...  fsdp_auto_wrap_policy: TRANSFORMER_BASED_WRAP   fsdp_state_dict_type: SHARDED_STATE_DICT   fsdp_version: 2 mixed_preci...

[View in documentation](test_context_parallel.py_docs.md)

### `fsdp_transformer_layer_cls_to_wrap`

Occurrences: 1

Context: ...WRAP   fsdp_state_dict_type: SHARDED_STATE_DICT   fsdp_transformer_layer_cls_to_wrap: LlamaDecoderLayer   fsdp_version: 2 mixed_precis...

[View in documentation](test_context_parallel.py_docs.md)

### `fsdp_version`

Occurrences: 2

Context: ...WRAP   fsdp_state_dict_type: SHARDED_STATE_DICT   fsdp_version: 2 mixed_precision: bf16 num_processes: {world_si...

[View in documentation](test_context_parallel.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 2

Context: ...world_size)         cp_yes_output_dir = Path(self.get_auto_remove_tmp_dir()).resolve()         cp_yes_config_path = cp_yes_...

[View in documentation](test_context_parallel.py_docs.md)

### `get_env`

Occurrences: 2

Context: ...    execute_subprocess_async(cmd_cp_yes, env=self.get_env())          # Step 2: Run without CP (FSDP with n...

[View in documentation](test_context_parallel.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...erify training completed     assert trainer.state.global_step > 0, "Training should have completed at least one...

[View in documentation](test_context_parallel.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 2

Context: ...    --per_device_train_batch_size 1             --gradient_accumulation_steps 1             --logging_steps 1             --rem...

[View in documentation](test_context_parallel.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rom pathlib import Path  from transformers import is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_context_parallel.py_docs.md)

### `json`

Occurrences: 6

Context: ...ions and # limitations under the License.  import json import sys from pathlib import Path  from transfo...

[View in documentation](test_context_parallel.py_docs.md)

### `log_history`

Occurrences: 1

Context: ...   losses = [log["loss"] for log in trainer.state.log_history if "loss" in log]         with open(loss_output_f...

[View in documentation](test_context_parallel.py_docs.md)

### `logging_steps`

Occurrences: 2

Context: ...    --gradient_accumulation_steps 1             --logging_steps 1             --remove_unused_columns False      ...

[View in documentation](test_context_parallel.py_docs.md)

### `loss_output_file`

Occurrences: 8

Context: ...columns False             --seed 42             --loss_output_file {cp_yes_losses_path}         """.split()         ...

[View in documentation](test_context_parallel.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ion(examples):         return tokenizer(examples, max_length=128, truncation=True, padding="max_length")      ...

[View in documentation](test_context_parallel.py_docs.md)

### `max_steps`

Occurrences: 2

Context: ...t_dir}             --report_to none             --max_steps 10             --per_device_train_batch_size 1   ...

[View in documentation](test_context_parallel.py_docs.md)

### `mixed_precision`

Occurrences: 2

Context: ...e_dict_type: SHARDED_STATE_DICT   fsdp_version: 2 mixed_precision: bf16 num_processes: {world_size} parallelism_con...

[View in documentation](test_context_parallel.py_docs.md)

### `model_name`

Occurrences: 3

Context: ... (small Llama-based model that works with CP)     model_name = "HuggingFaceTB/SmolLM-135M"     tokenizer = Aut...

[View in documentation](test_context_parallel.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ...TATE_DICT   fsdp_version: 2 mixed_precision: bf16 num_processes: {world_size} parallelism_config:   parallelism_c...

[View in documentation](test_context_parallel.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...fig_path}             {script_path}             --output_dir {cp_yes_output_dir}             --report_to none ...

[View in documentation](test_context_parallel.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...taCollatorForLanguageModeling for causal LM     # pad_to_multiple_of=4 ensures sequences are divisible by cp_size * 2 ...

[View in documentation](test_context_parallel.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...izer.from_pretrained(model_name)     if tokenizer.pad_token is None:         tokenizer.pad_token = tokenizer....

[View in documentation](test_context_parallel.py_docs.md)

### `parallelism_config`

Occurrences: 2

Context: ...mixed_precision: bf16 num_processes: {world_size} parallelism_config:   parallelism_config_dp_replicate_size: 1   para...

[View in documentation](test_context_parallel.py_docs.md)

### `parallelism_config_cp_comm_strategy`

Occurrences: 1

Context: ...e: 1   parallelism_config_cp_size: {world_size}   parallelism_config_cp_comm_strategy: alltoall """             )          cmd_cp_yes =...

[View in documentation](test_context_parallel.py_docs.md)

### `parallelism_config_cp_size`

Occurrences: 1

Context: ...p_shard_size: 1   parallelism_config_tp_size: 1   parallelism_config_cp_size: {world_size}   parallelism_config_cp_comm_strate...

[View in documentation](test_context_parallel.py_docs.md)

### `parallelism_config_dp_replicate_size`

Occurrences: 1

Context: ...num_processes: {world_size} parallelism_config:   parallelism_config_dp_replicate_size: 1   parallelism_config_dp_shard_size: 1   parall...

[View in documentation](test_context_parallel.py_docs.md)

### `parallelism_config_dp_shard_size`

Occurrences: 1

Context: ...nfig:   parallelism_config_dp_replicate_size: 1   parallelism_config_dp_shard_size: 1   parallelism_config_tp_size: 1   parallelism_...

[View in documentation](test_context_parallel.py_docs.md)

### `parallelism_config_tp_size`

Occurrences: 1

Context: ...e_size: 1   parallelism_config_dp_shard_size: 1   parallelism_config_tp_size: 1   parallelism_config_cp_size: {world_size}   p...

[View in documentation](test_context_parallel.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...((TrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]      # Use SmolLM (small Llama-based model t...

[View in documentation](test_context_parallel.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s under the License.  import json import sys from pathlib import Path  from transformers import is_torch_av...

[View in documentation](test_context_parallel.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ..._to none             --max_steps 10             --per_device_train_batch_size 1             --gradient_accumulation_steps 1    ...

[View in documentation](test_context_parallel.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...size=2)     # Trainer will automatically generate position_ids and shift_labels as needed     data_collator = Da...

[View in documentation](test_context_parallel.py_docs.md)

### `process_index`

Occurrences: 1

Context: ...esting)     if loss_output_file and training_args.process_index == 0:         losses = [log["loss"] for log in tr...

[View in documentation](test_context_parallel.py_docs.md)

### `remove_unused_columns`

Occurrences: 2

Context: ...eps 1             --logging_steps 1             --remove_unused_columns False             --seed 42             --loss_ou...

[View in documentation](test_context_parallel.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...   --output_dir {cp_yes_output_dir}             --report_to none             --max_steps 10             --per...

[View in documentation](test_context_parallel.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...  TestCasePlus,     execute_subprocess_async,     require_accelerate,     require_torch_multi_accelerator,     run_fir...

[View in documentation](test_context_parallel.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...ute_subprocess_async,     require_accelerate,     require_torch_multi_accelerator,     run_first,     slow, )   if is_torch_availab...

[View in documentation](test_context_parallel.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...elerate,     require_torch_multi_accelerator,     run_first,     slow, )   if is_torch_available():     impor...

[View in documentation](test_context_parallel.py_docs.md)

### `script_path`

Occurrences: 3

Context: ...    # Shared setup         world_size = 2         script_path = __file__          # Step 1: Run with CP enabled...

[View in documentation](test_context_parallel.py_docs.md)

### `shift_labels`

Occurrences: 1

Context: ...iner will automatically generate position_ids and shift_labels as needed     data_collator = DataCollatorForLang...

[View in documentation](test_context_parallel.py_docs.md)

### `test_cp_equivalence`

Occurrences: 1

Context: ...quire_accelerate     @slow     @run_first     def test_cp_equivalence(self):         """Test that CP produces the same ...

[View in documentation](test_context_parallel.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     execute_subprocess...

[View in documentation](test_context_parallel.py_docs.md)

### `tokenize_function`

Occurrences: 2

Context: ...ng. " * 10,     ] * 4  # 8 samples total      def tokenize_function(examples):         return tokenizer(examples, max...

[View in documentation](test_context_parallel.py_docs.md)

### `torch`

Occurrences: 5

Context: ...    slow, )   if is_torch_available():     import torch      from transformers import (         AutoModel...

[View in documentation](test_context_parallel.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...=128, truncation=True, padding="max_length")      train_dataset = [tokenize_function(text) for text in texts]    ...

[View in documentation](test_context_parallel.py_docs.md)

### `training_args`

Occurrences: 3

Context: ...rser = HfArgumentParser((TrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]      # ...

[View in documentation](test_context_parallel.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt json import sys from pathlib import Path  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_context_parallel.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     execute_subprocess...

[View in documentation](test_context_parallel.py_docs.md)

### `world_size`

Occurrences: 4

Context: ...as without CP."""          # Shared setup         world_size = 2         script_path = __file__          # Ste...

[View in documentation](test_context_parallel.py_docs.md)

