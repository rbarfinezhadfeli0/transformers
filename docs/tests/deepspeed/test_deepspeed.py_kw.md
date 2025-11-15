# Keywords: test_deepspeed.py

**File**: `tests/deepspeed/test_deepspeed.py`
**Keywords extracted**: 297

---

## Keyword Index

### `AsyncIOBuilder`

Occurrences: 2

Context: ...mport deepspeed     from deepspeed.ops.aio import AsyncIOBuilder      if not deepspeed.ops.__compatible_ops__[Asyn...

[View in documentation](test_deepspeed.py_docs.md)

### `AutoModel`

Occurrences: 11

Context: ...ntegrationCommon  # noqa from transformers import AutoModel, TrainingArguments, is_torch_available, logging f...

[View in documentation](test_deepspeed.py_docs.md)

### `CaptureLogger`

Occurrences: 13

Context: ...g, ) from transformers.testing_utils import (     CaptureLogger,     CaptureStd,     CaptureStderr,     LoggingLe...

[View in documentation](test_deepspeed.py_docs.md)

### `CaptureStd`

Occurrences: 3

Context: ...ers.testing_utils import (     CaptureLogger,     CaptureStd,     CaptureStderr,     LoggingLevel,     TestCas...

[View in documentation](test_deepspeed.py_docs.md)

### `CaptureStderr`

Occurrences: 2

Context: ...s import (     CaptureLogger,     CaptureStd,     CaptureStderr,     LoggingLevel,     TestCasePlus,     backend_...

[View in documentation](test_deepspeed.py_docs.md)

### `CoreIntegrationDeepSpeed`

Occurrences: 1

Context: ..., optims, schedulers))   @require_deepspeed class CoreIntegrationDeepSpeed(TestCasePlus, TrainerIntegrationCommon):     """ ...

[View in documentation](test_deepspeed.py_docs.md)

### `DeepSpeed`

Occurrences: 27

Context: ...tegrationCommon):     """     Testing non-Trainer DeepSpeed integration     """      def setUp(self):        ...

[View in documentation](test_deepspeed.py_docs.md)

### `GPT2PreTrainedModel`

Occurrences: 2

Context: ...rom transformers.models.gpt2.modeling_gpt2 import GPT2PreTrainedModel          class TinyGPT2WithUninitializedWeights(G...

[View in documentation](test_deepspeed.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...s.*new_head\.weight")         with deepspeed.zero.GatheredParameters([model.new_head.weight, model.new_head.bias]):   ...

[View in documentation](test_deepspeed.py_docs.md)

### `HfDeepSpeedConfig`

Occurrences: 8

Context: ... transformers.integrations.deepspeed import (     HfDeepSpeedConfig,     is_deepspeed_available,     unset_hf_deepspe...

[View in documentation](test_deepspeed.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_deepspeed.py_docs.md)

### `LoggingLevel`

Occurrences: 9

Context: ...ureLogger,     CaptureStd,     CaptureStderr,     LoggingLevel,     TestCasePlus,     backend_device_count,     ...

[View in documentation](test_deepspeed.py_docs.md)

### `RegressionModelConfig`

Occurrences: 2

Context: ...sts.trainer.test_trainer import (  # noqa         RegressionModelConfig,         RegressionPreTrainedModel,     )      # ...

[View in documentation](test_deepspeed.py_docs.md)

### `RegressionPreTrainedModel`

Occurrences: 2

Context: ... (  # noqa         RegressionModelConfig,         RegressionPreTrainedModel,     )      # hack to restore original logging le...

[View in documentation](test_deepspeed.py_docs.md)

### `SAFE_WEIGHTS_NAME`

Occurrences: 2

Context: ...eckpoint, set_seed from transformers.utils import SAFE_WEIGHTS_NAME, is_torch_bf16_available_on_device, is_torch_fp16...

[View in documentation](test_deepspeed.py_docs.md)

### `T5ForConditionalGeneration`

Occurrences: 2

Context: ...    # correctly          from transformers import T5ForConditionalGeneration, T5Tokenizer, Trainer  # noqa          output_dir...

[View in documentation](test_deepspeed.py_docs.md)

### `TestCasePlus`

Occurrences: 4

Context: ...tureStd,     CaptureStderr,     LoggingLevel,     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_deepspeed.py_docs.md)

### `TestDeepSpeedWithLauncher`

Occurrences: 2

Context: ...urrent     pytest worker. For multi-gpu tests use TestDeepSpeedWithLauncher.      Note: if any of the tests of this class get...

[View in documentation](test_deepspeed.py_docs.md)

### `TinyGPT2WithUninitializedWeights`

Occurrences: 3

Context: ...ng_gpt2 import GPT2PreTrainedModel          class TinyGPT2WithUninitializedWeights(GPT2PreTrainedModel):             def __init__(se...

[View in documentation](test_deepspeed.py_docs.md)

### `ToDo`

Occurrences: 1

Context: ...handling is tested in a different test          # ToDo: Currently, hf_optim + hf_scheduler resumes with ...

[View in documentation](test_deepspeed.py_docs.md)

### `Trainer`

Occurrences: 14

Context: ...rainerIntegrationCommon):     """     Testing non-Trainer DeepSpeed integration     """      def setUp(self...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationCommon`

Occurrences: 5

Context: ...ansformers from tests.trainer.test_trainer import TrainerIntegrationCommon  # noqa from transformers import AutoModel, Train...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationCommon.check_saved_checkpoints`

Occurrences: 1

Context: ...req, total, stage, dtype):         # adapted from TrainerIntegrationCommon.check_saved_checkpoints         file_list = [SAFE_WEIGHTS_NAME, "training...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationDeepSpeed`

Occurrences: 1

Context: ...quire_torch_fp16 @require_torch_accelerator class TrainerIntegrationDeepSpeed(TrainerIntegrationDeepSpeedWithCustomConfig, Trai...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationDeepSpeedWithCustomConfig`

Occurrences: 2

Context: ...se(bad_torch_sin_cos, good_torch_sin_cos)   class TrainerIntegrationDeepSpeedWithCustomConfig(TestCasePlus):     def setUp(self):         super...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationTest`

Occurrences: 2

Context: ...ints(self, stage, dtype):         # adapted from  TrainerIntegrationTest.test_save_checkpoints          freq = 5         o...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationTest.test_can_resume_training`

Occurrences: 1

Context: ... dtype, optim, scheduler):         # adapted from TrainerIntegrationTest.test_can_resume_training         # test normal resume for each stage separ...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainerIntegrationTest.test_save_checkpoints`

Occurrences: 1

Context: ...ints(self, stage, dtype):         # adapted from  TrainerIntegrationTest.test_save_checkpoints          freq = 5         output_dir = self.get_a...

[View in documentation](test_deepspeed.py_docs.md)

### `TrainingArguments`

Occurrences: 6

Context: ...ommon  # noqa from transformers import AutoModel, TrainingArguments, is_torch_available, logging from transformers.in...

[View in documentation](test_deepspeed.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...        with self.assertRaises(     #             ValueError, msg="Model was not initialized with `Zero-3` des...

[View in documentation](test_deepspeed.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...izedWeights(GPT2PreTrainedModel):             def __init__(self, config):                 super().__init__(c...

[View in documentation](test_deepspeed.py_docs.md)

### `_add_eos_to_examples`

Occurrences: 2

Context: ...eration.from_pretrained(T5_TINY)              def _add_eos_to_examples(example):                 example["input_text"] =...

[View in documentation](test_deepspeed.py_docs.md)

### `_convert_to_features`

Occurrences: 2

Context: ..."                 return example              def _convert_to_features(example_batch):                 input_encodings =...

[View in documentation](test_deepspeed.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ....new_head(hidden_states).float()              def _init_weights(self, module):                 super()._init_weig...

[View in documentation](test_deepspeed.py_docs.md)

### `args_dict`

Occurrences: 2

Context: ...ckenv_context(**self.dist_env_1_gpu):             args_dict = {                 "per_device_train_batch_size"...

[View in documentation](test_deepspeed.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...os, bad_deepspeed_sin_cos))         torch.testing.assert_close(good_torch_sin_cos, good_deepspeed_sin_cos.cpu())...

[View in documentation](test_deepspeed.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...nput_encodings["input_ids"],                     "attention_mask": input_encodings["attention_mask"],             ...

[View in documentation](test_deepspeed.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...reStderr,     LoggingLevel,     TestCasePlus,     backend_device_count,     execute_subprocess_async,     mockenv_contex...

[View in documentation](test_deepspeed.py_docs.md)

### `bad_deepspeed_create_sinusoidal_positions`

Occurrences: 3

Context: ...nd         # then recreates the model         def bad_deepspeed_create_sinusoidal_positions(num_pos: int, dim: int) -> torch.Tensor:         ...

[View in documentation](test_deepspeed.py_docs.md)

### `bad_deepspeed_sin_cos`

Occurrences: 2

Context: ...q_proj.weight.dtype) == "torch.bfloat16")         bad_deepspeed_sin_cos = model.h[0].attn.embed_positions          # Comp...

[View in documentation](test_deepspeed.py_docs.md)

### `bad_torch_sin_cos`

Occurrences: 2

Context: ...issue is         # exclusive to DeepSpeed         bad_torch_sin_cos = bad_deepspeed_create_sinusoidal_positions(     ...

[View in documentation](test_deepspeed.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...tch):                 input_encodings = tokenizer.batch_encode_plus(                     example_batch["input_text"],...

[View in documentation](test_deepspeed.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...elf.n_epochs = args.num_train_epochs         self.batch_size = args.train_batch_size          master_port = ge...

[View in documentation](test_deepspeed.py_docs.md)

### `block_size`

Occurrences: 2

Context: ...ochs 1             --warmup_steps 8             --block_size 64             --report_to none             """.s...

[View in documentation](test_deepspeed.py_docs.md)

### `check_saved_checkpoints`

Occurrences: 1

Context: ...:         # adapted from TrainerIntegrationCommon.check_saved_checkpoints         file_list = [SAFE_WEIGHTS_NAME, "training...

[View in documentation](test_deepspeed.py_docs.md)

### `check_saved_checkpoints_deepspeed`

Occurrences: 2

Context: ...sert model._transformers_zero3_init_used      def check_saved_checkpoints_deepspeed(self, output_dir, freq, total, stage, dtype):    ...

[View in documentation](test_deepspeed.py_docs.md)

### `check_trainer_state_are_the_same`

Occurrences: 3

Context: ...         self.assertEqual(b, b1)             self.check_trainer_state_are_the_same(state, state1)              # Now check with a la...

[View in documentation](test_deepspeed.py_docs.md)

### `checkpoint_dir`

Occurrences: 2

Context: ... = dataclasses.asdict(trainer.state)              checkpoint_dir = get_last_checkpoint(output_dir)             mod...

[View in documentation](test_deepspeed.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_deepspeed.py_docs.md)

### `create_sinusoidal_positions`

Occurrences: 2

Context: ...ositions = transformers.models.gptj.modeling_gptj.create_sinusoidal_positions         transformers.models.gptj.modeling_gptj.cr...

[View in documentation](test_deepspeed.py_docs.md)

### `data_dir`

Occurrences: 9

Context: ... None = None,     ):         max_len = 32         data_dir = self.test_file_dir / "../fixtures/tests_samples...

