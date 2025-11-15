# Keywords: test_model_zoo.py

**File**: `tests/deepspeed/test_model_zoo.py`
**Keywords extracted**: 101

---

## Keyword Index

### `DataFrame`

Occurrences: 1

Context: ...nal notes on tapas # 1. "Table must be of type pd.DataFrame" failure   # TODO: new models to add: #   def get...

[View in documentation](test_model_zoo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_model_zoo.py_docs.md)

### `RegressionModelConfig`

Occurrences: 1

Context: ...sts.trainer.test_trainer import (  # noqa         RegressionModelConfig,         RegressionPreTrainedModel,         get_r...

[View in documentation](test_model_zoo.py_docs.md)

### `RegressionPreTrainedModel`

Occurrences: 1

Context: ... (  # noqa         RegressionModelConfig,         RegressionPreTrainedModel,         get_regression_trainer,     )   set_seed...

[View in documentation](test_model_zoo.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_model_zoo.py_docs.md)

### `TestDeepSpeedModelZoo`

Occurrences: 1

Context: ...equire_deepspeed @require_torch_accelerator class TestDeepSpeedModelZoo(TestCasePlus):     """This class is for testing v...

[View in documentation](test_model_zoo.py_docs.md)

### `TrainerIntegrationCommon`

Occurrences: 1

Context: ...meterized  from tests.trainer.test_trainer import TrainerIntegrationCommon  # noqa from transformers import is_torch_availab...

[View in documentation](test_model_zoo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      if task not in task_cmds:             raise ValueError(f"don't know of task {task}, have {task_cmds.keys...

[View in documentation](test_model_zoo.py_docs.md)

### `args_ds`

Occurrences: 2

Context: ....keys()}")          cmd = task_cmds[task]         args_ds = f"--deepspeed {self.test_file_dir_str}/ds_confi...

[View in documentation](test_model_zoo.py_docs.md)

### `args_main`

Occurrences: 2

Context: ...   data_dir_xsum = f"{data_dir_samples}/xsum"     args_main = """         --do_train         --max_train_samp...

[View in documentation](test_model_zoo.py_docs.md)

### `args_model`

Occurrences: 4

Context: ...del.upper().replace('-', '_')}_TINY"]             args_model = f"--model_name_or_path {model_name}".split()   ...

[View in documentation](test_model_zoo.py_docs.md)

### `args_out`

Occurrences: 2

Context: ...tput_dir = self.get_auto_remove_tmp_dir()         args_out = f"--output_dir {output_dir}".split()          c...

[View in documentation](test_model_zoo.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_tests_dir,...

[View in documentation](test_model_zoo.py_docs.md)

### `big_bird`

Occurrences: 2

Context: ... BIG_BIRD_TINY = "hf-internal-testing/tiny-random-big_bird" BLENDERBOT_TINY = "hf-internal-testing/tiny-rand...

[View in documentation](test_model_zoo.py_docs.md)

### `bigbird_pegasus`

Occurrences: 2

Context: ...D_PEGASUS_TINY = "hf-internal-testing/tiny-random-bigbird_pegasus" BIG_BIRD_TINY = "hf-internal-testing/tiny-random...

[View in documentation](test_model_zoo.py_docs.md)

### `block_size`

Occurrences: 1

Context: ...ile {FIXTURE_DIRECTORY}/sample_text.txt         --block_size 8         """,         "mlm": f"""         {scrip...

[View in documentation](test_model_zoo.py_docs.md)

### `cats_vs_dogs_sample`

Occurrences: 1

Context: ...py             --dataset_name hf-internal-testing/cats_vs_dogs_sample             --remove_unused_columns False        ...

[View in documentation](test_model_zoo.py_docs.md)

### `check_call`

Occurrences: 1

Context: ...elf.src_dir_str}"] +cmd)); die         subprocess.check_call(cmd, shell=True)         assert os.path.exists(re...

[View in documentation](test_model_zoo.py_docs.md)

### `chkpt_dir`

Occurrences: 4

Context: ... that the fp32 weights get reconsolidated         chkpt_dir = f"{output_dir}/checkpoint-1"         recovered_...

[View in documentation](test_model_zoo.py_docs.md)

### `cnn_dailymail`

Occurrences: 1

Context: ...g/tiny-random-mpnet" PEGASUS_TINY = "stas/pegasus-cnn_dailymail-tiny-random" PROPHETNET_TINY = "hf-internal-testi...

[View in documentation](test_model_zoo.py_docs.md)

### `data_dir_samples`

Occurrences: 5

Context: ...master_port}".split()   def make_task_cmds():     data_dir_samples = f"{FIXTURE_DIRECTORY}/tests_samples"     data_d...

[View in documentation](test_model_zoo.py_docs.md)

### `data_dir_wmt`

Occurrences: 2

Context: ...amples = f"{FIXTURE_DIRECTORY}/tests_samples"     data_dir_wmt = f"{data_dir_samples}/wmt_en_ro"     data_dir_xs...

[View in documentation](test_model_zoo.py_docs.md)

### `data_dir_xsum`

Occurrences: 2

Context: ...ata_dir_wmt = f"{data_dir_samples}/wmt_en_ro"     data_dir_xsum = f"{data_dir_samples}/xsum"     args_main = """ ...

[View in documentation](test_model_zoo.py_docs.md)

### `dataset_name`

Occurrences: 1

Context: ...ication/run_image_classification.py             --dataset_name hf-internal-testing/cats_vs_dogs_sample          ...

[View in documentation](test_model_zoo.py_docs.md)

### `dirname`

Occurrences: 3

Context: ...s import os import subprocess from os.path import dirname  from parameterized import parameterized  from te...

[View in documentation](test_model_zoo.py_docs.md)

### `do_train`

Occurrences: 1

Context: ..._dir_samples}/xsum"     args_main = """         --do_train         --max_train_samples 4         --per_devic...

[View in documentation](test_model_zoo.py_docs.md)

### `ds_config_`

Occurrences: 1

Context: ... args_ds = f"--deepspeed {self.test_file_dir_str}/ds_config_{stage}.json".split()          output_dir = self.g...

[View in documentation](test_model_zoo.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ...(     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_tests_dir,     require_deepspeed,     re...

[View in documentation](test_model_zoo.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ..._{stage}.json".split()          output_dir = self.get_auto_remove_tmp_dir()         args_out = f"--output_dir {output_dir}"...

[View in documentation](test_model_zoo.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...ie         execute_subprocess_async(cmd, env=self.get_env())          # 2. test that the fp32 weights get r...

[View in documentation](test_model_zoo.py_docs.md)

### `get_launcher`

Occurrences: 2

Context: ...ame" failure   # TODO: new models to add: #   def get_launcher(distributed=False):     # 1. explicitly set --num...

[View in documentation](test_model_zoo.py_docs.md)

### `get_regression_trainer`

Occurrences: 1

Context: ...onfig,         RegressionPreTrainedModel,         get_regression_trainer,     )   set_seed(42)  FIXTURE_DIRECTORY = get_te...

[View in documentation](test_model_zoo.py_docs.md)

### `get_task_cmd`

Occurrences: 2

Context: ...xternal script - can do multiple gpus"""      def get_task_cmd(self, task, stage):         # return a ready to r...

[View in documentation](test_model_zoo.py_docs.md)

### `get_tests_dir`

Occurrences: 3

Context: ...d_device_count,     execute_subprocess_async,     get_tests_dir,     require_deepspeed,     require_torch_acceler...

[View in documentation](test_model_zoo.py_docs.md)

### `gpt_neo`

Occurrences: 2

Context: ..." GPT_NEO_TINY = "hf-internal-testing/tiny-random-gpt_neo" LAYOUTLM_TINY = "hf-internal-testing/tiny-layout...

[View in documentation](test_model_zoo.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...ns False             --max_steps 10             --image_processor_name {DS_TESTS_DIRECTORY}/vit_feature_extractor.json  ...

[View in documentation](test_model_zoo.py_docs.md)

### `img_clas`

Occurrences: 2

Context: ...   # "tapas", multiple issues         ],         "img_clas": [             "vit",         ],     }      scri...

[View in documentation](test_model_zoo.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ntegrationCommon  # noqa from transformers import is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_model_zoo.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import itertools import os import subprocess from os.path import d...

[View in documentation](test_model_zoo.py_docs.md)

### `label_column_name`

Occurrences: 1

Context: ...RECTORY}/vit_feature_extractor.json             --label_column_name labels         """,     }      launcher = get_lau...

[View in documentation](test_model_zoo.py_docs.md)

### `make_task_cmds`

Occurrences: 2

Context: ..._gpus} --master_port {master_port}".split()   def make_task_cmds():     data_dir_samples = f"{FIXTURE_DIRECTORY}/t...

[View in documentation](test_model_zoo.py_docs.md)

### `master_port`

Occurrences: 3

Context: ...ce_count(torch_device)) if distributed else 1     master_port = os.environ.get("DS_TEST_PORT", DEFAULT_MASTER_P...

[View in documentation](test_model_zoo.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ..._file {data_dir_samples}/MRPC/train.csv         --max_seq_length 12         --task_name MRPC         """,         ...

[View in documentation](test_model_zoo.py_docs.md)

### `max_source_length`

Occurrences: 2

Context: ...source_lang en         --target_lang ro         --max_source_length 12         --max_target_length 12         """,   ...

[View in documentation](test_model_zoo.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ...      --remove_unused_columns False             --max_steps 10             --image_processor_name {DS_TESTS_D...

[View in documentation](test_model_zoo.py_docs.md)

### `max_target_length`

Occurrences: 2

Context: ..._lang ro         --max_source_length 12         --max_target_length 12         """,         "sum": f"""         {scri...

[View in documentation](test_model_zoo.py_docs.md)

### `max_train_samples`

Occurrences: 1

Context: ...     args_main = """         --do_train         --max_train_samples 4         --per_device_train_batch_size 2        ...

[View in documentation](test_model_zoo.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...     for model in tasks2models[task]:             model_name = globals()[f"{model.upper().replace('-', '_')}_T...

[View in documentation](test_model_zoo.py_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ...ce('-', '_')}_TINY"]             args_model = f"--model_name_or_path {model_name}".split()             cmds[f"{task}_{...

[View in documentation](test_model_zoo.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...d a tiny model for each     #     # should have "{model_type.upper()}_TINY" corresponding vars defined, e.g., ...

[View in documentation](test_model_zoo.py_docs.md)

### `name_func`

Occurrences: 1

Context: ...md, output_dir      @parameterized.expand(params, name_func=parameterized_custom_name_func)     def test_zero...

[View in documentation](test_model_zoo.py_docs.md)

### `num_gpus`

Occurrences: 4

Context: ...th mode gpus because we use very little data)     num_gpus = min(2, backend_device_count(torch_device)) if d...

[View in documentation](test_model_zoo.py_docs.md)

### `num_nodes`

Occurrences: 3

Context: ...her(distributed=False):     # 1. explicitly set --num_nodes=1 just in case these tests end up run on a multi-...

[View in documentation](test_model_zoo.py_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...        --per_device_train_batch_size 2         --num_train_epochs 1         --fp16         --report_to none        ...

[View in documentation](test_model_zoo.py_docs.md)

### `os.path`

Occurrences: 4

Context: ...import itertools import os import subprocess from os.path import dirname  from parameterized import paramet...

[View in documentation](test_model_zoo.py_docs.md)

### `output_dir`

Occurrences: 6

Context: ...dir_str}/ds_config_{stage}.json".split()          output_dir = self.get_auto_remove_tmp_dir()         args_out...

[View in documentation](test_model_zoo.py_docs.md)

### `param_based_name`

Occurrences: 2

Context: ..., as by default it shows only the first param     param_based_name = parameterized.to_safe_name("_".join(str(x) for ...

[View in documentation](test_model_zoo.py_docs.md)

### `param_num`

Occurrences: 1

Context: ...[BF16]   def parameterized_custom_name_func(func, param_num, param):     # customize the test name generator ...

[View in documentation](test_model_zoo.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...port subprocess from os.path import dirname  from parameterized import parameterized  from tests.trainer.test_tra...

[View in documentation](test_model_zoo.py_docs.md)

### `parameterized_custom_name_func`

Occurrences: 2

Context: ...f16_gpu_available(): #     dtypes += [BF16]   def parameterized_custom_name_func(func, param_num, param):     # customize the test...

[View in documentation](test_model_zoo.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...-do_train         --max_train_samples 4         --per_device_train_batch_size 2         --num_train_epochs 1         --fp16    ...

[View in documentation](test_model_zoo.py_docs.md)

### `recovered_model_path`

Occurrences: 4

Context: ... chkpt_dir = f"{output_dir}/checkpoint-1"         recovered_model_path = f"{chkpt_dir}/out.bin"         cmd = f"{chkpt_d...

[View in documentation](test_model_zoo.py_docs.md)

### `remove_unused_columns`

Occurrences: 1

Context: ...nternal-testing/cats_vs_dogs_sample             --remove_unused_columns False             --max_steps 10             --im...

[View in documentation](test_model_zoo.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...    --num_train_epochs 1         --fp16         --report_to none         """.split()      # try to cover as m...

[View in documentation](test_model_zoo.py_docs.md)

### `require_deepspeed`

Occurrences: 2

Context: ... execute_subprocess_async,     get_tests_dir,     require_deepspeed,     require_torch_accelerator,     run_first,   ...

[View in documentation](test_model_zoo.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...nc,     get_tests_dir,     require_deepspeed,     require_torch_accelerator,     run_first,     slow,     torch_device, ) fro...

[View in documentation](test_model_zoo.py_docs.md)

### `research_projects`

Occurrences: 2

Context: ...rnal-testing/tiny-random-dpr" # - "dpr"  examples/research_projects/rag-end2end-retriever/ RAG_TINY = "hf-internal-te...

[View in documentation](test_model_zoo.py_docs.md)

### `run_clm`

Occurrences: 1

Context: ...lm": f"""         {scripts_dir}/language-modeling/run_clm.py         --train_file {FIXTURE_DIRECTORY}/sampl...

[View in documentation](test_model_zoo.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...ire_deepspeed,     require_torch_accelerator,     run_first,     slow,     torch_device, ) from transformers....

[View in documentation](test_model_zoo.py_docs.md)

### `run_glue`

Occurrences: 1

Context: ...": f"""         {scripts_dir}/text-classification/run_glue.py         --train_file {data_dir_samples}/MRPC/t...

[View in documentation](test_model_zoo.py_docs.md)

### `run_image_classification`

Occurrences: 1

Context: ...: f"""         {scripts_dir}/image-classification/run_image_classification.py             --dataset_name hf-internal-testing...

[View in documentation](test_model_zoo.py_docs.md)

### `run_mlm`

Occurrences: 1

Context: ...lm": f"""         {scripts_dir}/language-modeling/run_mlm.py         --train_file {FIXTURE_DIRECTORY}/sampl...

[View in documentation](test_model_zoo.py_docs.md)

### `run_qa`

Occurrences: 2

Context: ...iny-random-lxmert" # - "lxmert" doesn't work with run_qa.py CLIP_TINY = "hf-internal-testing/tiny-random-c...

[View in documentation](test_model_zoo.py_docs.md)

### `run_summarization`

Occurrences: 1

Context: ...  "sum": f"""         {scripts_dir}/summarization/run_summarization.py         --train_file {data_dir_xsum}/sample.js...

[View in documentation](test_model_zoo.py_docs.md)

### `run_translation`

Occurrences: 1

Context: ...  "trans": f"""         {scripts_dir}/translation/run_translation.py         --train_file {data_dir_wmt}/train.json...

[View in documentation](test_model_zoo.py_docs.md)

### `sample_text`

Occurrences: 2

Context: ...n_clm.py         --train_file {FIXTURE_DIRECTORY}/sample_text.txt         --block_size 8         """,         "...

[View in documentation](test_model_zoo.py_docs.md)

### `save_steps`

Occurrences: 1

Context: ...   # 1. generate the checkpoint         cmd += "--save_steps 1".split()         # keep for quick debug        ...

[View in documentation](test_model_zoo.py_docs.md)

### `scripts_dir`

Occurrences: 8

Context: ...clas": [             "vit",         ],     }      scripts_dir = f"{ROOT_DIRECTORY}/examples/pytorch"      tasks...

[View in documentation](test_model_zoo.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ..._device, ) from transformers.trainer_utils import set_seed   if is_torch_available():     from tests.trainer...

[View in documentation](test_model_zoo.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ... --train_file {data_dir_wmt}/train.json         --source_lang en         --target_lang ro         --max_source_...

[View in documentation](test_model_zoo.py_docs.md)

### `speech_to_text`

Occurrences: 2

Context: ...H_TO_TEXT_TINY = "hf-internal-testing/tiny-random-speech_to_text" # - "speech_to_text", nothing under pytorch exam...

[View in documentation](test_model_zoo.py_docs.md)

### `src_dir_str`

Occurrences: 2

Context: ...ug         # print(" ".join([f"\nPYTHONPATH={self.src_dir_str}"] + cmd)); die         execute_subprocess_async(...

[View in documentation](test_model_zoo.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...r the License.  import itertools import os import subprocess from os.path import dirname  from parameterized i...

[View in documentation](test_model_zoo.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ...mt}/train.json         --source_lang en         --target_lang ro         --max_source_length 12         --max_t...

[View in documentation](test_model_zoo.py_docs.md)

### `task_cmds`

Occurrences: 5

Context: ...args_model             # else:      return cmds   task_cmds = make_task_cmds()  ZERO2 = "zero2" ZERO3 = "zero...

[View in documentation](test_model_zoo.py_docs.md)

### `task_name`

Occurrences: 1

Context: ...C/train.csv         --max_seq_length 12         --task_name MRPC         """,         "img_clas": f"""       ...

[View in documentation](test_model_zoo.py_docs.md)

### `test_file_dir_str`

Occurrences: 1

Context: ..._cmds[task]         args_ds = f"--deepspeed {self.test_file_dir_str}/ds_config_{stage}.json".split()          output_...

[View in documentation](test_model_zoo.py_docs.md)

### `test_trainer`

Occurrences: 2

Context: ...eterized import parameterized  from tests.trainer.test_trainer import TrainerIntegrationCommon  # noqa from tran...

[View in documentation](test_model_zoo.py_docs.md)

### `test_zero_to_fp32`

Occurrences: 1

Context: ...name_func=parameterized_custom_name_func)     def test_zero_to_fp32(self, stage, task):         # testing the ability...

[View in documentation](test_model_zoo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_model_zoo.py_docs.md)

### `tests.trainer.test_trainer`

Occurrences: 2

Context: ...me  from parameterized import parameterized  from tests.trainer.test_trainer import TrainerIntegrationCommon  # noqa from tran...

[View in documentation](test_model_zoo.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...s():     data_dir_samples = f"{FIXTURE_DIRECTORY}/tests_samples"     data_dir_wmt = f"{data_dir_samples}/wmt_en_r...

[View in documentation](test_model_zoo.py_docs.md)

### `to_safe_name`

Occurrences: 1

Context: ... first param     param_based_name = parameterized.to_safe_name("_".join(str(x) for x in param.args))     return ...

[View in documentation](test_model_zoo.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...e_torch_accelerator,     run_first,     slow,     torch_device, ) from transformers.trainer_utils import set_see...

[View in documentation](test_model_zoo.py_docs.md)

### `train_file`

Occurrences: 6

Context: ...pts_dir}/translation/run_translation.py         --train_file {data_dir_wmt}/train.json         --source_lang e...

[View in documentation](test_model_zoo.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_utils import set_seed   if is_torch_available():     fr...

[View in documentation](test_model_zoo.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...iner import TrainerIntegrationCommon  # noqa from transformers import is_torch_available from transformers.testi...

[View in documentation](test_model_zoo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_model_zoo.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...    run_first,     slow,     torch_device, ) from transformers.trainer_utils import set_seed   if is_torch_available():     fr...

[View in documentation](test_model_zoo.py_docs.md)

### `vit_feature_extractor`

Occurrences: 1

Context: ...      --image_processor_name {DS_TESTS_DIRECTORY}/vit_feature_extractor.json             --label_column_name labels      ...

[View in documentation](test_model_zoo.py_docs.md)

### `wmt_en_ro`

Occurrences: 1

Context: ..._samples"     data_dir_wmt = f"{data_dir_samples}/wmt_en_ro"     data_dir_xsum = f"{data_dir_samples}/xsum"  ...

[View in documentation](test_model_zoo.py_docs.md)

