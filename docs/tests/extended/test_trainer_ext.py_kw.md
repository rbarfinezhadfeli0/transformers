# Keywords: test_trainer_ext.py

**File**: `tests/extended/test_trainer_ext.py`
**Keywords extracted**: 122

---

## Keyword Index

### `CaptureStderr`

Occurrences: 2

Context: ...zed  from transformers.testing_utils import (     CaptureStderr,     ExtendSysPath,     TestCasePlus,     backend...

[View in documentation](test_trainer_ext.py_docs.md)

### `ExtendSysPath`

Occurrences: 2

Context: ...ers.testing_utils import (     CaptureStderr,     ExtendSysPath,     TestCasePlus,     backend_device_count,     ...

[View in documentation](test_trainer_ext.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_trainer_ext.py_docs.md)

### `OptimizerNames`

Occurrences: 3

Context: ...):         from transformers.training_args import OptimizerNames          def train_and_return_metrics(optim: str)...

[View in documentation](test_trainer_ext.py_docs.md)

### `Path`

Occurrences: 2

Context: ...mport os import re import sys from pathlib import Path from unittest.mock import patch  from parameteriz...

[View in documentation](test_trainer_ext.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...mport (     CaptureStderr,     ExtendSysPath,     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_trainer_ext.py_docs.md)

### `TestTrainerExt`

Occurrences: 1

Context: ...Y = "sshleifer/tiny-mbart"   @require_torch class TestTrainerExt(TestCasePlus):     def run_seq2seq_quick(        ...

[View in documentation](test_trainer_ext.py_docs.md)

### `TrainerState`

Occurrences: 4

Context: ...vice, ) from transformers.trainer_callback import TrainerState from transformers.trainer_utils import set_seed  ...

[View in documentation](test_trainer_ext.py_docs.md)

### `args_eval`

Occurrences: 2

Context: ...    --report_to none         """.split()          args_eval = f"""             --do_eval             --per_de...

[View in documentation](test_trainer_ext.py_docs.md)

### `args_predict`

Occurrences: 2

Context: ...ps {str(eval_steps)}         """.split()          args_predict = ["--do_predict"]          args = []         if ...

[View in documentation](test_trainer_ext.py_docs.md)

### `args_train`

Occurrences: 2

Context: ...tput_dir = self.get_auto_remove_tmp_dir()         args_train = f"""             --model_name_or_path {model_na...

[View in documentation](test_trainer_ext.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...eStderr,     ExtendSysPath,     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist...

[View in documentation](test_trainer_ext.py_docs.md)

### `data_dir`

Occurrences: 4

Context: ... n_gpus_to_use: int | None = None,     ):         data_dir = self.test_file_dir / "../fixtures/tests_samples...

[View in documentation](test_trainer_ext.py_docs.md)

### `distributed_args`

Occurrences: 2

Context: ...r_port = get_torch_dist_unique_port()             distributed_args = f"""                 -m torch.distributed.run  ...

[View in documentation](test_trainer_ext.py_docs.md)

### `do_eval`

Occurrences: 10

Context: ...ith_generate=True,         do_train=True,         do_eval=True,         do_predict=True,         n_gpus_to_...

[View in documentation](test_trainer_ext.py_docs.md)

### `do_predict`

Occurrences: 9

Context: ...     do_train=True,         do_eval=True,         do_predict=True,         n_gpus_to_use=None,     ):         ...

[View in documentation](test_trainer_ext.py_docs.md)

### `do_train`

Occurrences: 7

Context: ...None,         predict_with_generate=True,         do_train=True,         do_eval=True,         do_predict=Tr...

[View in documentation](test_trainer_ext.py_docs.md)

### `eval_bleu`

Occurrences: 3

Context: ...    if predict_with_generate:             assert "eval_bleu" in first_step_stats              last_step_stats...

[View in documentation](test_trainer_ext.py_docs.md)

### `eval_loss`

Occurrences: 6

Context: ...          eval_metrics = [log for log in logs if "eval_loss" in log]          first_step_stats = eval_metrics...

[View in documentation](test_trainer_ext.py_docs.md)

### `eval_metrics`

Occurrences: 6

Context: ...self.skipTest(reason="do_eval is False")          eval_metrics = [log for log in logs if "eval_loss" in log]    ...

[View in documentation](test_trainer_ext.py_docs.md)

### `eval_steps`

Occurrences: 6

Context: ...       output_dir = self.run_trainer(             eval_steps=1,             max_len=12,             model_name...

[View in documentation](test_trainer_ext.py_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...  --val_max_target_length {max_len}             --eval_strategy steps             --eval_steps {str(eval_steps)} ...

[View in documentation](test_trainer_ext.py_docs.md)

### `examples_dir_str`

Occurrences: 1

Context: ...--master_port={master_port}                 {self.examples_dir_str}/pytorch/translation/run_translation.py          ...

[View in documentation](test_trainer_ext.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ...,     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_bits...

[View in documentation](test_trainer_ext.py_docs.md)

### `expected_savings`

Occurrences: 3

Context: ... # that we have at least 120MB in savings         expected_savings = 120          # uncomment the following if this ...

[View in documentation](test_trainer_ext.py_docs.md)

### `experiment_id`

Occurrences: 2

Context: ...ator     def test_trainer_log_level_replica(self, experiment_id):         # as each sub-test is slow-ish split in...

[View in documentation](test_trainer_ext.py_docs.md)

### `extra_args`

Occurrences: 2

Context: ...ics(optim: str) -> tuple[int, float]:             extra_args = "--skip_memory_metrics 0"              output_d...

[View in documentation](test_trainer_ext.py_docs.md)

### `extra_args_str`

Occurrences: 13

Context: ...         self,         distributed=False,         extra_args_str=None,         predict_with_generate=True,        ...

[View in documentation](test_trainer_ext.py_docs.md)

### `first_step_stats`

Occurrences: 4

Context: ...g for log in logs if "eval_loss" in log]          first_step_stats = eval_metrics[0]         if predict_with_generat...

[View in documentation](test_trainer_ext.py_docs.md)

### `generated_predictions`

Occurrences: 1

Context: ...th.basename(p) for p in contents}         assert "generated_predictions.txt" in contents         assert "predict_results....

[View in documentation](test_trainer_ext.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ...ests_samples/wmt_en_ro"         output_dir = self.get_auto_remove_tmp_dir()         args_train = f"""             --model_n...

[View in documentation](test_trainer_ext.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...           execute_subprocess_async(cmd, env=self.get_env())         else:             testargs = ["run_tra...

[View in documentation](test_trainer_ext.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 2

Context: ...d_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_alloc_mem_bnb`

Occurrences: 7

Context: ...ames.ADAMW_TORCH.value)         gpu_peak_mem_bnb, gpu_alloc_mem_bnb, loss_bnb = train_and_return_metrics(OptimizerNam...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_alloc_mem_diff`

Occurrences: 4

Context: ..._metrics(OptimizerNames.ADAMW_BNB.value)          gpu_alloc_mem_diff = gpu_alloc_mem_orig - gpu_alloc_mem_bnb         ...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_alloc_mem_mb`

Occurrences: 2

Context: ...train_mem_gpu_peaked_delta"] / 2**20)             gpu_alloc_mem_mb = int(logs[0]["train_mem_gpu_alloc_delta"] / 2**2...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_alloc_mem_orig`

Occurrences: 7

Context: ...pu_alloc_mem_mb, loss          gpu_peak_mem_orig, gpu_alloc_mem_orig, loss_orig = train_and_return_metrics(OptimizerNa...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_peak_mem_bnb`

Occurrences: 5

Context: ...metrics(OptimizerNames.ADAMW_TORCH.value)         gpu_peak_mem_bnb, gpu_alloc_mem_bnb, loss_bnb = train_and_return_m...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_peak_mem_diff`

Occurrences: 2

Context: ...- requires py38 for a new print feature         # gpu_peak_mem_diff = gpu_peak_mem_orig - gpu_peak_mem_bnb         # ...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_peak_mem_mb`

Occurrences: 2

Context: ...r, "trainer_state.json")).log_history             gpu_peak_mem_mb = int(logs[0]["train_mem_gpu_peaked_delta"] / 2**...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_peak_mem_orig`

Occurrences: 5

Context: ... gpu_peak_mem_mb, gpu_alloc_mem_mb, loss          gpu_peak_mem_orig, gpu_alloc_mem_orig, loss_orig = train_and_return...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_total_mem_bnb`

Occurrences: 5

Context: ... = gpu_peak_mem_orig + gpu_alloc_mem_orig         gpu_total_mem_bnb = gpu_peak_mem_bnb + gpu_alloc_mem_bnb         gp...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_total_mem_diff`

Occurrences: 5

Context: ...nb = gpu_peak_mem_bnb + gpu_alloc_mem_bnb         gpu_total_mem_diff = gpu_total_mem_orig - gpu_total_mem_bnb         ...

[View in documentation](test_trainer_ext.py_docs.md)

### `gpu_total_mem_orig`

Occurrences: 5

Context: ...= gpu_alloc_mem_orig - gpu_alloc_mem_bnb          gpu_total_mem_orig = gpu_peak_mem_orig + gpu_alloc_mem_orig         ...

[View in documentation](test_trainer_ext.py_docs.md)

### `group_by_length`

Occurrences: 1

Context: ...     --save_steps {str(eval_steps)}             --group_by_length             --label_smoothing_factor 0.1         ...

[View in documentation](test_trainer_ext.py_docs.md)

### `label_smoothing_factor`

Occurrences: 1

Context: ...eps)}             --group_by_length             --label_smoothing_factor 0.1             --target_lang ro_RO             -...

[View in documentation](test_trainer_ext.py_docs.md)

### `last_step_stats`

Occurrences: 6

Context: ...sert "eval_bleu" in first_step_stats              last_step_stats = eval_metrics[-1]             assert isinstance(...

[View in documentation](test_trainer_ext.py_docs.md)

### `learning_rate`

Occurrences: 5

Context: ...             model_name=MARIAN_MODEL,             learning_rate=3e-4,             num_train_epochs=10,           ...

[View in documentation](test_trainer_ext.py_docs.md)

### `load_from_json`

Occurrences: 3

Context: ...pus_to_use,         )         logs = TrainerState.load_from_json(os.path.join(output_dir, "trainer_state.json")).l...

[View in documentation](test_trainer_ext.py_docs.md)

### `log_history`

Occurrences: 3

Context: ...n(os.path.join(output_dir, "trainer_state.json")).log_history          if not do_eval:             self.skipTes...

[View in documentation](test_trainer_ext.py_docs.md)

### `log_info_string`

Occurrences: 2

Context: ...            "n_gpus_to_use": 2,         }         log_info_string = "Running training"         with CaptureStderr()...

[View in documentation](test_trainer_ext.py_docs.md)

### `log_level`

Occurrences: 7

Context: ...periments = {             # test with the default log_level - should be info and thus log info once          ...

[View in documentation](test_trainer_ext.py_docs.md)

### `log_level_replica`

Occurrences: 6

Context: ...s": 1},             # test with low log_level and log_level_replica - should be noisy on all processes             # ...

[View in documentation](test_trainer_ext.py_docs.md)

### `logging_steps`

Occurrences: 1

Context: ..._rate}             --warmup_steps 8             --logging_steps 0             --logging_strategy no             -...

[View in documentation](test_trainer_ext.py_docs.md)

### `logging_strategy`

Occurrences: 1

Context: ...eps 8             --logging_steps 0             --logging_strategy no             --save_steps {str(eval_steps)}    ...

[View in documentation](test_trainer_ext.py_docs.md)

### `loss_bnb`

Occurrences: 4

Context: ...lue)         gpu_peak_mem_bnb, gpu_alloc_mem_bnb, loss_bnb = train_and_return_metrics(OptimizerNames.ADAMW_B...

[View in documentation](test_trainer_ext.py_docs.md)

### `loss_orig`

Occurrences: 4

Context: ...s          gpu_peak_mem_orig, gpu_alloc_mem_orig, loss_orig = train_and_return_metrics(OptimizerNames.ADAMW_T...

[View in documentation](test_trainer_ext.py_docs.md)

### `master_port`

Occurrences: 3

Context: ... = backend_device_count(torch_device)             master_port = get_torch_dist_unique_port()             distri...

[View in documentation](test_trainer_ext.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math import os import re import sys from pathlib impor...

[View in documentation](test_trainer_ext.py_docs.md)

### `max_eval_samples`

Occurrences: 1

Context: ...     --per_device_eval_batch_size 4             --max_eval_samples 8             --val_max_target_length {max_len}  ...

[View in documentation](test_trainer_ext.py_docs.md)

### `max_len`

Occurrences: 7

Context: ...un_trainer(             eval_steps=1,             max_len=12,             model_name=MBART_TINY,           ...

[View in documentation](test_trainer_ext.py_docs.md)

### `max_source_length`

Occurrences: 1

Context: ...}             --max_train_samples 8             --max_source_length {max_len}             --max_target_length {max_le...

[View in documentation](test_trainer_ext.py_docs.md)

### `max_target_length`

Occurrences: 1

Context: ...      --max_source_length {max_len}             --max_target_length {max_len}             --do_train             --nu...

[View in documentation](test_trainer_ext.py_docs.md)

### `max_train_samples`

Occurrences: 1

Context: ...          --output_dir {output_dir}             --max_train_samples 8             --max_source_length {max_len}      ...

[View in documentation](test_trainer_ext.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...eval_steps=1,             max_len=12,             model_name=MBART_TINY,             num_train_epochs=1,      ...

[View in documentation](test_trainer_ext.py_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ...tmp_dir()         args_train = f"""             --model_name_or_path {model_name}             --train_file {data_dir}/...

[View in documentation](test_trainer_ext.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ... that the trainer can handle non-distributed with n_gpu > 1     @require_torch_multi_accelerator     def ...

[View in documentation](test_trainer_ext.py_docs.md)

### `n_gpus_to_use`

Occurrences: 9

Context: ...   do_eval=True,         do_predict=True,         n_gpus_to_use=None,     ):         output_dir = self.run_traine...

[View in documentation](test_trainer_ext.py_docs.md)

### `n_matches`

Occurrences: 7

Context: ... once             "base": {"extra_args_str": "", "n_matches": 1},             # test with low log_level and l...

[View in documentation](test_trainer_ext.py_docs.md)

### `nproc_per_node`

Occurrences: 1

Context: ...       -m torch.distributed.run                 --nproc_per_node={n_gpus_to_use}                 --master_port={ma...

[View in documentation](test_trainer_ext.py_docs.md)

### `num_train_epochs`

Occurrences: 6

Context: ...2,             model_name=MBART_TINY,             num_train_epochs=1,             distributed=distributed,          ...

[View in documentation](test_trainer_ext.py_docs.md)

### `output_dir`

Occurrences: 11

Context: ...=True,         n_gpus_to_use=None,     ):         output_dir = self.run_trainer(             eval_steps=1,    ...

[View in documentation](test_trainer_ext.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...import Path from unittest.mock import patch  from parameterized import parameterized  from transformers.testing_u...

[View in documentation](test_trainer_ext.py_docs.md)

### `patch`

Occurrences: 2

Context: ...rom pathlib import Path from unittest.mock import patch  from parameterized import parameterized  from tr...

[View in documentation](test_trainer_ext.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...  import math import os import re import sys from pathlib import Path from unittest.mock import patch  from...

[View in documentation](test_trainer_ext.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...s_eval = f"""             --do_eval             --per_device_eval_batch_size 4             --max_eval_samples 8             --...

[View in documentation](test_trainer_ext.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...rain_epochs {str(num_train_epochs)}             --per_device_train_batch_size 4             --learning_rate {learning_rate}    ...

[View in documentation](test_trainer_ext.py_docs.md)

### `predict_results`

Occurrences: 1

Context: ...ated_predictions.txt" in contents         assert "predict_results.json" in contents      @slow     @require_bitsand...

[View in documentation](test_trainer_ext.py_docs.md)

### `predict_with_generate`

Occurrences: 8

Context: ...buted=False,         extra_args_str=None,         predict_with_generate=True,         do_train=True,         do_eval=True...

[View in documentation](test_trainer_ext.py_docs.md)

### `report_to`

Occurrences: 1

Context: ..._RO             --source_lang en_XX             --report_to none         """.split()          args_eval = f""...

[View in documentation](test_trainer_ext.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...rocess_async,     get_torch_dist_unique_port,     require_bitsandbytes,     require_torch,     require_torch_multi_accel...

[View in documentation](test_trainer_ext.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...h_dist_unique_port,     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     require...

[View in documentation](test_trainer_ext.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 4

Context: ...     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     require_torch_non_multi_accelerator,     slo...

[View in documentation](test_trainer_ext.py_docs.md)

### `require_torch_non_multi_accelerator`

Occurrences: 2

Context: ...e_torch,     require_torch_multi_accelerator,     require_torch_non_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_trainer_ext.py_docs.md)

### `run_seq2seq_quick`

Occurrences: 5

Context: ...torch class TestTrainerExt(TestCasePlus):     def run_seq2seq_quick(         self,         distributed=False,        ...

[View in documentation](test_trainer_ext.py_docs.md)

### `run_trainer`

Occurrences: 4

Context: ...pus_to_use=None,     ):         output_dir = self.run_trainer(             eval_steps=1,             max_len=12...

[View in documentation](test_trainer_ext.py_docs.md)

### `run_translation`

Occurrences: 3

Context: ...r}/../../examples/pytorch/translation"):     from run_translation import main  # noqa   set_seed(42) MARIAN_MODEL =...

[View in documentation](test_trainer_ext.py_docs.md)

### `save_steps`

Occurrences: 1

Context: ...0             --logging_strategy no             --save_steps {str(eval_steps)}             --group_by_length  ...

[View in documentation](test_trainer_ext.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ainerState from transformers.trainer_utils import set_seed   bindir = os.path.abspath(os.path.dirname(__file...

[View in documentation](test_trainer_ext.py_docs.md)

### `skip_memory_metrics`

Occurrences: 1

Context: ...-> tuple[int, float]:             extra_args = "--skip_memory_metrics 0"              output_dir = self.run_trainer(   ...

[View in documentation](test_trainer_ext.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ...0.1             --target_lang ro_RO             --source_lang en_XX             --report_to none         """.sp...

[View in documentation](test_trainer_ext.py_docs.md)

### `src_dir_str`

Occurrences: 1

Context: ...           # print(" ".join([f"\nPYTHONPATH={self.src_dir_str}"] +cmd)); die             execute_subprocess_asy...

[View in documentation](test_trainer_ext.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ...       --label_smoothing_factor 0.1             --target_lang ro_RO             --source_lang en_XX            ...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_file`

Occurrences: 1

Context: ...validation_file {data_dir}/val.json             --test_file {data_dir}/test.json             --output_dir {ou...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_file_dir`

Occurrences: 1

Context: ...int | None = None,     ):         data_dir = self.test_file_dir / "../fixtures/tests_samples/wmt_en_ro"         o...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_run_seq2seq`

Occurrences: 1

Context: ...(n_matches, data["n_matches"])      @slow     def test_run_seq2seq(self):         output_dir = self.run_trainer(    ...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_run_seq2seq_bnb`

Occurrences: 1

Context: ...ents      @slow     @require_bitsandbytes     def test_run_seq2seq_bnb(self):         from transformers.training_args im...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_run_seq2seq_ddp`

Occurrences: 1

Context: ... > 1     @require_torch_multi_accelerator     def test_run_seq2seq_ddp(self):         self.run_seq2seq_quick(distributed...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_run_seq2seq_dp`

Occurrences: 1

Context: ... > 1     @require_torch_multi_accelerator     def test_run_seq2seq_dp(self):         self.run_seq2seq_quick(distributed...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_run_seq2seq_no_dist`

Occurrences: 1

Context: ...     @require_torch_non_multi_accelerator     def test_run_seq2seq_no_dist(self):         self.run_seq2seq_quick()      # ve...

[View in documentation](test_trainer_ext.py_docs.md)

### `test_trainer_log_level_replica`

Occurrences: 1

Context: ...d"])     @require_torch_multi_accelerator     def test_trainer_log_level_replica(self, experiment_id):         # as each sub-test ...

[View in documentation](test_trainer_ext.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...meterized import parameterized  from transformers.testing_utils import (     CaptureStderr,     ExtendSysPath,   ...

[View in documentation](test_trainer_ext.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...     data_dir = self.test_file_dir / "../fixtures/tests_samples/wmt_en_ro"         output_dir = self.get_auto_rem...

[View in documentation](test_trainer_ext.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...equire_torch_non_multi_accelerator,     slow,     torch_device, ) from transformers.trainer_callback import Trai...

[View in documentation](test_trainer_ext.py_docs.md)

### `train_and_return_metrics`

Occurrences: 3

Context: ....training_args import OptimizerNames          def train_and_return_metrics(optim: str) -> tuple[int, float]:             ext...

[View in documentation](test_trainer_ext.py_docs.md)

### `train_file`

Occurrences: 1

Context: ...  --model_name_or_path {model_name}             --train_file {data_dir}/train.json             --validation_fi...

[View in documentation](test_trainer_ext.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...loc_delta"] / 2**20)              loss = logs[0]["train_loss"]             return gpu_peak_mem_mb, gpu_alloc_m...

[View in documentation](test_trainer_ext.py_docs.md)

### `train_mem_gpu_alloc_delta`

Occurrences: 1

Context: ...**20)             gpu_alloc_mem_mb = int(logs[0]["train_mem_gpu_alloc_delta"] / 2**20)              loss = logs[0]["train_los...

[View in documentation](test_trainer_ext.py_docs.md)

### `train_mem_gpu_peaked_delta`

Occurrences: 1

Context: ...istory             gpu_peak_mem_mb = int(logs[0]["train_mem_gpu_peaked_delta"] / 2**20)             gpu_alloc_mem_mb = int(log...

[View in documentation](test_trainer_ext.py_docs.md)

### `trainer_callback`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_callback import TrainerState from transformers.trainer_uti...

[View in documentation](test_trainer_ext.py_docs.md)

### `trainer_state`

Occurrences: 3

Context: ...nerState.load_from_json(os.path.join(output_dir, "trainer_state.json")).log_history          if not do_eval:     ...

[View in documentation](test_trainer_ext.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...er_callback import TrainerState from transformers.trainer_utils import set_seed   bindir = os.path.abspath(os.pat...

[View in documentation](test_trainer_ext.py_docs.md)

### `training_args`

Occurrences: 1

Context: ..._run_seq2seq_bnb(self):         from transformers.training_args import OptimizerNames          def train_and_retu...

[View in documentation](test_trainer_ext.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ch  from parameterized import parameterized  from transformers.testing_utils import (     CaptureStderr,     ExtendSysPath,   ...

[View in documentation](test_trainer_ext.py_docs.md)

### `transformers.trainer_callback`

Occurrences: 1

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.trainer_callback import TrainerState from transformers.trainer_uti...

[View in documentation](test_trainer_ext.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...formers.trainer_callback import TrainerState from transformers.trainer_utils import set_seed   bindir = os.path.abspath(os.pat...

[View in documentation](test_trainer_ext.py_docs.md)

### `transformers.training_args`

Occurrences: 1

Context: ...     def test_run_seq2seq_bnb(self):         from transformers.training_args import OptimizerNames          def train_and_retu...

[View in documentation](test_trainer_ext.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...mport re import sys from pathlib import Path from unittest.mock import patch  from parameterized import parameter...

[View in documentation](test_trainer_ext.py_docs.md)

### `val_max_target_length`

Occurrences: 1

Context: ... 4             --max_eval_samples 8             --val_max_target_length {max_len}             --eval_strategy steps      ...

[View in documentation](test_trainer_ext.py_docs.md)

### `validation_file`

Occurrences: 1

Context: ... --train_file {data_dir}/train.json             --validation_file {data_dir}/val.json             --test_file {data...

[View in documentation](test_trainer_ext.py_docs.md)

### `warmup_steps`

Occurrences: 1

Context: ...    --learning_rate {learning_rate}             --warmup_steps 8             --logging_steps 0             --log...

[View in documentation](test_trainer_ext.py_docs.md)

### `wmt_en_ro`

Occurrences: 1

Context: ...= self.test_file_dir / "../fixtures/tests_samples/wmt_en_ro"         output_dir = self.get_auto_remove_tmp_di...

[View in documentation](test_trainer_ext.py_docs.md)

