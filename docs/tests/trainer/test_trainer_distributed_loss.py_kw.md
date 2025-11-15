# Keywords: test_trainer_distributed_loss.py

**File**: `tests/trainer/test_trainer_distributed_loss.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     DataCollatorForLanguageModeling,     HfArgum...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `DataCollatorForLanguageModeling`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     DataCollatorForLanguageModeling,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...kenizer,     DataCollatorForLanguageModeling,     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `StoreLossCallback`

Occurrences: 2

Context: ... datasets  from tests.trainer.test_trainer import StoreLossCallback from transformers import (     AutoModelForCausal...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...d, ) from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `TestTrainerDistributedLoss`

Occurrences: 1

Context: ...rator,     run_first,     torch_device, )   class TestTrainerDistributedLoss(TestCasePlus):     @run_first     @require_torch_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...eModeling,     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.testing_utils ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `average_tokens_across_devices`

Occurrences: 1

Context: ..._dir}/{name} --per_device_train_batch_size {bs} --average_tokens_across_devices {enable}".split()             cmd = ["torchrun"] ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `base_loss`

Occurrences: 6

Context: ...{output_dir}/base_losses.json") as f:             base_loss = json.load(f)         with open(f"{output_dir}/b...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `base_losses`

Occurrences: 1

Context: ...=self.get_env())         with open(f"{output_dir}/base_losses.json") as f:             base_loss = json.load(f)...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `broken_diff`

Occurrences: 2

Context: ...f:             fixed_loss = json.load(f)          broken_diff = [abs(base_loss[i] - broken_loss[i]) for i in ra...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `broken_loss`

Occurrences: 3

Context: ...utput_dir}/broken_losses.json") as f:             broken_loss = json.load(f)         with open(f"{output_dir}/f...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `broken_losses`

Occurrences: 1

Context: ...s = json.load(f)         with open(f"{output_dir}/broken_losses.json") as f:             broken_loss = json.load(...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...    tokenizer.pad_token = tokenizer.eos_token     data_collator = DataCollatorForLanguageModeling(tokenizer=token...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `dataloader_drop_last`

Occurrences: 1

Context: ...aining_args.disable_tqdm = True     training_args.dataloader_drop_last = True     training_args.report_to = []      trai...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `dataset_config`

Occurrences: 2

Context: .../tinyllama-15M"     dataset_name = "wikitext"     dataset_config = "wikitext-2-raw-v1"     dataset = datasets.load...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...42)     model_name = "nickypro/tinyllama-15M"     dataset_name = "wikitext"     dataset_config = "wikitext-2-raw...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...import json  import datasets  from tests.trainer.test_trainer import StoreLoss...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `device_count`

Occurrences: 4

Context: ...i_accelerator     def test_trainer(self):         device_count = backend_device_count(torch_device)         min_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `disable_tqdm`

Occurrences: 1

Context: ...ining_args.learning_rate = 3e-4     training_args.disable_tqdm = True     training_args.dataloader_drop_last = T...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `distributed_args`

Occurrences: 2

Context: ...t, True, min_bs, "fixed"),         ):             distributed_args = f"""--nproc_per_node={gpu_num}                 ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...d(model_name)     tokenizer.pad_token = tokenizer.eos_token      def tokenize_function(examples):         ret...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ...(     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torc...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `fixed_diff`

Occurrences: 2

Context: ..._loss[i]) for i in range(len(base_loss))]         fixed_diff = [abs(base_loss[i] - fixed_loss[i]) for i in ran...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `fixed_loss`

Occurrences: 2

Context: ...output_dir}/fixed_losses.json") as f:             fixed_loss = json.load(f)          broken_diff = [abs(base_l...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `fixed_losses`

Occurrences: 1

Context: ...s = json.load(f)         with open(f"{output_dir}/fixed_losses.json") as f:             fixed_loss = json.load(f...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...plit="train[:100]")     tokenizer = AutoTokenizer.from_pretrained(model_name)     tokenizer.pad_token = tokenizer.e...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ...ice)         min_bs = 2         output_dir = self.get_auto_remove_tmp_dir()         for gpu_num, enable, bs, name in (     ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...           execute_subprocess_async(cmd, env=self.get_env())         with open(f"{output_dir}/base_losses.j...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 2

Context: ...d_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     run_fir...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `gpu_num`

Occurrences: 2

Context: ..._dir = self.get_auto_remove_tmp_dir()         for gpu_num, enable, bs, name in (             (1, True, min_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `json`

Occurrences: 9

Context: ...import json  import datasets  from tests.trainer.test_trainer...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `learning_rate`

Occurrences: 1

Context: ...   training_args.max_steps = 10     training_args.learning_rate = 3e-4     training_args.disable_tqdm = True     ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...nfig = "wikitext-2-raw-v1"     dataset = datasets.load_dataset(dataset_name, dataset_config, split="train[:100]"...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `logging_steps`

Occurrences: 1

Context: ...callback = StoreLossCallback()      training_args.logging_steps = 1     training_args.max_steps = 10     training...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `loss_callback`

Occurrences: 3

Context: ...ModelForCausalLM.from_pretrained(model_name)      loss_callback = StoreLossCallback()      training_args.logging_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `master_port`

Occurrences: 1

Context: ... f"""--nproc_per_node={gpu_num}                 --master_port={get_torch_dist_unique_port()}                 {s...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ples):         return tokenizer(examples["text"], max_length=16, padding="max_length", truncation=True)      t...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ...training_args.logging_steps = 1     training_args.max_steps = 10     training_args.learning_rate = 3e-4     t...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `min_bs`

Occurrences: 4

Context: ...ount = backend_device_count(torch_device)         min_bs = 2         output_dir = self.get_auto_remove_tmp...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...ted_training(training_args):     set_seed(42)     model_name = "nickypro/tinyllama-15M"     dataset_name = "wi...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `nproc_per_node`

Occurrences: 1

Context: ...,         ):             distributed_args = f"""--nproc_per_node={gpu_num}                 --master_port={get_torc...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `output_dir`

Occurrences: 7

Context: ...ce_count(torch_device)         min_bs = 2         output_dir = self.get_auto_remove_tmp_dir()         for gpu_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...kenizer.from_pretrained(model_name)     tokenizer.pad_token = tokenizer.eos_token      def tokenize_function(...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...((TrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]     run_distributed_training(training_args) ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...      args = f"--output_dir {output_dir}/{name} --per_device_train_batch_size {bs} --average_tokens_across_devices {enable}".sp...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `relative_broken`

Occurrences: 2

Context: ...ss)         sum_broken = sum(broken_loss)         relative_broken = abs(sum_base - sum_broken) / max(sum_base, sum_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...rgs.dataloader_drop_last = True     training_args.report_to = []      trainer = Trainer(         model,      ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...rocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     run_first,     torch_device, )   class TestT...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `run_distributed_training`

Occurrences: 2

Context: ...      self.assertLess(relative_broken, 0.1)   def run_distributed_training(training_args):     set_seed(42)     model_name =...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...ue_port,     require_torch_multi_accelerator,     run_first,     torch_device, )   class TestTrainerDistribut...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.testing_utils import (     T...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `sum_base`

Occurrences: 3

Context: ..._loss[i]) for i in range(len(base_loss))]         sum_base = sum(base_loss)         sum_broken = sum(broken_...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `sum_broken`

Occurrences: 3

Context: ...loss))]         sum_base = sum(base_loss)         sum_broken = sum(broken_loss)         relative_broken = abs(...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `test_file_dir`

Occurrences: 1

Context: ...t_torch_dist_unique_port()}                 {self.test_file_dir}/test_trainer_distributed_loss.py             """...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `test_trainer`

Occurrences: 2

Context: ...import json  import datasets  from tests.trainer.test_trainer import StoreLossCallback from transformers import...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `test_trainer_distributed_loss`

Occurrences: 1

Context: ...ique_port()}                 {self.test_file_dir}/test_trainer_distributed_loss.py             """.split()             args = f"-...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...iningArguments,     set_seed, ) from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `tests.trainer.test_trainer`

Occurrences: 1

Context: ...import json  import datasets  from tests.trainer.test_trainer import StoreLossCallback from transformers import...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `tokenize_function`

Occurrences: 2

Context: ...okenizer.pad_token = tokenizer.eos_token      def tokenize_function(examples):         return tokenizer(examples["tex...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `tokenized_dataset`

Occurrences: 2

Context: ...h=16, padding="max_length", truncation=True)      tokenized_dataset = dataset.map(tokenize_function, batched=True)   ...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...quire_torch_multi_accelerator,     run_first,     torch_device, )   class TestTrainerDistributedLoss(TestCasePlu...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ...er(         model,         training_args,         train_dataset=tokenized_dataset,         callbacks=[loss_callba...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `training_args`

Occurrences: 11

Context: ...ative_broken, 0.1)   def run_distributed_training(training_args):     set_seed(42)     model_name = "nickypro/tin...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rainer.test_trainer import StoreLossCallback from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...iner,     TrainingArguments,     set_seed, ) from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_distributed_loss.py_docs.md)

