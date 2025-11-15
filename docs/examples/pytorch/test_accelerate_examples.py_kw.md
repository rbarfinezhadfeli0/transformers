# Keywords: test_accelerate_examples.py

**File**: `examples/pytorch/test_accelerate_examples.py`
**Keywords extracted**: 99

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...r()   def get_setup_file():     parser = argparse.ArgumentParser()     parser.add_argument("-f")     args = parser...

[View in documentation](test_accelerate_examples.py_docs.md)

### `ExamplesTestsNoTrainer`

Occurrences: 1

Context: ...stdout) logger.addHandler(stream_handler)   class ExamplesTestsNoTrainer(TestCasePlus):     @classmethod     def setUpClas...

[View in documentation](test_accelerate_examples.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 HuggingFace Inc.. # # Licensed under the Apache License, Vers...

[View in documentation](test_accelerate_examples.py_docs.md)

### `StreamHandler`

Occurrences: 4

Context: ...}")     return results   stream_handler = logging.StreamHandler(sys.stdout) logger.addHandler(stream_handler)   c...

[View in documentation](test_accelerate_examples.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...fig  from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     run_command,     s...

[View in documentation](test_accelerate_examples.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   results = json.load(f)     else:         raise ValueError(f"can't find {path}")     return results   stream...

[View in documentation](test_accelerate_examples.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...e import unittest from unittest import mock  from accelerate.utils import write_basic_config  from transformers.test...

[View in documentation](test_accelerate_examples.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("-f")     args = parser.parse_args()     return a...

[View in documentation](test_accelerate_examples.py_docs.md)

### `all_results`

Occurrences: 1

Context: ...results = {}     path = os.path.join(output_dir, "all_results.json")     if os.path.exists(path):         with ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ons and # limitations under the License.   import argparse import json import logging import os import shuti...

[View in documentation](test_accelerate_examples.py_docs.md)

### `backend_device_count`

Occurrences: 3

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     run_command,     slow,     torch_device, )  ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `block_size`

Occurrences: 1

Context: ...le ./tests/fixtures/sample_text.txt             --block_size 128             --per_device_train_batch_size 5  ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `cats_vs_dogs_sample`

Occurrences: 1

Context: ...1k             --dataset_name hf-internal-testing/cats_vs_dogs_sample             --learning_rate 1e-4             --pe...

[View in documentation](test_accelerate_examples.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...42             --num_warmup_steps=2             --checkpointing_steps epoch             --with_tracking         """.spl...

[View in documentation](test_accelerate_examples.py_docs.md)

### `clm_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "clm_no_trainer")))      @unittest.skip("Zach is working on this....

[View in documentation](test_accelerate_examples.py_docs.md)

### `config_file`

Occurrences: 1

Context: ...   cls._launch_args = ["accelerate", "launch", "--config_file", cls.configPath]      @classmethod     def tearD...

[View in documentation](test_accelerate_examples.py_docs.md)

### `dataset_name`

Occurrences: 4

Context: ...semantic_segmentation_no_trainer.py             --dataset_name huggingface/semantic-segmentation-test-sample    ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `default_config`

Occurrences: 1

Context: ...       cls.configPath = os.path.join(cls.tmpdir, "default_config.yml")         write_basic_config(save_location=cl...

[View in documentation](test_accelerate_examples.py_docs.md)

### `do_reduce_labels`

Occurrences: 1

Context: ...-dataset_name qubvel-hf/ade20k-nano             --do_reduce_labels             --image_height 256             --imag...

[View in documentation](test_accelerate_examples.py_docs.md)

### `drop_last`

Occurrences: 1

Context: ... enough batches to train the model + would need a drop_last to work.             return          run_command(...

[View in documentation](test_accelerate_examples.py_docs.md)

### `eval_accuracy`

Occurrences: 4

Context: ...(tmp_dir)         self.assertGreaterEqual(result["eval_accuracy"], 0.75)         self.assertTrue(os.path.exists(o...

[View in documentation](test_accelerate_examples.py_docs.md)

### `eval_bleu`

Occurrences: 1

Context: ...(tmp_dir)         self.assertGreaterEqual(result["eval_bleu"], 30)         self.assertTrue(os.path.exists(os....

[View in documentation](test_accelerate_examples.py_docs.md)

### `eval_exact`

Occurrences: 1

Context: ...f1"], 28)         self.assertGreaterEqual(result["eval_exact"], 28)         self.assertTrue(os.path.exists(os....

[View in documentation](test_accelerate_examples.py_docs.md)

### `eval_overall_accuracy`

Occurrences: 1

Context: ...(tmp_dir)         self.assertGreaterEqual(result["eval_overall_accuracy"], 0.10)      @slow     @mock.patch.dict(os.envir...

[View in documentation](test_accelerate_examples.py_docs.md)

### `examples_dir`

Occurrences: 12

Context: ...p_dir()         testargs = f"""             {self.examples_dir}/pytorch/text-classification/run_glue_no_trainer....

[View in documentation](test_accelerate_examples.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 12

Context: ...run_glue_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp_dir()         testargs = f"""             {self.examp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `get_results`

Occurrences: 13

Context: ...rgs = parser.parse_args()     return args.f   def get_results(output_dir):     results = {}     path = os.path....

[View in documentation](test_accelerate_examples.py_docs.md)

### `get_setup_file`

Occurrences: 1

Context: ...ogging.DEBUG)  logger = logging.getLogger()   def get_setup_file():     parser = argparse.ArgumentParser()     par...

[View in documentation](test_accelerate_examples.py_docs.md)

### `glue_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "glue_no_trainer")))      @unittest.skip("Zach is working on this....

[View in documentation](test_accelerate_examples.py_docs.md)

### `image_classification_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "image_classification_no_trainer")))      @slow     @mock.patch.dict(os.environ, {...

[View in documentation](test_accelerate_examples.py_docs.md)

### `image_height`

Occurrences: 1

Context: ...nano             --do_reduce_labels             --image_height 256             --image_width 256             --n...

[View in documentation](test_accelerate_examples.py_docs.md)

### `image_width`

Occurrences: 1

Context: ...bels             --image_height 256             --image_width 256             --num_train_epochs 1             ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `json`

Occurrences: 13

Context: ...tions under the License.   import argparse import json import logging import os import shutil import sys...

[View in documentation](test_accelerate_examples.py_docs.md)

### `label_column_name`

Occurrences: 1

Context: ...            --checkpointing_steps 1             --label_column_name labels         """.split()          run_command(s...

[View in documentation](test_accelerate_examples.py_docs.md)

### `learning_rate`

Occurrences: 9

Context: ...     --per_device_eval_batch_size=1             --learning_rate=1e-4             --seed=42             --num_warm...

[View in documentation](test_accelerate_examples.py_docs.md)

### `logging`

Occurrences: 8

Context: ...the License.   import argparse import json import logging import os import shutil import sys import tempfil...

[View in documentation](test_accelerate_examples.py_docs.md)

### `max_train_steps`

Occurrences: 7

Context: ...dir {tmp_dir}             --seed=42             --max_train_steps=10             --num_warmup_steps=2             -...

[View in documentation](test_accelerate_examples.py_docs.md)

### `mlm_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "mlm_no_trainer")))      @slow     @mock.patch.dict(os.environ, {...

[View in documentation](test_accelerate_examples.py_docs.md)

### `mock`

Occurrences: 12

Context: ...ort tempfile import unittest from unittest import mock  from accelerate.utils import write_basic_config ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `model_name_or_path`

Occurrences: 11

Context: ...assification/run_glue_no_trainer.py             --model_name_or_path distilbert/distilbert-base-uncased             --...

[View in documentation](test_accelerate_examples.py_docs.md)

### `ner_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "ner_no_trainer")))      @slow     @mock.patch.dict(os.environ, {...

[View in documentation](test_accelerate_examples.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...50             --num_warmup_steps=8             --num_beams=6             --learning_rate=3e-3             --...

[View in documentation](test_accelerate_examples.py_docs.md)

### `num_train_epochs`

Occurrences: 4

Context: ...     --per_device_eval_batch_size 5             --num_train_epochs 2             --output_dir {tmp_dir}             ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `num_warmup_steps`

Occurrences: 7

Context: ...ing_rate=1e-4             --seed=42             --num_warmup_steps=2             --checkpointing_steps epoch        ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `output_dir`

Occurrences: 14

Context: ....parse_args()     return args.f   def get_results(output_dir):     results = {}     path = os.path.join(output...

[View in documentation](test_accelerate_examples.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...)     parser.add_argument("-f")     args = parser.parse_args()     return args.f   def get_results(output_dir)...

[View in documentation](test_accelerate_examples.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 11

Context: ...    --per_device_train_batch_size=2             --per_device_eval_batch_size=1             --learning_rate=1e-4             --...

[View in documentation](test_accelerate_examples.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 11

Context: ...fixtures/tests_samples/MRPC/dev.csv             --per_device_train_batch_size=2             --per_device_eval_batch_size=1     ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `qa_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "qa_no_trainer")))      @slow     @mock.patch.dict(os.environ, {...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_clm_no_trainer`

Occurrences: 1

Context: ...    {self.examples_dir}/pytorch/language-modeling/run_clm_no_trainer.py             --model_name_or_path distilbert/di...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_command`

Occurrences: 13

Context: ...(     TestCasePlus,     backend_device_count,     run_command,     slow,     torch_device, )   logging.basicCon...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_glue_no_trainer`

Occurrences: 1

Context: ...  {self.examples_dir}/pytorch/text-classification/run_glue_no_trainer.py             --model_name_or_path distilbert/di...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_image_classification_no_trainer`

Occurrences: 1

Context: ... {self.examples_dir}/pytorch/image-classification/run_image_classification_no_trainer.py             --model_name_or_path google/vit-ba...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_instance_segmentation_no_trainer`

Occurrences: 1

Context: ...{self.examples_dir}/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py             --model_name_or_path qubvel-hf/fin...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_mlm_no_trainer`

Occurrences: 1

Context: ...    {self.examples_dir}/pytorch/language-modeling/run_mlm_no_trainer.py             --model_name_or_path distilbert/di...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_ner_no_trainer`

Occurrences: 1

Context: ... {self.examples_dir}/pytorch/token-classification/run_ner_no_trainer.py             --model_name_or_path google-bert/b...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_object_detection_no_trainer`

Occurrences: 1

Context: ...     {self.examples_dir}/pytorch/object-detection/run_object_detection_no_trainer.py             --model_name_or_path qubvel-hf/det...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_qa_no_trainer`

Occurrences: 1

Context: ...   {self.examples_dir}/pytorch/question-answering/run_qa_no_trainer.py             --model_name_or_path google-bert/b...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_semantic_segmentation_no_trainer`

Occurrences: 1

Context: ...{self.examples_dir}/pytorch/semantic-segmentation/run_semantic_segmentation_no_trainer.py             --dataset_name huggingface/semanti...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_summarization_no_trainer`

Occurrences: 1

Context: ...        {self.examples_dir}/pytorch/summarization/run_summarization_no_trainer.py             --model_name_or_path google-t5/t5-...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_swag_no_trainer`

Occurrences: 1

Context: ...      {self.examples_dir}/pytorch/multiple-choice/run_swag_no_trainer.py             --model_name_or_path google-bert/b...

[View in documentation](test_accelerate_examples.py_docs.md)

### `run_translation_no_trainer`

Occurrences: 1

Context: ...          {self.examples_dir}/pytorch/translation/run_translation_no_trainer.py             --model_name_or_path sshleifer/stu...

[View in documentation](test_accelerate_examples.py_docs.md)

### `sample_text`

Occurrences: 4

Context: ...tilgpt2             --train_file ./tests/fixtures/sample_text.txt             --validation_file ./tests/fixture...

[View in documentation](test_accelerate_examples.py_docs.md)

### `save_location`

Occurrences: 1

Context: ... "default_config.yml")         write_basic_config(save_location=cls.configPath)         cls._launch_args = ["acce...

[View in documentation](test_accelerate_examples.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...NoTrainer(TestCasePlus):     @classmethod     def setUpClass(cls):         # Write Accelerate config, will pic...

[View in documentation](test_accelerate_examples.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...parse import json import logging import os import shutil import sys import tempfile import unittest from u...

[View in documentation](test_accelerate_examples.py_docs.md)

### `source_lang`

Occurrences: 2

Context: ... sshleifer/student_marian_en_ro_6_1             --source_lang en             --target_lang ro             --tra...

[View in documentation](test_accelerate_examples.py_docs.md)

### `stream_handler`

Occurrences: 8

Context: ...eError(f"can't find {path}")     return results   stream_handler = logging.StreamHandler(sys.stdout) logger.addHan...

[View in documentation](test_accelerate_examples.py_docs.md)

### `summarization_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "summarization_no_trainer")))      @slow     @mock.patch.dict(os.environ, {...

[View in documentation](test_accelerate_examples.py_docs.md)

### `swag_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "swag_no_trainer")))      @slow     @mock.patch.dict(os.environ, {...

[View in documentation](test_accelerate_examples.py_docs.md)

### `target_lang`

Occurrences: 2

Context: ...ro_6_1             --source_lang en             --target_lang ro             --train_file tests/fixtures/tests_...

[View in documentation](test_accelerate_examples.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ..._file", cls.configPath]      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdir)      @slo...

[View in documentation](test_accelerate_examples.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...logging import os import shutil import sys import tempfile import unittest from unittest import mock  from a...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_map`

Occurrences: 2

Context: ...(tmp_dir)         self.assertGreaterEqual(result["test_map"], 0.10)      @slow     @mock.patch.dict(os.envir...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_clm_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_clm_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_glue_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_glue_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_image_classification_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_image_classification_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_instance_segmentation_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_instance_segmentation_no_trainer(self):         stream_handler = logging.StreamHan...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_mlm_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_mlm_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_ner_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_ner_no_trainer(self):         # with so little data distributed ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_object_detection_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_object_detection_no_trainer(self):         stream_handler = logging.StreamHan...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_semantic_segmentation_no_trainer`

Occurrences: 1

Context: ...r, "translation_no_trainer")))      @slow     def test_run_semantic_segmentation_no_trainer(self):         stream_handler = logging.StreamHan...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_squad_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_squad_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_summarization_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_summarization_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_swag_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_swag_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `test_run_translation_no_trainer`

Occurrences: 1

Context: ...ODE": "offline", "DVCLIVE_TEST": "true"})     def test_run_translation_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_accelerate_examples.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tils import write_basic_config  from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_accelerate_examples.py_docs.md)

### `tests_samples`

Occurrences: 12

Context: ...mp_dir}             --train_file ./tests/fixtures/tests_samples/MRPC/train.csv             --validation_file ./te...

[View in documentation](test_accelerate_examples.py_docs.md)

### `tmp_dir`

Occurrences: 53

Context: ...)     def test_run_glue_no_trainer(self):         tmp_dir = self.get_auto_remove_tmp_dir()         testargs...

[View in documentation](test_accelerate_examples.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...kend_device_count,     run_command,     slow,     torch_device, )   logging.basicConfig(level=logging.DEBUG)  lo...

[View in documentation](test_accelerate_examples.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...             --output_dir {tmp_dir}             --train_file ./tests/fixtures/tests_samples/MRPC/train.csv    ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...accuracy"], 0.75)         self.assertLess(result["train_loss"], 0.6)         self.assertTrue(os.path.exists(os...

[View in documentation](test_accelerate_examples.py_docs.md)

### `train_val_split`

Occurrences: 1

Context: ...e 1             --max_train_steps 2             --train_val_split 0.1             --seed 42             --output_di...

[View in documentation](test_accelerate_examples.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... accelerate.utils import write_basic_config  from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_accelerate_examples.py_docs.md)

### `translation_no_trainer`

Occurrences: 1

Context: ....assertTrue(os.path.exists(os.path.join(tmp_dir, "translation_no_trainer")))      @slow     def test_run_semantic_segmenta...

[View in documentation](test_accelerate_examples.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...s import shutil import sys import tempfile import unittest from unittest import mock  from accelerate.utils ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...xtures/tests_samples/MRPC/train.csv             --validation_file ./tests/fixtures/tests_samples/MRPC/dev.csv      ...

[View in documentation](test_accelerate_examples.py_docs.md)

### `with_tracking`

Occurrences: 9

Context: ...        --checkpointing_steps epoch             --with_tracking         """.split()          run_command(self._la...

[View in documentation](test_accelerate_examples.py_docs.md)

### `write_basic_config`

Occurrences: 2

Context: ...nittest import mock  from accelerate.utils import write_basic_config  from transformers.testing_utils import (     Tes...

[View in documentation](test_accelerate_examples.py_docs.md)

