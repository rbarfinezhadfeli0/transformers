# Keywords: test_fsdp.py

**File**: `tests/fsdp/test_fsdp.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AssertionError`

Occurrences: 2

Context: ...      )         except:  # noqa             raise AssertionError("CPU offloading failed with FSDP!")      @require...

[View in documentation](test_fsdp.py_docs.md)

### `BertLayer`

Occurrences: 6

Context: ...DICT         --fsdp_transformer_layer_cls_to_wrap BertLayer""".split()     return f"torchrun --nnodes 1 --npr...

[View in documentation](test_fsdp.py_docs.md)

### `FSDP2_PYTORCH_VERSION`

Occurrences: 2

Context: ...SION):     from accelerate.utils.constants import FSDP2_PYTORCH_VERSION      require_fsdp_v2_version = partial(require_fs...

[View in documentation](test_fsdp.py_docs.md)

### `FSDPOption`

Occurrences: 5

Context: ...ainerState from transformers.trainer_utils import FSDPOption, set_seed from transformers.utils import (     is...

[View in documentation](test_fsdp.py_docs.md)

### `FSDP_MODEL_NAME`

Occurrences: 5

Context: ...available():     from transformers.trainer import FSDP_MODEL_NAME  # default torch.distributed port DEFAULT_MASTER_...

[View in documentation](test_fsdp.py_docs.md)

### `FSDP_SHARDING_STRATEGY`

Occurrences: 2

Context: ...ble():     from accelerate.utils.constants import FSDP_SHARDING_STRATEGY   FSDP2_ACCELERATE_VERSION = "1.6.0" require_acce...

[View in documentation](test_fsdp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_fsdp.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...           "fsdp_transformer_layer_cls_to_wrap": "LlamaDecoderLayer",             "fsdp_use_orig_params": True,      ...

[View in documentation](test_fsdp.py_docs.md)

### `SkipTest`

Occurrences: 2

Context: ...p_cpu_offloading.py"):             raise unittest.SkipTest("FSDP CPU offloading script not found!")         ...

[View in documentation](test_fsdp.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_fsdp.py_docs.md)

### `TrainerIntegrationCommon`

Occurrences: 2

Context: ...st_trainer from tests.trainer.test_trainer import TrainerIntegrationCommon  # noqa from transformers import is_torch_availab...

[View in documentation](test_fsdp.py_docs.md)

### `TrainerIntegrationFSDP`

Occurrences: 1

Context: ...quire_accelerate @require_torch_accelerator class TrainerIntegrationFSDP(TestCasePlus, TrainerIntegrationCommon):     def ...

[View in documentation](test_fsdp.py_docs.md)

### `TrainerState`

Occurrences: 2

Context: ...vice, ) from transformers.trainer_callback import TrainerState from transformers.trainer_utils import FSDPOption...

[View in documentation](test_fsdp.py_docs.md)

### `_parameterized_custom_name_func`

Occurrences: 6

Context: ..._gpus} --master-port {master_port}".split()   def _parameterized_custom_name_func(func, param_num, param):     # customize the test...

[View in documentation](test_fsdp.py_docs.md)

### `accelerate.utils.constants`

Occurrences: 2

Context: ...l="info")  if is_accelerate_available():     from accelerate.utils.constants import FSDP_SHARDING_STRATEGY   FSDP2_ACCELERATE_...

[View in documentation](test_fsdp.py_docs.md)

### `accelerate_fsdp_config`

Occurrences: 4

Context: ...        "WORLD_SIZE": "1",         }         self.accelerate_fsdp_config = {             "fsdp_activation_checkpointing": ...

[View in documentation](test_fsdp.py_docs.md)

### `activation_checkpointing`

Occurrences: 1

Context: ..."cpu_ram_efficient_loading": "true",             "activation_checkpointing": "false",             "min_num_params": 1,      ...

[View in documentation](test_fsdp.py_docs.md)

### `adamw_torch`

Occurrences: 3

Context: ... optimizers             fsdp_args += ["--optim", "adamw_torch"]         script = [f"{self.examples_dir_str}/pyt...

[View in documentation](test_fsdp.py_docs.md)

### `auto_wrap`

Occurrences: 6

Context: ...            "fsdp": f"{sharding_strategy} offload auto_wrap",             "fsdp_config": self.accelerate_fsdp...

[View in documentation](test_fsdp.py_docs.md)

### `backend_device_count`

Occurrences: 3

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess_async,     mockenv_contex...

[View in documentation](test_fsdp.py_docs.md)

### `backward_prefetch`

Occurrences: 1

Context: ...     }          self.fsdp_config = {             "backward_prefetch": "BACKWARD_PRE",             "forward_prefetch":...

[View in documentation](test_fsdp.py_docs.md)

### `ckpt`

Occurrences: 2

Context: ... script, args, output_dir)          # resume from ckpt         checkpoint = os.path.join(output_dir, "ch...

[View in documentation](test_fsdp.py_docs.md)

### `cpu_ram_efficient_loading`

Occurrences: 1

Context: ...       "sync_module_states": "true",             "cpu_ram_efficient_loading": "true",             "activation_checkpointing":...

[View in documentation](test_fsdp.py_docs.md)

### `do_eval`

Occurrences: 1

Context: ...}             --save_strategy epoch             --do_eval             --eval_strategy epoch             --r...

[View in documentation](test_fsdp.py_docs.md)

### `do_train`

Occurrences: 1

Context: ...          --output_dir {output_dir}             --do_train             --max_seq_length 128             --pe...

[View in documentation](test_fsdp.py_docs.md)

### `dummy_fsdp_config`

Occurrences: 2

Context: ..._cpu_offloading.py --config utils/testing_scripts/dummy_fsdp_config.yml",                 shell=True,                ...

[View in documentation](test_fsdp.py_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...trategy epoch             --do_eval             --eval_strategy epoch             --report_to none         """ ...

