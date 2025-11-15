# Keywords: old_test_xla_examples.py

**File**: `examples/pytorch/old_test_xla_examples.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 HuggingFace Inc.. # # Licensed under the Apache License, Vers...

[View in documentation](old_test_xla_examples.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...}")     return results   stream_handler = logging.StreamHandler(sys.stdout) logger.addHandler(stream_handler)   @...

[View in documentation](old_test_xla_examples.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...ort patch  from transformers.testing_utils import TestCasePlus, require_torch_xla   logging.basicConfig(level=lo...

[View in documentation](old_test_xla_examples.py_docs.md)

### `TorchXLAExamplesTests`

Occurrences: 1

Context: ...andler(stream_handler)   @require_torch_xla class TorchXLAExamplesTests(TestCasePlus):     def test_run_glue(self):      ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   results = json.load(f)     else:         raise ValueError(f"can't find {path}")     return results   stream...

[View in documentation](old_test_xla_examples.py_docs.md)

### `all_results`

Occurrences: 1

Context: ...results = {}     path = os.path.join(output_dir, "all_results.json")     if os.path.exists(path):         with ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `do_eval`

Occurrences: 1

Context: ...MRPC/dev.csv             --do_train             --do_eval             --debug tpu_metrics_debug            ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `do_train`

Occurrences: 1

Context: ...fixtures/tests_samples/MRPC/dev.csv             --do_train             --do_eval             --debug tpu_met...

[View in documentation](old_test_xla_examples.py_docs.md)

### `eval_accuracy`

Occurrences: 1

Context: ..._dir)             self.assertGreaterEqual(result["eval_accuracy"], 0.75)              # Assert that the script ta...

[View in documentation](old_test_xla_examples.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ...         import xla_spawn          tmp_dir = self.get_auto_remove_tmp_dir()         testargs = f"""             ./examples/...

[View in documentation](old_test_xla_examples.py_docs.md)

### `get_results`

Occurrences: 2

Context: ...ogging.DEBUG)  logger = logging.getLogger()   def get_results(output_dir):     results = {}     path = os.path....

[View in documentation](old_test_xla_examples.py_docs.md)

### `json`

Occurrences: 3

Context: ...ons and # limitations under the License.   import json import logging import os import sys from time imp...

[View in documentation](old_test_xla_examples.py_docs.md)

### `learning_rate`

Occurrences: 1

Context: ...     --per_device_eval_batch_size=1             --learning_rate=1e-4             --max_steps=10             --war...

[View in documentation](old_test_xla_examples.py_docs.md)

### `logging`

Occurrences: 5

Context: ...mitations under the License.   import json import logging import os import sys from time import time from u...

[View in documentation](old_test_xla_examples.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...armup_steps=2             --seed=42             --max_seq_length=128             """.split()          with patch.o...

[View in documentation](old_test_xla_examples.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ...=1             --learning_rate=1e-4             --max_steps=10             --warmup_steps=2             --see...

[View in documentation](old_test_xla_examples.py_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ...rch/text-classification/run_glue.py             --model_name_or_path distilbert/distilbert-base-uncased             --...

[View in documentation](old_test_xla_examples.py_docs.md)

### `num_cores`

Occurrences: 2

Context: ...rch/text-classification/run_glue.py             --num_cores=8             ./examples/pytorch/text-classificat...

[View in documentation](old_test_xla_examples.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...)  logger = logging.getLogger()   def get_results(output_dir):     results = {}     path = os.path.join(output...

[View in documentation](old_test_xla_examples.py_docs.md)

### `patch`

Occurrences: 3

Context: ...s from time import time from unittest.mock import patch  from transformers.testing_utils import TestCaseP...

[View in documentation](old_test_xla_examples.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...    --per_device_train_batch_size=2             --per_device_eval_batch_size=1             --learning_rate=1e-4             --...

[View in documentation](old_test_xla_examples.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...          --debug tpu_metrics_debug             --per_device_train_batch_size=2             --per_device_eval_batch_size=1     ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `require_torch_xla`

Occurrences: 2

Context: ...m transformers.testing_utils import TestCasePlus, require_torch_xla   logging.basicConfig(level=logging.DEBUG)  logge...

[View in documentation](old_test_xla_examples.py_docs.md)

### `run_glue`

Occurrences: 2

Context: ...           ./examples/pytorch/text-classification/run_glue.py             --num_cores=8             ./exampl...

[View in documentation](old_test_xla_examples.py_docs.md)

### `stream_handler`

Occurrences: 2

Context: ...eError(f"can't find {path}")     return results   stream_handler = logging.StreamHandler(sys.stdout) logger.addHan...

[View in documentation](old_test_xla_examples.py_docs.md)

### `test_run_glue`

Occurrences: 1

Context: ...lass TorchXLAExamplesTests(TestCasePlus):     def test_run_glue(self):         import xla_spawn          tmp_dir ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `test_trainer_tpu`

Occurrences: 3

Context: ...       self.assertLess(end - start, 500)      def test_trainer_tpu(self):         import xla_spawn          testargs...

[View in documentation](old_test_xla_examples.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rom unittest.mock import patch  from transformers.testing_utils import TestCasePlus, require_torch_xla   logging....

[View in documentation](old_test_xla_examples.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...mp_dir}             --train_file ./tests/fixtures/tests_samples/MRPC/train.csv             --validation_file ./te...

[View in documentation](old_test_xla_examples.py_docs.md)

### `time`

Occurrences: 4

Context: ...ort json import logging import os import sys from time import time from unittest.mock import patch  from...

[View in documentation](old_test_xla_examples.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...run_glue(self):         import xla_spawn          tmp_dir = self.get_auto_remove_tmp_dir()         testargs...

[View in documentation](old_test_xla_examples.py_docs.md)

### `tpu_metrics_debug`

Occurrences: 1

Context: ...o_train             --do_eval             --debug tpu_metrics_debug             --per_device_train_batch_size=2      ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `train_file`

Occurrences: 1

Context: ...             --output_dir {tmp_dir}             --train_file ./tests/fixtures/tests_samples/MRPC/train.csv    ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import time from unittest.mock import patch  from transformers.testing_utils import TestCasePlus, require_torch_xla   logging....

[View in documentation](old_test_xla_examples.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...g import os import sys from time import time from unittest.mock import patch  from transformers.testing_utils imp...

[View in documentation](old_test_xla_examples.py_docs.md)

### `validation_file`

Occurrences: 1

Context: ...xtures/tests_samples/MRPC/train.csv             --validation_file ./tests/fixtures/tests_samples/MRPC/dev.csv      ...

[View in documentation](old_test_xla_examples.py_docs.md)

### `warmup_steps`

Occurrences: 1

Context: ...ate=1e-4             --max_steps=10             --warmup_steps=2             --seed=42             --max_seq_len...

[View in documentation](old_test_xla_examples.py_docs.md)

### `xla_spawn`

Occurrences: 4

Context: ...lus):     def test_run_glue(self):         import xla_spawn          tmp_dir = self.get_auto_remove_tmp_dir()...

[View in documentation](old_test_xla_examples.py_docs.md)