[View in documentation](test_deepspeed.py_docs.md)

### `data_file`

Occurrences: 3

Context: ...s              def get_dataset():                 data_file = str(self.tests_dir / "fixtures/tests_samples/SQ...

[View in documentation](test_deepspeed.py_docs.md)

### `data_files`

Occurrences: 3

Context: ...tests_samples/SQUAD/sample.json")                 data_files = {"train": data_file, "validation": data_file}  ...

[View in documentation](test_deepspeed.py_docs.md)

### `dataclasses`

Occurrences: 6

Context: ...ions and # limitations under the License.  import dataclasses import itertools import json import os import uni...

[View in documentation](test_deepspeed.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...rt deepcopy from functools import partial  import datasets from parameterized import parameterized  import t...

[View in documentation](test_deepspeed.py_docs.md)

### `deepcopy`

Occurrences: 3

Context: ...t json import os import unittest from copy import deepcopy from functools import partial  import datasets fr...

[View in documentation](test_deepspeed.py_docs.md)

### `deepspeed`

Occurrences: 43

Context: ...available, logging from transformers.integrations.deepspeed import (     HfDeepSpeedConfig,     is_deepspeed_...

[View in documentation](test_deepspeed.py_docs.md)

### `deepspeed.ops.aio`

Occurrences: 1

Context: ...speed")(test_case)      import deepspeed     from deepspeed.ops.aio import AsyncIOBuilder      if not deepspeed.ops._...

[View in documentation](test_deepspeed.py_docs.md)

### `deepspeed.utils`

Occurrences: 2

Context: ...test_case   if is_deepspeed_available():     from deepspeed.utils import logger as deepspeed_logger  # noqa     fro...

[View in documentation](test_deepspeed.py_docs.md)

### `deepspeed.utils.zero_to_fp32`

Occurrences: 1

Context: ...mport logger as deepspeed_logger  # noqa     from deepspeed.utils.zero_to_fp32 import load_state_dict_from_zero_checkpoint     f...

[View in documentation](test_deepspeed.py_docs.md)

### `deepspeed_config`

Occurrences: 3

Context: ...  from transformers.integrations.deepspeed import deepspeed_config, is_deepspeed_zero3_enabled  # noqa   def get_lau...

[View in documentation](test_deepspeed.py_docs.md)

### `deepspeed_logger`

Occurrences: 7

Context: ...able():     from deepspeed.utils import logger as deepspeed_logger  # noqa     from deepspeed.utils.zero_to_fp32 imp...

[View in documentation](test_deepspeed.py_docs.md)

### `do_checks`

Occurrences: 3

Context: ...er(**kwargs, model_name=output_dir)          self.do_checks(output_dir, do_train=do_train, do_eval=do_eval)  ...

[View in documentation](test_deepspeed.py_docs.md)

### `do_eval`

Occurrences: 22

Context: ...               "do_train": True,                 "do_eval": True,                 "optim": "adafactor",    ...

[View in documentation](test_deepspeed.py_docs.md)

### `do_train`

Occurrences: 23

Context: ...          "num_train_epochs": 1,                 "do_train": True,                 "do_eval": True,         ...

[View in documentation](test_deepspeed.py_docs.md)

### `double_output`

Occurrences: 1

Context: ...         config = RegressionModelConfig(a=0, b=0, double_output=False)                 model = RegressionPreTrain...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_args`

Occurrences: 6

Context: ...x for x in args if x not in remove_args]          ds_args = f"--deepspeed {self.test_file_dir_str}/ds_confi...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_config`

Occurrences: 22

Context: ...  # test that zero.Init() works correctly         ds_config = {             "train_batch_size": 1,           ...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_config_`

Occurrences: 2

Context: ... ds_args = f"--deepspeed {self.test_file_dir_str}/ds_config_{stage}.json".split()         script = [f"{self.ex...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_config_dict`

Occurrences: 27

Context: ...bit_weights_on_model_save"] = False          self.ds_config_dict = {             "zero2": config_zero2,           ...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_config_file`

Occurrences: 3

Context: ...       "WORLD_SIZE": "1",         }          self.ds_config_file = {             "zero2": f"{self.test_file_dir_st...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_file_list`

Occurrences: 4

Context: ...ig.json"]          if stage == ZERO2:             ds_file_list = ["mp_rank_00_model_states.pt"]         elif sta...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_optim`

Occurrences: 1

Context: ..._optim" HF_SCHEDULER = "hf_scheduler" DS_OPTIM = "ds_optim" DS_SCHEDULER = "ds_scheduler"  optims = [HF_OPTI...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_path`

Occurrences: 2

Context: ...s not found")              # ds files             ds_path = os.path.join(checkpoint, f"global_step{step}") ...

[View in documentation](test_deepspeed.py_docs.md)

### `ds_scheduler`

Occurrences: 1

Context: ..._scheduler" DS_OPTIM = "ds_optim" DS_SCHEDULER = "ds_scheduler"  optims = [HF_OPTIM, DS_OPTIM] schedulers = [HF_...

[View in documentation](test_deepspeed.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...         good_deepspeed_sin_cos = model.h[0].attn.embed_positions          # Monkeypatches the function that create...

[View in documentation](test_deepspeed.py_docs.md)

### `eval_bleu`

Occurrences: 2

Context: ... "eval_results.json"))             self.assertIn("eval_bleu", eval_metrics)             if quality_checks:   ...

[View in documentation](test_deepspeed.py_docs.md)

### `eval_dataset`

Occurrences: 3

Context: ...ataset, valid_dataset              train_dataset, eval_dataset = get_dataset()              trainer = Trainer(  ...

[View in documentation](test_deepspeed.py_docs.md)

### `eval_metrics`

Occurrences: 3

Context: ...r_second"], 0.5)          if do_eval:             eval_metrics = load_json(os.path.join(output_dir, "eval_result...

[View in documentation](test_deepspeed.py_docs.md)

### `eval_results`

Occurrences: 1

Context: ...val_metrics = load_json(os.path.join(output_dir, "eval_results.json"))             self.assertIn("eval_bleu", ev...

[View in documentation](test_deepspeed.py_docs.md)

### `eval_steps`

Occurrences: 9

Context: ...       "eval_strategy": "steps",                 "eval_steps": 1,                 "save_strategy": "steps",   ...

[View in documentation](test_deepspeed.py_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...           "optim": "adafactor",                 "eval_strategy": "steps",                 "eval_steps": 1,      ...

[View in documentation](test_deepspeed.py_docs.md)

### `example_batch`

Occurrences: 3

Context: ...urn example              def _convert_to_features(example_batch):                 input_encodings = tokenizer.bat...

[View in documentation](test_deepspeed.py_docs.md)

### `examples_dir_str`

Occurrences: 3

Context: ...g_{stage}.json".split()         script = [f"{self.examples_dir_str}/pytorch/translation/run_translation.py"]        ...

[View in documentation](test_deepspeed.py_docs.md)

### `execute_subprocess_async`

Occurrences: 4

Context: ...,     TestCasePlus,     backend_device_count,     execute_subprocess_async,     mockenv_context,     require_deepspeed,     ...

[View in documentation](test_deepspeed.py_docs.md)

### `extra_args_str`

Occurrences: 6

Context: ... bool = True,         fp32: bool = False,         extra_args_str: str | None = None,         remove_args_str: str ...

[View in documentation](test_deepspeed.py_docs.md)

### `file_list`

Occurrences: 2

Context: ...IntegrationCommon.check_saved_checkpoints         file_list = [SAFE_WEIGHTS_NAME, "training_args.bin", "train...

[View in documentation](test_deepspeed.py_docs.md)

### `forward`

Occurrences: 2

Context: ...e, config.vocab_size, bias=True)              def forward(self, *args, **kwargs):                 transform...

[View in documentation](test_deepspeed.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...16(self):         # this test exercises AutoModel.from_config(config) - to ensure zero.Init is called          ...

[View in documentation](test_deepspeed.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ...gger(logger) as cl:                     AutoModel.from_pretrained(T5_TINY)         self.assertIn("Detected DeepSpee...

[View in documentation](test_deepspeed.py_docs.md)

### `functools`

Occurrences: 1

Context: ...os import unittest from copy import deepcopy from functools import partial  import datasets from parameterize...

[View in documentation](test_deepspeed.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 20

Context: ...beta2=adam_beta2,                 output_dir=self.get_auto_remove_tmp_dir(),             )             with self.assertRais...

[View in documentation](test_deepspeed.py_docs.md)

### `get_config_dict`

Occurrences: 20

Context: ...config_zero3.json",         }          # use self.get_config_dict(stage) to use these to ensure the original is not...

[View in documentation](test_deepspeed.py_docs.md)

### `get_dataset`

Occurrences: 2

Context: ...                return encodings              def get_dataset():                 data_file = str(self.tests_dir...

[View in documentation](test_deepspeed.py_docs.md)

### `get_env`

Occurrences: 3

Context: ...ie         execute_subprocess_async(cmd, env=self.get_env())          return output_dir      @parameterized...

[View in documentation](test_deepspeed.py_docs.md)

### `get_last_checkpoint`

Occurrences: 2

Context: ..._device, ) from transformers.trainer_utils import get_last_checkpoint, set_seed from transformers.utils import SAFE_WEI...

[View in documentation](test_deepspeed.py_docs.md)

### `get_last_lr`

Occurrences: 2

Context: ...s too large, and thus during         # that time `get_last_lr` will fail if called during that warm up stage,  ...

[View in documentation](test_deepspeed.py_docs.md)

### `get_launcher`

Occurrences: 4

Context: ..._config, is_deepspeed_zero3_enabled  # noqa   def get_launcher(distributed=False):     # 1. explicitly set --num...

[View in documentation](test_deepspeed.py_docs.md)

### `get_logger`

Occurrences: 8

Context: ...dist_env_1_gpu):                 logger = logging.get_logger("transformers.modeling_utils")                 wi...

[View in documentation](test_deepspeed.py_docs.md)

### `get_master_port`

Occurrences: 4

Context: ...pen(path) as f:         return json.load(f)   def get_master_port(real_launcher=False):     """     When using a si...

[View in documentation](test_deepspeed.py_docs.md)

### `get_regression_trainer`

Occurrences: 23

Context: ... to restore original logging level pre #21700     get_regression_trainer = partial(tests.trainer.test_trainer.get_regressi...

[View in documentation](test_deepspeed.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...             ds_path = os.path.join(checkpoint, f"global_step{step}")             for filename in ds_file_list:...

[View in documentation](test_deepspeed.py_docs.md)

### `good_deepspeed_create_sinusoidal_positions`

Occurrences: 2

Context: ...d_inp), torch.cos(sinusoid_inp)), dim=1)          good_deepspeed_create_sinusoidal_positions = transformers.models.gptj.modeling_gptj.create_s...

[View in documentation](test_deepspeed.py_docs.md)

### `good_deepspeed_sin_cos`

Occurrences: 3

Context: ...q_proj.weight.dtype) == "torch.bfloat16")         good_deepspeed_sin_cos = model.h[0].attn.embed_positions          # Monk...

[View in documentation](test_deepspeed.py_docs.md)

### `good_torch_sin_cos`

Occurrences: 3

Context: ...      # (i.e. outside DeepSpeed) version.         good_torch_sin_cos = good_deepspeed_create_sinusoidal_positions(    ...

[View in documentation](test_deepspeed.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 11

Context: ...    ds_config["train_batch_size"] = 1000          gradient_accumulation_steps = 2         ds_config["gradient_accumulation_step...

[View in documentation](test_deepspeed.py_docs.md)

### `gradient_clipping`

Occurrences: 1

Context: ...2          max_grad_norm = 1.0         ds_config["gradient_clipping"] = max_grad_norm + 0.1          adam_beta1, adam...

[View in documentation](test_deepspeed.py_docs.md)

### `group_by_length`

Occurrences: 1

Context: ...          --eval_steps {eval_steps}             --group_by_length             --label_smoothing_factor 0.1         ...

[View in documentation](test_deepspeed.py_docs.md)

### `hf_optim`

Occurrences: 3

Context: ..."zero3"  FP16 = "fp16" BF16 = "bf16"  HF_OPTIM = "hf_optim" HF_SCHEDULER = "hf_scheduler" DS_OPTIM = "ds_opt...

[View in documentation](test_deepspeed.py_docs.md)

### `hf_scheduler`

Occurrences: 3

Context: ...6 = "bf16"  HF_OPTIM = "hf_optim" HF_SCHEDULER = "hf_scheduler" DS_OPTIM = "ds_optim" DS_SCHEDULER = "ds_schedul...

[View in documentation](test_deepspeed.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...           self.new_head = torch.nn.Linear(config.hidden_size, config.vocab_size, bias=True)              def f...

[View in documentation](test_deepspeed.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...self.transformer(*args, **kwargs)                 hidden_states = transformer_outputs[0]                 return s...

[View in documentation](test_deepspeed.py_docs.md)

### `hyperparameter_search`

Occurrences: 4

Context: ...dict = self.get_config_dict(ZERO3)              # hyperparameter_search requires model_init() to recreate the model for e...

[View in documentation](test_deepspeed.py_docs.md)

### `initial_scale_power`

Occurrences: 7

Context: ... "none"             ds_config_zero2_dict["fp16"]["initial_scale_power"] = 1  # force optimizer on the first step       ...

[View in documentation](test_deepspeed.py_docs.md)

### `input_encodings`

Occurrences: 3

Context: ...nvert_to_features(example_batch):                 input_encodings = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_deepspeed.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...               encodings = {                     "input_ids": input_encodings["input_ids"],                  ...

[View in documentation](test_deepspeed.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...os_to_examples(example):                 example["input_text"] = f"question: {example['question']}  context: {...

[View in documentation](test_deepspeed.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ..._pos: int, dim: int) -> torch.Tensor:             inv_freq = 1.0 / (10000 ** (torch.arange(0, dim, 2, dtype=...

[View in documentation](test_deepspeed.py_docs.md)

### `is_deepspeed_available`

Occurrences: 3

Context: ...ons.deepspeed import (     HfDeepSpeedConfig,     is_deepspeed_available,     unset_hf_deepspeed_config, ) from transforme...

[View in documentation](test_deepspeed.py_docs.md)

### `is_deepspeed_enabled`

Occurrences: 1

Context: ...rgs,     #         )     #         assert trainer.is_deepspeed_enabled     #         assert model._transformers_zero3_in...

[View in documentation](test_deepspeed.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...transformers import AutoModel, TrainingArguments, is_torch_available, logging from transformers.integrations.deepspeed...

[View in documentation](test_deepspeed.py_docs.md)

### `is_zero`

Occurrences: 1

Context: ...o3 in the same process for example         # test is_zero, etc.         output_dir = self.get_auto_remove_t...

[View in documentation](test_deepspeed.py_docs.md)

### `itertools`

Occurrences: 3

Context: ...ons under the License.  import dataclasses import itertools import json import os import unittest from copy i...

[View in documentation](test_deepspeed.py_docs.md)

### `json`

Occurrences: 17

Context: ...ense.  import dataclasses import itertools import json import os import unittest from copy import deepco...

[View in documentation](test_deepspeed.py_docs.md)

### `label_smoothing_factor`

Occurrences: 1

Context: ...teps}             --group_by_length             --label_smoothing_factor 0.1             --source_lang en             --ta...

[View in documentation](test_deepspeed.py_docs.md)

### `learning_rate`

Occurrences: 4

Context: ...": 128,             "save_steps": 5,             "learning_rate": 0.1,             "deepspeed": ds_config_dict,  ...

[View in documentation](test_deepspeed.py_docs.md)

### `load_best_model_at_end`

Occurrences: 1

Context: ...                "save_steps": 1,                 "load_best_model_at_end": True,                 "max_steps": 1,          ...

[View in documentation](test_deepspeed.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...ata_file}                 raw_datasets = datasets.load_dataset("json", data_files=data_files, field="data")     ...

[View in documentation](test_deepspeed.py_docs.md)

### `load_json`

Occurrences: 3

Context: ...NY = "hf-internal-testing/tiny-random-gptj"   def load_json(path):     with open(path) as f:         return j...

[View in documentation](test_deepspeed.py_docs.md)

### `load_state_dict_from_zero_checkpoint`

Occurrences: 2

Context: ...noqa     from deepspeed.utils.zero_to_fp32 import load_state_dict_from_zero_checkpoint     from transformers.integrations.deepspeed impo...

[View in documentation](test_deepspeed.py_docs.md)

### `loading`

Occurrences: 2

Context: ...eak the model. the forced re-init after         # loading the best model in Trainer is there to workaround ...

[View in documentation](test_deepspeed.py_docs.md)

### `log_level`

Occurrences: 1

Context: ...ests.trainer.test_trainer.get_regression_trainer, log_level="info")   set_seed(42)  # default torch.distribut...

[View in documentation](test_deepspeed.py_docs.md)

### `logger`

Occurrences: 21

Context: ...peed_available():     from deepspeed.utils import logger as deepspeed_logger  # noqa     from deepspeed.ut...

[View in documentation](test_deepspeed.py_docs.md)

### `logging_steps`

Occurrences: 2

Context: ... that warm up stage,         #         # setting `logging_steps=1` forces an early `trainer._maybe_log_save_evalu...

[View in documentation](test_deepspeed.py_docs.md)

### `lr_scheduler`

Occurrences: 1

Context: ..._log_save_evaluate()` which calls         # `self.lr_scheduler.get_last_lr()` and originally it'd fail on the ve...

[View in documentation](test_deepspeed.py_docs.md)

### `master_port`

Occurrences: 7

Context: ...ce_count(torch_device)) if distributed else 1     master_port = get_master_port(real_launcher=True)     return ...

[View in documentation](test_deepspeed.py_docs.md)

### `master_port_base`

Occurrences: 4

Context: ...ing to be used, or the emulated one      """      master_port_base = os.environ.get("DS_TEST_PORT", DEFAULT_MASTER_P...

[View in documentation](test_deepspeed.py_docs.md)

### `max_eval_samples`

Occurrences: 2

Context: ...ons += 1             args.extend(["--do_eval", "--max_eval_samples", "16", "--per_device_eval_batch_size", "2"])    ...

[View in documentation](test_deepspeed.py_docs.md)

### `max_grad_norm`

Occurrences: 5

Context: ...teps"] = gradient_accumulation_steps + 2          max_grad_norm = 1.0         ds_config["gradient_clipping"] = ma...

[View in documentation](test_deepspeed.py_docs.md)

### `max_len`

Occurrences: 4

Context: ...emove_args_str: str | None = None,     ):         max_len = 32         data_dir = self.test_file_dir / "../...

[View in documentation](test_deepspeed.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...            example_batch["input_text"], padding="max_length", max_length=512, truncation=True                ...

[View in documentation](test_deepspeed.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...te_sinusoidal_positions(             model.config.max_position_embeddings, model.config.rotary_dim         )         self.a...

[View in documentation](test_deepspeed.py_docs.md)

### `max_source_length`

Occurrences: 1

Context: ...          --output_dir {output_dir}             --max_source_length {max_len}             --max_target_length {max_le...

[View in documentation](test_deepspeed.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ... "load_best_model_at_end": True,                 "max_steps": 1,                 "deepspeed": ds_config_dict,...

[View in documentation](test_deepspeed.py_docs.md)

### `max_target_length`

Occurrences: 1

Context: ...      --max_source_length {max_len}             --max_target_length {max_len}             --val_max_target_length {ma...

[View in documentation](test_deepspeed.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...rain_epochs {str(num_train_epochs)}             --max_train_samples 16             --per_device_train_batch_size 2   ...

[View in documentation](test_deepspeed.py_docs.md)

### `mockenv_context`

Occurrences: 27

Context: ...d_device_count,     execute_subprocess_async,     mockenv_context,     require_deepspeed,     require_optuna,     r...

[View in documentation](test_deepspeed.py_docs.md)

### `model_init`

Occurrences: 4

Context: ...O3)              # hyperparameter_search requires model_init() to recreate the model for each trial           ...

[View in documentation](test_deepspeed.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...stage=stage,             dtype=dtype,             model_name=T5_TINY,             distributed=False,          ...

[View in documentation](test_deepspeed.py_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...e explicitly from the saved weights, by passing --model_name_or_path output_dir         # - i.e. the same path the mod...

[View in documentation](test_deepspeed.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...emove_tmp_dir()         args = f"""             --model_type gpt2             --tokenizer_name {GPT2_TINY}    ...

[View in documentation](test_deepspeed.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...e_sinusoidal_positions = transformers.models.gptj.modeling_gptj.create_sinusoidal_positions         transformers....

[View in documentation](test_deepspeed.py_docs.md)

### `modeling_utils`

Occurrences: 8

Context: ...        logger = logging.get_logger("transformers.modeling_utils")                 with CaptureLogger(logger) as c...

[View in documentation](test_deepspeed.py_docs.md)

### `n_epochs`

Occurrences: 2

Context: ...       args = TrainingArguments(".")         self.n_epochs = args.num_train_epochs         self.batch_size =...

[View in documentation](test_deepspeed.py_docs.md)

### `n_trials`

Occurrences: 4

Context: ...auto_remove_tmp_dir(),             )              n_trials = 3             with CaptureLogger(deepspeed_logg...

[View in documentation](test_deepspeed.py_docs.md)

### `name_func`

Occurrences: 14

Context: ...o stages --- #      @parameterized.expand(params, name_func=parameterized_custom_name_func)     def test_hf_o...

[View in documentation](test_deepspeed.py_docs.md)

### `new_a`

Occurrences: 6

Context: ...            )             trainer.train()         new_a = trainer.model.a.item()         self.assertNotEq...

[View in documentation](test_deepspeed.py_docs.md)

### `new_head`

Occurrences: 19

Context: ...ed(GPT2_TINY, config=config)                 self.new_head = torch.nn.Linear(config.hidden_size, config.voca...

[View in documentation](test_deepspeed.py_docs.md)

### `no_grad_accum_a`

Occurrences: 3

Context: ... = no_grad_accum_result.training_loss             no_grad_accum_a = no_grad_accum_trainer.model.a.item()           ...

[View in documentation](test_deepspeed.py_docs.md)

### `no_grad_accum_b`

Occurrences: 2

Context: ... no_grad_accum_trainer.model.a.item()             no_grad_accum_b = no_grad_accum_trainer.model.b.item()           ...

[View in documentation](test_deepspeed.py_docs.md)

### `no_grad_accum_loss`

Occurrences: 3

Context: ...esult = no_grad_accum_trainer.train()             no_grad_accum_loss = no_grad_accum_result.training_loss             ...

[View in documentation](test_deepspeed.py_docs.md)

### `no_grad_accum_result`

Occurrences: 2

Context: ...t_accumulation_steps=1,             )             no_grad_accum_result = no_grad_accum_trainer.train()             no_gr...

[View in documentation](test_deepspeed.py_docs.md)

### `no_grad_accum_trainer`

Occurrences: 4

Context: ...ckenv_context(**self.dist_env_1_gpu):             no_grad_accum_trainer = get_regression_trainer(                 **kwarg...

[View in documentation](test_deepspeed.py_docs.md)

### `num_gpus`

Occurrences: 3

Context: ...th mode gpus because we use very little data)     num_gpus = min(2, backend_device_count(torch_device)) if d...

[View in documentation](test_deepspeed.py_docs.md)

### `num_nodes`

Occurrences: 2

Context: ...her(distributed=False):     # 1. explicitly set --num_nodes=1 just in case these tests end up run on a multi-...

[View in documentation](test_deepspeed.py_docs.md)

### `num_pos`

Occurrences: 2

Context: ...    def bad_deepspeed_create_sinusoidal_positions(num_pos: int, dim: int) -> torch.Tensor:             inv_...

[View in documentation](test_deepspeed.py_docs.md)

### `num_train_epochs`

Occurrences: 9

Context: ...ainingArguments(".")         self.n_epochs = args.num_train_epochs         self.batch_size = args.train_batch_size  ...

[View in documentation](test_deepspeed.py_docs.md)

### `nvme_config`

Occurrences: 3

Context: ...path = self.get_auto_remove_tmp_dir()             nvme_config = {"device": "nvme", "nvme_path": nvme_path}     ...

[View in documentation](test_deepspeed.py_docs.md)

### `nvme_path`

Occurrences: 3

Context: ...use some directory as if it were NVMe             nvme_path = self.get_auto_remove_tmp_dir()             nvme...

[View in documentation](test_deepspeed.py_docs.md)

### `offload_optimizer`

Occurrences: 5

Context: ...       ds_config_zero2_dict["zero_optimization"]["offload_optimizer"]["device"] = "none"             ds_config_zero2_...

[View in documentation](test_deepspeed.py_docs.md)

### `offload_param`

Occurrences: 1

Context: ...       ds_config_zero3_dict["zero_optimization"]["offload_param"] = nvme_config             ds_config_zero3_dict[...

[View in documentation](test_deepspeed.py_docs.md)

### `output_dir`

Occurrences: 57

Context: ...           adam_beta2=adam_beta2,                 output_dir=self.get_auto_remove_tmp_dir(),             )    ...

[View in documentation](test_deepspeed.py_docs.md)

### `param_based_name`

Occurrences: 2

Context: ..., as by default it shows only the first param     param_based_name = parameterized.to_safe_name("_".join(str(x) for ...

[View in documentation](test_deepspeed.py_docs.md)

### `param_num`

Occurrences: 1

Context: ...(FP16)   def parameterized_custom_name_func(func, param_num, param):     # customize the test name generator ...

[View in documentation](test_deepspeed.py_docs.md)

### `parameterized`

Occurrences: 18

Context: ...om functools import partial  import datasets from parameterized import parameterized  import tests.trainer.test_t...

[View in documentation](test_deepspeed.py_docs.md)

### `parameterized_custom_name_func`

Occurrences: 15

Context: ...vice(torch_device):     dtypes.append(FP16)   def parameterized_custom_name_func(func, param_num, param):     # customize the test...

[View in documentation](test_deepspeed.py_docs.md)

### `params_with_optims_and_schedulers`

Occurrences: 2

Context: ...params = list(itertools.product(stages, dtypes))  params_with_optims_and_schedulers = list(itertools.product(stages, dtypes, optims, ...

[View in documentation](test_deepspeed.py_docs.md)

### `partial`

Occurrences: 2

Context: ...t from copy import deepcopy from functools import partial  import datasets from parameterized import parame...

[View in documentation](test_deepspeed.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ...per_device_train_batch_size": 1,                 "per_device_eval_batch_size": 1,                 "gradient_accumulation_steps...

[View in documentation](test_deepspeed.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 15

Context: ...tly doesn't cover all keys (but it could)         per_device_train_batch_size = 2         ds_config["train_micro_batch_size_per...

[View in documentation](test_deepspeed.py_docs.md)

### `post_train_a`

Occurrences: 2

Context: ...*kwargs)              trainer.train()             post_train_a = trainer.model.a.item()              # XXX: for ...

[View in documentation](test_deepspeed.py_docs.md)

### `predict_with_generate`

Occurrences: 3

Context: ...e gpus"""      # Tests to devise #     #     # 1. predict_with_generate on multigpu - need to figure out how to give inpu...

[View in documentation](test_deepspeed.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...ner(                 model=model,                 processing_class=tokenizer,                 args=training_args,   ...

[View in documentation](test_deepspeed.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...onfig         self.assertTrue(str(model.h[0].attn.q_proj.weight.dtype) == "torch.bfloat16")         good_d...

[View in documentation](test_deepspeed.py_docs.md)

### `quality_checks`

Occurrences: 9

Context: ...train=True,             do_eval=True,             quality_checks=False,             fp32=True,         )      @par...

[View in documentation](test_deepspeed.py_docs.md)

### `raw_datasets`

Occurrences: 2

Context: ...ta_file, "validation": data_file}                 raw_datasets = datasets.load_dataset("json", data_files=data_f...

[View in documentation](test_deepspeed.py_docs.md)

### `real_launcher`

Occurrences: 6

Context: ...        return json.load(f)   def get_master_port(real_launcher=False):     """     When using a single gpu launc...

[View in documentation](test_deepspeed.py_docs.md)

### `remove_args`

Occurrences: 2

Context: ...      if remove_args_str is not None:             remove_args = remove_args_str.split()             args = [x f...

[View in documentation](test_deepspeed.py_docs.md)

### `remove_args_str`

Occurrences: 6

Context: ...       extra_args_str: str | None = None,         remove_args_str: str | None = None,     ):         # we are doing...

[View in documentation](test_deepspeed.py_docs.md)

### `report_to`

Occurrences: 4

Context: ...    "deepspeed": ds_config_dict,                 "report_to": "none",             }              training_arg...

[View in documentation](test_deepspeed.py_docs.md)

### `require_deepspeed`

Occurrences: 4

Context: ...xecute_subprocess_async,     mockenv_context,     require_deepspeed,     require_optuna,     require_torch_accelerato...

[View in documentation](test_deepspeed.py_docs.md)

### `require_deepspeed_aio`

Occurrences: 2

Context: ...port_base) + 1)     return master_port_base   def require_deepspeed_aio(test_case):     """     Decorator marking a test ...

[View in documentation](test_deepspeed.py_docs.md)

### `require_optuna`

Occurrences: 2

Context: ...,     mockenv_context,     require_deepspeed,     require_optuna,     require_torch_accelerator,     require_torch...

[View in documentation](test_deepspeed.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...t,     require_deepspeed,     require_optuna,     require_torch_accelerator,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_deepspeed.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 4

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_multi_accelerator,     run_first,     slow,     torch_device, ) fro...

[View in documentation](test_deepspeed.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...tage, dtype):         # this test exercises model.resize_token_embeddings() which requires param gathering outside         ...

[View in documentation](test_deepspeed.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 5

Context: ...eption) as context:                 trainer.train(resume_from_checkpoint=True)             self.assertTrue(               ...

[View in documentation](test_deepspeed.py_docs.md)

### `rotary_dim`

Occurrences: 2

Context: ...odel.config.max_position_embeddings, model.config.rotary_dim         )         self.assertFalse(torch.allclose...

[View in documentation](test_deepspeed.py_docs.md)

### `run_and_check`

Occurrences: 7

Context: ...sic_distributed(self, stage, dtype):         self.run_and_check(stage=stage, dtype=dtype, distributed=True)      ...

[View in documentation](test_deepspeed.py_docs.md)

### `run_clm`

Occurrences: 3

Context: ...s not used by `run_translation.py`, but it is in `run_clm.py`          data_dir = self.tests_dir / "fixture...

[View in documentation](test_deepspeed.py_docs.md)

### `run_first`

Occurrences: 10

Context: ...ch_fp16,     require_torch_multi_accelerator,     run_first,     slow,     torch_device, ) from transformers....

[View in documentation](test_deepspeed.py_docs.md)

### `run_trainer`

Occurrences: 3

Context: ... was saved to in step 1         output_dir = self.run_trainer(**kwargs, model_name=output_dir)          self.do...

[View in documentation](test_deepspeed.py_docs.md)

### `run_translation`

Occurrences: 2

Context: ... = [f"{self.examples_dir_str}/pytorch/translation/run_translation.py"]         launcher = get_launcher(distributed)...

[View in documentation](test_deepspeed.py_docs.md)

### `sample_text`

Occurrences: 4

Context: ...h {GPT2_TINY}             --train_file {data_dir}/sample_text.txt             --validation_file {data_dir}/samp...

[View in documentation](test_deepspeed.py_docs.md)

### `save_steps`

Occurrences: 5

Context: ...       "output_dir": output_dir,                 "save_steps": freq,                 "deepspeed": ds_config_di...

[View in documentation](test_deepspeed.py_docs.md)

### `save_strategy`

Occurrences: 2

Context: ...,             "num_train_epochs": 1,             "save_strategy": "steps",             "save_steps": 1,          ...

[View in documentation](test_deepspeed.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...on-Trainer DeepSpeed integration     """      def setUp(self):         super().setUp()          master_po...

[View in documentation](test_deepspeed.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...formers.trainer_utils import get_last_checkpoint, set_seed from transformers.utils import SAFE_WEIGHTS_NAME,...

[View in documentation](test_deepspeed.py_docs.md)

### `sinusoid_inp`

Occurrences: 3

Context: ...     # converted to BF16 by DeepSpeed             sinusoid_inp = torch.einsum("i , j -> i j", torch.arange(num_p...

[View in documentation](test_deepspeed.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ...       --label_smoothing_factor 0.1             --source_lang en             --target_lang ro             --rep...

[View in documentation](test_deepspeed.py_docs.md)

### `source_prefix`

Occurrences: 1

Context: ... none         """.split()         args.extend(["--source_prefix", '"translate English to Romanian: "'])          ...

[View in documentation](test_deepspeed.py_docs.md)

### `src_dir_str`

Occurrences: 3

Context: ...ug         # print(" ".join([f"\nPYTHONPATH={self.src_dir_str}"] +cmd)); die         execute_subprocess_async(c...

[View in documentation](test_deepspeed.py_docs.md)

### `synced_gpus`

Occurrences: 1

Context: ...ate`- with identical code branched with `if     # synced_gpus`     #     # 2. most tests should probably be run...

[View in documentation](test_deepspeed.py_docs.md)

### `target_encodings`

Occurrences: 2

Context: ...truncation=True                 )                 target_encodings = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_deepspeed.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ...or 0.1             --source_lang en             --target_lang ro             --report_to none         """.split...

[View in documentation](test_deepspeed.py_docs.md)

### `target_text`

Occurrences: 2

Context: ...t: {example['context']}"                 example["target_text"] = example["answers"]["text"][0] if len(example[...

[View in documentation](test_deepspeed.py_docs.md)

### `tearDown`

Occurrences: 4

Context: ...            "WORLD_SIZE": "1",         }      def tearDown(self):         super().tearDown()          # rese...

[View in documentation](test_deepspeed.py_docs.md)

### `test_arange_bf16`

Occurrences: 1

Context: ...=model.new_head.bias.device)),         )      def test_arange_bf16(self):         # Tests that configuring DeepSpeed...

[View in documentation](test_deepspeed.py_docs.md)

### `test_basic_distributed`

Occurrences: 1

Context: ...re_torch_multi_accelerator     @run_first     def test_basic_distributed(self, stage, dtype):         self.run_and_check(s...

[View in documentation](test_deepspeed.py_docs.md)

### `test_can_resume_training`

Occurrences: 1

Context: ...r):         # adapted from TrainerIntegrationTest.test_can_resume_training         # test normal resume for each stage separ...

[View in documentation](test_deepspeed.py_docs.md)

### `test_can_resume_training_errors`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_can_resume_training_errors(self, stage, dtype):         with mockenv_context...

[View in documentation](test_deepspeed.py_docs.md)

### `test_can_resume_training_normal`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_can_resume_training_normal(self, stage, dtype, optim, scheduler):         # ...

[View in documentation](test_deepspeed.py_docs.md)

### `test_case`

Occurrences: 4

Context: ...turn master_port_base   def require_deepspeed_aio(test_case):     """     Decorator marking a test that requi...

[View in documentation](test_deepspeed.py_docs.md)

### `test_clm`

Occurrences: 1

Context: ...eterized_custom_name_func)     @run_first     def test_clm(self, stage, dtype):         # this test exercise...

[View in documentation](test_deepspeed.py_docs.md)

### `test_clm_from_config_zero3_fp16`

Occurrences: 1

Context: ...)      @require_torch_fp16     @run_first     def test_clm_from_config_zero3_fp16(self):         # this test exercises AutoModel.fr...

[View in documentation](test_deepspeed.py_docs.md)

### `test_do_eval_no_train`

Occurrences: 1

Context: ...)      @require_torch_fp16     @run_first     def test_do_eval_no_train(self):         # testing only zero3 since zero2 m...

[View in documentation](test_deepspeed.py_docs.md)

### `test_ds_config_object`

Occurrences: 1

Context: ...rainer_state_are_the_same(state, state1)      def test_ds_config_object(self):         # test that we can switch from zer...

[View in documentation](test_deepspeed.py_docs.md)

### `test_ds_scheduler_hf_optimizer`

Occurrences: 1

Context: ...()         self.assertNotEqual(new_a, a)      def test_ds_scheduler_hf_optimizer(self):         a = 0         with mockenv_context...

[View in documentation](test_deepspeed.py_docs.md)

### `test_early_get_last_lr`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_early_get_last_lr(self, stage, dtype):         # with deepspeed's f...

[View in documentation](test_deepspeed.py_docs.md)

### `test_fake_notebook_no_launcher`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_fake_notebook_no_launcher(self, stage, dtype):         # this setup emulate...

[View in documentation](test_deepspeed.py_docs.md)

### `test_file_dir`

Occurrences: 1

Context: ...  ):         max_len = 32         data_dir = self.test_file_dir / "../fixtures/tests_samples/wmt_en_ro"         o...

[View in documentation](test_deepspeed.py_docs.md)

### `test_file_dir_str`

Occurrences: 5

Context: ...f.ds_config_file = {             "zero2": f"{self.test_file_dir_str}/ds_config_zero2.json",             "zero3": f"{s...

[View in documentation](test_deepspeed.py_docs.md)

### `test_fp32_distributed`

Occurrences: 1

Context: ...re_torch_multi_accelerator     @run_first     def test_fp32_distributed(self, stage, dtype):         # real model needs t...

[View in documentation](test_deepspeed.py_docs.md)

### `test_fp32_non_distributed`

Occurrences: 1

Context: ...eterized_custom_name_func)     @run_first     def test_fp32_non_distributed(self, stage, dtype):         # real model needs t...

[View in documentation](test_deepspeed.py_docs.md)

### `test_gradient_accumulation`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_gradient_accumulation(self, stage, dtype):         # this test measures...

[View in documentation](test_deepspeed.py_docs.md)

### `test_hf_ds_config_mismatch`

Occurrences: 1

Context: ...nough to run on one of zero stages --- #      def test_hf_ds_config_mismatch(self):         ds_config = self.get_config_dict(Z...

[View in documentation](test_deepspeed.py_docs.md)

### `test_hf_optimizer_with_offload`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_hf_optimizer_with_offload(self, stage, dtype):         # non-DS optimizers ...

[View in documentation](test_deepspeed.py_docs.md)

### `test_hf_scheduler_ds_optimizer`

Occurrences: 1

Context: ...()         self.assertNotEqual(new_a, a)      def test_hf_scheduler_ds_optimizer(self):         a = 0         with mockenv_context...

[View in documentation](test_deepspeed.py_docs.md)

### `test_hf_scheduler_hf_optimizer`

Occurrences: 1

Context: ...r:     # 4. HF scheduler + DS optimizer:      def test_hf_scheduler_hf_optimizer(self):         a = 0         with mockenv_context...

[View in documentation](test_deepspeed.py_docs.md)

### `test_hyperparameter_search`

Occurrences: 1

Context: ...utput but got none")      @require_optuna     def test_hyperparameter_search(self):         with mockenv_context(**self.dist_e...

[View in documentation](test_deepspeed.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...re_torch_multi_accelerator     @run_first     def test_inference(self, dtype):         if dtype == "bf16" and not ...

[View in documentation](test_deepspeed.py_docs.md)

### `test_init_zero3`

Occurrences: 1

Context: ...leak         unset_hf_deepspeed_config()      def test_init_zero3(self):         # test that zero.Init() works corr...

[View in documentation](test_deepspeed.py_docs.md)

### `test_init_zero3_fp16`

Occurrences: 1

Context: ...torch_fp16     @require_torch_accelerator     def test_init_zero3_fp16(self):         # test that zero.Init() works corr...

[View in documentation](test_deepspeed.py_docs.md)

### `test_init_zero3_missing_params`

Occurrences: 1

Context: ...tIn("Detected DeepSpeed ZeRO-3", cl.out)      def test_init_zero3_missing_params(self):         # test that zero.Init() for missin...

[View in documentation](test_deepspeed.py_docs.md)

### `test_load_best_model`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_load_best_model(self, stage, dtype):         # Test that forced d...

[View in documentation](test_deepspeed.py_docs.md)

### `test_load_state_dict_from_zero_checkpoint`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_load_state_dict_from_zero_checkpoint(self, stage, dtype):         # test that we can l...

[View in documentation](test_deepspeed.py_docs.md)

### `test_missed_zero3_init`

Occurrences: 2

Context: ...com/huggingface/transformers/pull/32299     # def test_missed_zero3_init(self):     #     from transformers import Trainer...

[View in documentation](test_deepspeed.py_docs.md)

### `test_resume_train_not_from_ds_checkpoint`

Occurrences: 1

Context: ...eterized_custom_name_func)     @run_first     def test_resume_train_not_from_ds_checkpoint(self, stage, dtype):         # do normal training...

[View in documentation](test_deepspeed.py_docs.md)

### `test_save_checkpoints`

Occurrences: 2

Context: ...name_func=parameterized_custom_name_func)     def test_save_checkpoints(self, stage, dtype):         # adapted from  Trai...

[View in documentation](test_deepspeed.py_docs.md)

### `test_stage3_nvme_offload`

Occurrences: 1

Context: ...ual(new_a, a)      @require_deepspeed_aio     def test_stage3_nvme_offload(self):         with mockenv_context(**self.dist_e...

[View in documentation](test_deepspeed.py_docs.md)

### `test_trainer`

Occurrences: 4

Context: ...erized import parameterized  import tests.trainer.test_trainer import transformers from tests.trainer.test_train...

[View in documentation](test_deepspeed.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...   unset_hf_deepspeed_config, ) from transformers.testing_utils import (     CaptureLogger,     CaptureStd,     C...

[View in documentation](test_deepspeed.py_docs.md)

### `tests.trainer.test_trainer`

Occurrences: 4

Context: ...s from parameterized import parameterized  import tests.trainer.test_trainer import transformers from tests.trainer.test_train...

[View in documentation](test_deepspeed.py_docs.md)

### `tests_dir`

Occurrences: 3

Context: ...t_dataset():                 data_file = str(self.tests_dir / "fixtures/tests_samples/SQUAD/sample.json")    ...

[View in documentation](test_deepspeed.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...       data_file = str(self.tests_dir / "fixtures/tests_samples/SQUAD/sample.json")                 data_files = ...

[View in documentation](test_deepspeed.py_docs.md)

### `to_safe_name`

Occurrences: 1

Context: ... first param     param_based_name = parameterized.to_safe_name("_".join(str(x) for x in param.args))     return ...

[View in documentation](test_deepspeed.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ... f"""             --model_type gpt2             --tokenizer_name {GPT2_TINY}             --train_file {data_dir}/s...

[View in documentation](test_deepspeed.py_docs.md)

### `torch`

Occurrences: 39

Context: ...e_on_device   if is_torch_available():     import torch     import torch.nn as nn      from tests.trainer...

[View in documentation](test_deepspeed.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...is_torch_available():     import torch     import torch.nn as nn      from tests.trainer.test_trainer import...

[View in documentation](test_deepspeed.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...h_multi_accelerator,     run_first,     slow,     torch_device, ) from transformers.trainer_utils import get_las...

[View in documentation](test_deepspeed.py_docs.md)

### `train_batch_size`

Occurrences: 7

Context: ...orks correctly         ds_config = {             "train_batch_size": 1,             "zero_optimization": {          ...

[View in documentation](test_deepspeed.py_docs.md)

### `train_dataset`

Occurrences: 6

Context: ...a_files=data_files, field="data")                 train_dataset = raw_datasets["train"].map(_add_eos_to_examples)...

[View in documentation](test_deepspeed.py_docs.md)

### `train_file`

Occurrences: 3

Context: ...  --model_name_or_path {model_name}             --train_file {data_dir}/train.json             --validation_fi...

[View in documentation](test_deepspeed.py_docs.md)

### `train_len`

Occurrences: 10

Context: ... "a": a,                 "b": b,                 "train_len": 8,                 "deepspeed": self.get_config...

[View in documentation](test_deepspeed.py_docs.md)

### `train_metrics`

Occurrences: 3

Context: ...ty_checks=True):         if do_train:             train_metrics = load_json(os.path.join(output_dir, "train_resul...

[View in documentation](test_deepspeed.py_docs.md)

### `train_micro_batch_size_per_gpu`

Occurrences: 1

Context: ...er_device_train_batch_size = 2         ds_config["train_micro_batch_size_per_gpu"] = per_device_train_batch_size + 2          ds_c...

[View in documentation](test_deepspeed.py_docs.md)

### `train_results`

Occurrences: 1

Context: ...ain_metrics = load_json(os.path.join(output_dir, "train_results.json"))             self.assertIn("train_samples_...

[View in documentation](test_deepspeed.py_docs.md)

### `train_samples_per_second`

Occurrences: 2

Context: ..."train_results.json"))             self.assertIn("train_samples_per_second", train_metrics)             if quality_checks:  ...

[View in documentation](test_deepspeed.py_docs.md)

### `trainer_state`

Occurrences: 1

Context: ..._list = [SAFE_WEIGHTS_NAME, "training_args.bin", "trainer_state.json", "config.json"]          if stage == ZERO2:...

[View in documentation](test_deepspeed.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_utils import get_last_checkpoint, set_seed from transfo...

[View in documentation](test_deepspeed.py_docs.md)

### `training_args`

Occurrences: 6

Context: ... AutoModel.from_pretrained(T5_TINY)     #         training_args = TrainingArguments(     #             output_dir...

[View in documentation](test_deepspeed.py_docs.md)

### `training_loss`

Occurrences: 2

Context: ...        no_grad_accum_loss = no_grad_accum_result.training_loss             no_grad_accum_a = no_grad_accum_train...

[View in documentation](test_deepspeed.py_docs.md)

### `transformer_outputs`

Occurrences: 2

Context: ...f forward(self, *args, **kwargs):                 transformer_outputs = self.transformer(*args, **kwargs)              ...

[View in documentation](test_deepspeed.py_docs.md)

### `transformers`

Occurrences: 23

Context: ...terized  import tests.trainer.test_trainer import transformers from tests.trainer.test_trainer import TrainerInt...

[View in documentation](test_deepspeed.py_docs.md)

### `transformers.integrations.deepspeed`

Occurrences: 2

Context: ...ainingArguments, is_torch_available, logging from transformers.integrations.deepspeed import (     HfDeepSpeedConfig,     is_deepspeed_...

[View in documentation](test_deepspeed.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2`

Occurrences: 1

Context: ...port deepspeed         import torch          from transformers.models.gpt2.modeling_gpt2 import GPT2PreTrainedModel          class TinyGPT...

[View in documentation](test_deepspeed.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._available,     unset_hf_deepspeed_config, ) from transformers.testing_utils import (     CaptureLogger,     CaptureStd,     C...

[View in documentation](test_deepspeed.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...    run_first,     slow,     torch_device, ) from transformers.trainer_utils import get_last_checkpoint, set_seed from transfo...

[View in documentation](test_deepspeed.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...r_utils import get_last_checkpoint, set_seed from transformers.utils import SAFE_WEIGHTS_NAME, is_torch_bf16_available...

[View in documentation](test_deepspeed.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ses import itertools import json import os import unittest from copy import deepcopy from functools import p...

[View in documentation](test_deepspeed.py_docs.md)

### `unset_hf_deepspeed_config`

Occurrences: 3

Context: ...fDeepSpeedConfig,     is_deepspeed_available,     unset_hf_deepspeed_config, ) from transformers.testing_utils import (     C...

[View in documentation](test_deepspeed.py_docs.md)

### `val_max_target_length`

Occurrences: 1

Context: ...      --max_target_length {max_len}             --val_max_target_length {max_len}             --warmup_steps 8           ...

[View in documentation](test_deepspeed.py_docs.md)

### `valid_dataset`

Occurrences: 2

Context: ...onvert_to_features, batched=True)                 valid_dataset = deepcopy(train_dataset)                 return ...

[View in documentation](test_deepspeed.py_docs.md)

### `validation_file`

Occurrences: 3

Context: ... --train_file {data_dir}/train.json             --validation_file {data_dir}/val.json             --output_dir {out...

[View in documentation](test_deepspeed.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...head = torch.nn.Linear(config.hidden_size, config.vocab_size, bias=True)              def forward(self, *args,...

[View in documentation](test_deepspeed.py_docs.md)

### `warmup_max_lr`

Occurrences: 1

Context: ... plus having the same WarmupLR's warmup_min_lr == warmup_max_lr in the config file         # but for some reason ...

[View in documentation](test_deepspeed.py_docs.md)

### `warmup_min_lr`

Occurrences: 1

Context: ...wer": 1         # plus having the same WarmupLR's warmup_min_lr == warmup_max_lr in the config file         # but...

[View in documentation](test_deepspeed.py_docs.md)

### `warmup_steps`

Occurrences: 3

Context: ...  --val_max_target_length {max_len}             --warmup_steps 8             --predict_with_generate            ...

[View in documentation](test_deepspeed.py_docs.md)

### `wmt_en_ro`

Occurrences: 1

Context: ...= self.test_file_dir / "../fixtures/tests_samples/wmt_en_ro"         output_dir = self.get_auto_remove_tmp_di...

[View in documentation](test_deepspeed.py_docs.md)

### `yes_grad_accum_a`

Occurrences: 3

Context: ...= yes_grad_accum_result.training_loss             yes_grad_accum_a = yes_grad_accum_trainer.model.a.item()          ...

[View in documentation](test_deepspeed.py_docs.md)

### `yes_grad_accum_b`

Occurrences: 2

Context: ...yes_grad_accum_trainer.model.a.item()             yes_grad_accum_b = yes_grad_accum_trainer.model.b.item()          ...

[View in documentation](test_deepspeed.py_docs.md)

### `yes_grad_accum_loss`

Occurrences: 2

Context: ...sult = yes_grad_accum_trainer.train()             yes_grad_accum_loss = yes_grad_accum_result.training_loss            ...

[View in documentation](test_deepspeed.py_docs.md)

### `yes_grad_accum_result`

Occurrences: 2

Context: ...t_accumulation_steps=4,             )             yes_grad_accum_result = yes_grad_accum_trainer.train()             yes_...

[View in documentation](test_deepspeed.py_docs.md)

### `yes_grad_accum_trainer`

Occurrences: 4

Context: ...ckenv_context(**self.dist_env_1_gpu):             yes_grad_accum_trainer = get_regression_trainer(                 **kwarg...

[View in documentation](test_deepspeed.py_docs.md)

### `zero2`

Occurrences: 6

Context: ...} --master_port {master_port}".split()   ZERO2 = "zero2" ZERO3 = "zero3"  FP16 = "fp16" BF16 = "bf16"  HF...

[View in documentation](test_deepspeed.py_docs.md)

### `zero_force_ds_cpu_optimizer`

Occurrences: 2

Context: ...mizer"]["device"] = "cpu"         ds_config_dict["zero_force_ds_cpu_optimizer"] = False  # offload is not efficient w/o CPUAdam...

[View in documentation](test_deepspeed.py_docs.md)

### `zero_optimization`

Occurrences: 18

Context: ...{             "train_batch_size": 1,             "zero_optimization": {                 "stage": 3,             },   ...

[View in documentation](test_deepspeed.py_docs.md)