[View in documentation](test_fsdp.py_docs.md)

### `examples_dir_str`

Occurrences: 5

Context: ...-optim", "adamw_torch"]         script = [f"{self.examples_dir_str}/pytorch/text-classification/run_glue.py"]       ...

[View in documentation](test_fsdp.py_docs.md)

### `execute_subprocess_async`

Occurrences: 5

Context: ...(     TestCasePlus,     backend_device_count,     execute_subprocess_async,     mockenv_context,     require_accelerate,    ...

[View in documentation](test_fsdp.py_docs.md)

### `folder_name`

Occurrences: 6

Context: ...          any(                 FSDP_MODEL_NAME in folder_name                 for folder_name in os.listdir(che...

[View in documentation](test_fsdp.py_docs.md)

### `forward_prefetch`

Occurrences: 1

Context: ..."backward_prefetch": "BACKWARD_PRE",             "forward_prefetch": "false",             "limit_all_gathers": "fals...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_activation_checkpointing`

Occurrences: 1

Context: ...     self.accelerate_fsdp_config = {             "fsdp_activation_checkpointing": False,             "fsdp_auto_wrap_policy": "TR...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_args`

Occurrences: 11

Context: ...tput_dir, 1, 50).split() + [f"--{dtype}"]         fsdp_args = ["--fsdp", f"{sharding_strategy} auto_wrap", "-...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_auto_wrap_policy`

Occurrences: 3

Context: ...s_port {master_port}         --use_fsdp         --fsdp_auto_wrap_policy TRANSFORMER_BASED_WRAP         --fsdp_state_dict_...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_backward_prefetch`

Occurrences: 1

Context: ...p_policy": "TRANSFORMER_BASED_WRAP",             "fsdp_backward_prefetch": "BACKWARD_PRE",             "fsdp_cpu_ram_effic...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_config`

Occurrences: 21

Context: ...       "fsdp_version": 1,         }          self.fsdp_config = {             "backward_prefetch": "BACKWARD_PR...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_cpu_offloading`

Occurrences: 4

Context: ...     if not os.path.exists("utils/testing_scripts/fsdp_cpu_offloading.py"):             raise unittest.SkipTest("FSDP C...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_cpu_ram_efficient_loading`

Occurrences: 1

Context: ..._backward_prefetch": "BACKWARD_PRE",             "fsdp_cpu_ram_efficient_loading": True,             "fsdp_forward_prefetch": Fals...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_forward_prefetch`

Occurrences: 1

Context: ...dp_cpu_ram_efficient_loading": True,             "fsdp_forward_prefetch": False,             "fsdp_offload_params": False...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_offload_params`

Occurrences: 1

Context: ...     "fsdp_forward_prefetch": False,             "fsdp_offload_params": False,             "fsdp_reshard_after_forward"...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_reshard_after_forward`

Occurrences: 1

Context: ...       "fsdp_offload_params": False,             "fsdp_reshard_after_forward": "FULL_SHARD",             "fsdp_state_dict_type...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_sharding_strategy`

Occurrences: 1

Context: ...             fsdp_config = f"""                 --fsdp_sharding_strategy {FSDP_SHARDING_STRATEGY.index(sharding_strategy.u...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_state_dict_type`

Occurrences: 3

Context: ...auto_wrap_policy TRANSFORMER_BASED_WRAP         --fsdp_state_dict_type SHARDED_STATE_DICT         --fsdp_transformer_lay...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_sync_module_states`

Occurrences: 1

Context: ...state_dict_type": "FULL_STATE_DICT",             "fsdp_sync_module_states": True,             "fsdp_transformer_layer_cls_t...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_transformer_layer_cls_to_wrap`

Occurrences: 7

Context: ...fsdp_state_dict_type SHARDED_STATE_DICT         --fsdp_transformer_layer_cls_to_wrap BertLayer""".split()     return f"torchrun --nnod...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_use_orig_params`

Occurrences: 1

Context: ...r_cls_to_wrap": "LlamaDecoderLayer",             "fsdp_use_orig_params": True,             "fsdp_version": 1,         } ...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_version`

Occurrences: 3

Context: ...       "fsdp_use_orig_params": True,             "fsdp_version": 1,         }          self.fsdp_config = {     ...

[View in documentation](test_fsdp.py_docs.md)

### `full_shard`

Occurrences: 4

Context: ...:     dtypes += ["fp16"]  sharding_strategies = ["full_shard", "shard_grad_op"] state_dict_types = ["FULL_STAT...

[View in documentation](test_fsdp.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import os import subprocess import unittest from functools import partial  from parameterized import paramet...

[View in documentation](test_fsdp.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 7

Context: ...rding_strategy, dtype):         output_dir = self.get_auto_remove_tmp_dir()         kwargs = {             "output_dir": ou...

[View in documentation](test_fsdp.py_docs.md)

### `get_base_args`

Occurrences: 6

Context: ...r_cls_to_wrap": "BertLayer"}'         args = self.get_base_args(output_dir, 1, 50).split() + [f"--{dtype}"]      ...

[View in documentation](test_fsdp.py_docs.md)

### `get_env`

Occurrences: 4

Context: ...gs         execute_subprocess_async(cmd, env=self.get_env())      @parameterized.expand(params, name_func=_...

[View in documentation](test_fsdp.py_docs.md)

### `get_launcher`

Occurrences: 5

Context: ...re_fsdp, min_version=FSDP2_PYTORCH_VERSION)   def get_launcher(distributed=False, use_accelerate=False):     # 1...

[View in documentation](test_fsdp.py_docs.md)

### `get_master_port`

Occurrences: 4

Context: ...sharding_strategies, dtypes))  set_seed(42)   def get_master_port(real_launcher=False):     """     When using a si...

[View in documentation](test_fsdp.py_docs.md)

### `get_regression_trainer`

Occurrences: 4

Context: ... to restore original logging level pre #21700     get_regression_trainer = partial(tests.trainer.test_trainer.get_regressi...

[View in documentation](test_fsdp.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 1

Context: ...gs(output_dir, 1, 50).split() + [f"--{dtype}", "--gradient_accumulation_steps", "2"]         fsdp_args = ["--fsdp", f"{sharding...

[View in documentation](test_fsdp.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ...on, set_seed from transformers.utils import (     is_accelerate_available,     is_torch_bf16_available_on_device,     is_to...

[View in documentation](test_fsdp.py_docs.md)

### `is_fsdp_ckpt`

Occurrences: 4

Context: ...me_from_checkpoint {checkpoint}".split()          is_fsdp_ckpt = os.path.isdir(checkpoint) and (             # t...

[View in documentation](test_fsdp.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ntegrationCommon  # noqa from transformers import is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_fsdp.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import itertools import os import subprocess import unittest from ...

[View in documentation](test_fsdp.py_docs.md)

### `learning_rate`

Occurrences: 9

Context: ...": 128,             "save_steps": 5,             "learning_rate": 0.1,             "fsdp": f"{sharding_strategy} ...

[View in documentation](test_fsdp.py_docs.md)

### `limit_all_gathers`

Occurrences: 1

Context: ...        "forward_prefetch": "false",             "limit_all_gathers": "false",             "use_orig_params": "true",...

[View in documentation](test_fsdp.py_docs.md)

### `load_from_json`

Occurrences: 1

Context: ..., env=self.get_env())         logs = TrainerState.load_from_json(os.path.join(output_dir, "trainer_state.json")).l...

[View in documentation](test_fsdp.py_docs.md)

### `log_history`

Occurrences: 1

Context: ...n(os.path.join(output_dir, "trainer_state.json")).log_history         return logs      def get_base_args(self, ...

[View in documentation](test_fsdp.py_docs.md)

### `log_level`

Occurrences: 1

Context: ...ests.trainer.test_trainer.get_regression_trainer, log_level="info")  if is_accelerate_available():     from a...

[View in documentation](test_fsdp.py_docs.md)

### `logging_steps`

Occurrences: 3

Context: ...  def get_base_args(self, output_dir, num_epochs, logging_steps):         return f"""             --model_name_or...

[View in documentation](test_fsdp.py_docs.md)

### `logs_resume`

Occurrences: 4

Context: ... )         self.assertTrue(is_fsdp_ckpt)          logs_resume = self.run_cmd_and_get_logs(             use_acce...

[View in documentation](test_fsdp.py_docs.md)

### `lr_scheduler_type`

Occurrences: 1

Context: ...    --num_train_epochs {num_epochs}             --lr_scheduler_type cosine             --logging_steps {logging_steps...

[View in documentation](test_fsdp.py_docs.md)

### `main_process_port`

Occurrences: 2

Context: ...unch         --num_processes {num_gpus}         --main_process_port {master_port}         --use_fsdp         --fsdp_a...

[View in documentation](test_fsdp.py_docs.md)

### `master_port`

Occurrences: 7

Context: ...ce_count(torch_device)) if distributed else 1     master_port = get_master_port(real_launcher=True)     if use_...

[View in documentation](test_fsdp.py_docs.md)

### `master_port_base`

Occurrences: 4

Context: ...ing to be used, or the emulated one      """      master_port_base = os.environ.get("DS_TEST_PORT", DEFAULT_MASTER_P...

[View in documentation](test_fsdp.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...{output_dir}             --do_train             --max_seq_length 128             --per_device_train_batch_size 16 ...

[View in documentation](test_fsdp.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ...gs(output_dir, 1, 50).split() + [f"--{dtype}", "--max_steps", "10"]         fsdp_config = '{"fsdp_transformer...

[View in documentation](test_fsdp.py_docs.md)

### `min_num_params`

Occurrences: 1

Context: ..."activation_checkpointing": "false",             "min_num_params": 1,         }      def tearDown(self):         s...

[View in documentation](test_fsdp.py_docs.md)

### `min_version`

Occurrences: 3

Context: ...re_accelerate_fsdp2 = partial(require_accelerate, min_version=FSDP2_ACCELERATE_VERSION) require_fsdp_v2_version...

[View in documentation](test_fsdp.py_docs.md)

### `mockenv_context`

Occurrences: 3

Context: ...d_device_count,     execute_subprocess_async,     mockenv_context,     require_accelerate,     require_fsdp,     re...

[View in documentation](test_fsdp.py_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ...logging_steps):         return f"""             --model_name_or_path google-bert/bert-base-cased             --task_na...

[View in documentation](test_fsdp.py_docs.md)

### `name_func`

Occurrences: 5

Context: ...r().tearDown()      @parameterized.expand(params, name_func=_parameterized_custom_name_func)     def test_acc...

[View in documentation](test_fsdp.py_docs.md)

### `num_epochs`

Occurrences: 2

Context: ...urn logs      def get_base_args(self, output_dir, num_epochs, logging_steps):         return f"""             ...

[View in documentation](test_fsdp.py_docs.md)

### `num_gpus`

Occurrences: 5

Context: ...th mode gpus because we use very little data)     num_gpus = min(2, backend_device_count(torch_device)) if d...

[View in documentation](test_fsdp.py_docs.md)

### `num_nodes`

Occurrences: 1

Context: ... use_accelerate=False):     # 1. explicitly set --num_nodes=1 just in case these tests end up run on a multi-...

[View in documentation](test_fsdp.py_docs.md)

### `num_processes`

Occurrences: 2

Context: ...e:         return f"""accelerate launch         --num_processes {num_gpus}         --main_process_port {master_po...

[View in documentation](test_fsdp.py_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...16             --learning_rate 5e-5             --num_train_epochs {num_epochs}             --lr_scheduler_type cosi...

[View in documentation](test_fsdp.py_docs.md)

### `output_dir`

Occurrences: 27

Context: ...p_config(self, sharding_strategy, dtype):         output_dir = self.get_auto_remove_tmp_dir()         kwargs =...

[View in documentation](test_fsdp.py_docs.md)

### `param_based_name`

Occurrences: 2

Context: ..., as by default it shows only the first param     param_based_name = parameterized.to_safe_name("_".join(str(x) for ...

[View in documentation](test_fsdp.py_docs.md)

### `param_num`

Occurrences: 1

Context: ...lit()   def _parameterized_custom_name_func(func, param_num, param):     # customize the test name generator ...

[View in documentation](test_fsdp.py_docs.md)

### `parameterized`

Occurrences: 9

Context: ...port unittest from functools import partial  from parameterized import parameterized  import tests.trainer.test_t...

[View in documentation](test_fsdp.py_docs.md)

### `partial`

Occurrences: 4

Context: ... subprocess import unittest from functools import partial  from parameterized import parameterized  import ...

[View in documentation](test_fsdp.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...in             --max_seq_length 128             --per_device_train_batch_size 16             --learning_rate 5e-5             -...

[View in documentation](test_fsdp.py_docs.md)

### `real_launcher`

Occurrences: 6

Context: ...ies, dtypes))  set_seed(42)   def get_master_port(real_launcher=False):     """     When using a single gpu launc...

[View in documentation](test_fsdp.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...l             --eval_strategy epoch             --report_to none         """ ...

[View in documentation](test_fsdp.py_docs.md)

### `require_accelerate`

Occurrences: 3

Context: ...xecute_subprocess_async,     mockenv_context,     require_accelerate,     require_fsdp,     require_torch_accelerator,...

[View in documentation](test_fsdp.py_docs.md)

### `require_fsdp`

Occurrences: 4

Context: ...     mockenv_context,     require_accelerate,     require_fsdp,     require_torch_accelerator,     require_torch...

[View in documentation](test_fsdp.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...xt,     require_accelerate,     require_fsdp,     require_torch_accelerator,     require_torch_multi_accelerator,     run_fir...

[View in documentation](test_fsdp.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 8

Context: ... require_fsdp,     require_torch_accelerator,     require_torch_multi_accelerator,     run_first,     slow,     torch_device, ) fro...

[View in documentation](test_fsdp.py_docs.md)

### `resume_args`

Occurrences: 4

Context: ...s.path.join(output_dir, "checkpoint-115")         resume_args = args + f"--resume_from_checkpoint {checkpoint}"...

[View in documentation](test_fsdp.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 2

Context: ...checkpoint-115")         resume_args = args + f"--resume_from_checkpoint {checkpoint}".split()          is_fsdp_ckpt = os....

[View in documentation](test_fsdp.py_docs.md)

### `run_cmd_and_get_logs`

Occurrences: 5

Context: ...-classification/run_glue.py"]         logs = self.run_cmd_and_get_logs(use_accelerate, sharding_strategy, launcher, scri...

[View in documentation](test_fsdp.py_docs.md)

### `run_first`

Occurrences: 8

Context: ...lerator,     require_torch_multi_accelerator,     run_first,     slow,     torch_device, ) from transformers....

[View in documentation](test_fsdp.py_docs.md)

### `run_glue`

Occurrences: 5

Context: ...elf.examples_dir_str}/pytorch/text-classification/run_glue.py"]         cmd = launcher + script + args + fsd...

[View in documentation](test_fsdp.py_docs.md)

### `save_steps`

Occurrences: 2

Context: ...t_dir,             "train_len": 128,             "save_steps": 5,             "learning_rate": 0.1,           ...

[View in documentation](test_fsdp.py_docs.md)

### `save_strategy`

Occurrences: 1

Context: ...    --logging_steps {logging_steps}             --save_strategy epoch             --do_eval             --eval_st...

[View in documentation](test_fsdp.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...(TestCasePlus, TrainerIntegrationCommon):     def setUp(self):         super().setUp()         master_por...

[View in documentation](test_fsdp.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...rom transformers.trainer_utils import FSDPOption, set_seed from transformers.utils import (     is_accelerat...

[View in documentation](test_fsdp.py_docs.md)

### `shard_grad_op`

Occurrences: 1

Context: ...= ["fp16"]  sharding_strategies = ["full_shard", "shard_grad_op"] state_dict_types = ["FULL_STATE_DICT", "SHARDED...

[View in documentation](test_fsdp.py_docs.md)

### `sharding_strategies`

Occurrences: 2

Context: ..._on_device(torch_device):     dtypes += ["fp16"]  sharding_strategies = ["full_shard", "shard_grad_op"] state_dict_type...

[View in documentation](test_fsdp.py_docs.md)

### `sharding_strategy`

Occurrences: 19

Context: ...e_func)     def test_accelerate_fsdp_config(self, sharding_strategy, dtype):         output_dir = self.get_auto_remov...

[View in documentation](test_fsdp.py_docs.md)

### `src_dir_str`

Occurrences: 1

Context: ...ug         # print(" ".join([f"\nPYTHONPATH={self.src_dir_str}"] +cmd)); die         execute_subprocess_async(c...

[View in documentation](test_fsdp.py_docs.md)

### `state_dict_type`

Occurrences: 2

Context: ...  def test_training_and_can_resume_normally(self, state_dict_type):         output_dir = self.get_auto_remove_tmp_d...

[View in documentation](test_fsdp.py_docs.md)

### `state_dict_types`

Occurrences: 2

Context: ...ding_strategies = ["full_shard", "shard_grad_op"] state_dict_types = ["FULL_STATE_DICT", "SHARDED_STATE_DICT"] param...

[View in documentation](test_fsdp.py_docs.md)

### `subprocess`

Occurrences: 3

Context: ...r the License.  import itertools import os import subprocess import unittest from functools import partial  fr...

[View in documentation](test_fsdp.py_docs.md)

### `sync_module_states`

Occurrences: 1

Context: ...          "use_orig_params": "true",             "sync_module_states": "true",             "cpu_ram_efficient_loading"...

[View in documentation](test_fsdp.py_docs.md)

### `task_name`

Occurrences: 1

Context: ...or_path google-bert/bert-base-cased             --task_name mrpc             --output_dir {output_dir}       ...

[View in documentation](test_fsdp.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...          "min_num_params": 1,         }      def tearDown(self):         super().tearDown()      @parameter...

[View in documentation](test_fsdp.py_docs.md)

### `test_accelerate_fsdp2_integration`

Occurrences: 1

Context: ..._v2_version     @require_accelerate_fsdp2     def test_accelerate_fsdp2_integration(self):         output_dir = self.get_auto_remove_...

[View in documentation](test_fsdp.py_docs.md)

### `test_accelerate_fsdp_config`

Occurrences: 1

Context: ...ame_func=_parameterized_custom_name_func)     def test_accelerate_fsdp_config(self, sharding_strategy, dtype):         output_d...

[View in documentation](test_fsdp.py_docs.md)

### `test_basic_run`

Occurrences: 1

Context: ...ulti_accelerator     @run_first     @slow     def test_basic_run(self, sharding_strategy, dtype):         launcher...

[View in documentation](test_fsdp.py_docs.md)

### `test_basic_run_with_cpu_offload`

Occurrences: 1

Context: ...ulti_accelerator     @run_first     @slow     def test_basic_run_with_cpu_offload(self, dtype):         launcher = get_launcher(dis...

[View in documentation](test_fsdp.py_docs.md)

### `test_basic_run_with_gradient_accumulation`

Occurrences: 1

Context: ...ulti_accelerator     @run_first     @slow     def test_basic_run_with_gradient_accumulation(self, sharding_strategy, dtype):         launcher...

[View in documentation](test_fsdp.py_docs.md)

### `test_fsdp2_cpu_offloading`

Occurrences: 1

Context: ..._v2_version     @require_accelerate_fsdp2     def test_fsdp2_cpu_offloading(self):         # TODO: This file is missing and s...

[View in documentation](test_fsdp.py_docs.md)

### `test_fsdp_config`

Occurrences: 1

Context: ...ame_func=_parameterized_custom_name_func)     def test_fsdp_config(self, sharding_strategy, dtype):         output_d...

[View in documentation](test_fsdp.py_docs.md)

### `test_fsdp_cpu_offloading`

Occurrences: 1

Context: ...ulti_accelerator     @run_first     @slow     def test_fsdp_cpu_offloading(self):         # TODO: This file is missing and s...

[View in documentation](test_fsdp.py_docs.md)

### `test_trainer`

Occurrences: 3

Context: ...erized import parameterized  import tests.trainer.test_trainer from tests.trainer.test_trainer import TrainerInt...

[View in documentation](test_fsdp.py_docs.md)

### `test_training_and_can_resume_normally`

Occurrences: 1

Context: ...ulti_accelerator     @run_first     @slow     def test_training_and_can_resume_normally(self, state_dict_type):         output_dir = self...

[View in documentation](test_fsdp.py_docs.md)

### `testing_scripts`

Occurrences: 6

Context: ...d be removed         if not os.path.exists("utils/testing_scripts/fsdp_cpu_offloading.py"):             raise unitt...

[View in documentation](test_fsdp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_fsdp.py_docs.md)

### `tests.trainer.test_trainer`

Occurrences: 3

Context: ...  from parameterized import parameterized  import tests.trainer.test_trainer from tests.trainer.test_trainer import TrainerInt...

[View in documentation](test_fsdp.py_docs.md)

### `to_safe_name`

Occurrences: 1

Context: ... first param     param_based_name = parameterized.to_safe_name("_".join(str(x) for x in param.args))     return ...

[View in documentation](test_fsdp.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...h_multi_accelerator,     run_first,     slow,     torch_device, ) from transformers.trainer_callback import Trai...

[View in documentation](test_fsdp.py_docs.md)

### `train_len`

Occurrences: 2

Context: ...           "output_dir": output_dir,             "train_len": 128,             "save_steps": 5,             "...

[View in documentation](test_fsdp.py_docs.md)

### `trainer_callback`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_callback import TrainerState from transformers.trainer_uti...

[View in documentation](test_fsdp.py_docs.md)

### `trainer_state`

Occurrences: 1

Context: ...nerState.load_from_json(os.path.join(output_dir, "trainer_state.json")).log_history         return logs      def ...

[View in documentation](test_fsdp.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...er_callback import TrainerState from transformers.trainer_utils import FSDPOption, set_seed from transformers.uti...

[View in documentation](test_fsdp.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...iner import TrainerIntegrationCommon  # noqa from transformers import is_torch_available from transformers.testi...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.trainer`

Occurrences: 1

Context: ..._on_device, )   if is_torch_available():     from transformers.trainer import FSDP_MODEL_NAME  # default torch.distribut...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.trainer_callback`

Occurrences: 1

Context: ...    run_first,     slow,     torch_device, ) from transformers.trainer_callback import TrainerState from transformers.trainer_uti...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...formers.trainer_callback import TrainerState from transformers.trainer_utils import FSDPOption, set_seed from transformers.uti...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rs.trainer_utils import FSDPOption, set_seed from transformers.utils import (     is_accelerate_available,     is_torc...

[View in documentation](test_fsdp.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...port itertools import os import subprocess import unittest from functools import partial  from parameterized...

[View in documentation](test_fsdp.py_docs.md)

### `use_accelerate`

Occurrences: 15

Context: ...CH_VERSION)   def get_launcher(distributed=False, use_accelerate=False):     # 1. explicitly set --num_nodes=1 jus...

[View in documentation](test_fsdp.py_docs.md)

### `use_fsdp`

Occurrences: 2

Context: ...      --main_process_port {master_port}         --use_fsdp         --fsdp_auto_wrap_policy TRANSFORMER_BASED...

[View in documentation](test_fsdp.py_docs.md)

### `use_orig_params`

Occurrences: 1

Context: ...       "limit_all_gathers": "false",             "use_orig_params": "true",             "sync_module_states": "true...

[View in documentation](test_fsdp.py_docs.md)

