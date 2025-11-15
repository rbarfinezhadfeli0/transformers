# Keywords: trainer_qa.py

**File**: `examples/pytorch/question-answering/trainer_qa.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](trainer_qa.py_docs.md)

### `PredictionOutput`

Occurrences: 2

Context: ..._available from transformers.trainer_utils import PredictionOutput, speed_metrics   if is_torch_xla_available():    ...

[View in documentation](trainer_qa.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...         # tpu-comment: Logging debug metrics for PyTorch/XLA (compile, execute times, ops, etc.)          ...

[View in documentation](trainer_qa.py_docs.md)

### `QuestionAnsweringTrainer`

Occurrences: 1

Context: ...    import torch_xla.debug.metrics as met   class QuestionAnsweringTrainer(Trainer):     def __init__(self, *args, eval_exam...

[View in documentation](trainer_qa.py_docs.md)

### `Trainer`

Occurrences: 3

Context: ...limitations under the License. """ A subclass of `Trainer` specific to Question-Answering tasks """  import...

[View in documentation](trainer_qa.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... class QuestionAnsweringTrainer(Trainer):     def __init__(self, *args, eval_examples=None, post_process_fun...

[View in documentation](trainer_qa.py_docs.md)

### `callback_handler`

Occurrences: 1

Context: ...et.metrics_report())          self.control = self.callback_handler.on_evaluate(self.args, self.state, self.control, ...

[View in documentation](trainer_qa.py_docs.md)

### `compute_metrics`

Occurrences: 16

Context: ...putation, we will do it in the loop here.         compute_metrics = self.compute_metrics         self.compute_metri...

[View in documentation](trainer_qa.py_docs.md)

### `eval_batch_size`

Occurrences: 2

Context: ...pute_metrics         total_batch_size = self.args.eval_batch_size * self.args.world_size         output.metrics.upd...

[View in documentation](trainer_qa.py_docs.md)

### `eval_dataloader`

Occurrences: 2

Context: ...if eval_dataset is None else eval_dataset         eval_dataloader = self.get_eval_dataloader(eval_dataset)         ...

[View in documentation](trainer_qa.py_docs.md)

### `eval_dataset`

Occurrences: 7

Context: ...n = post_process_function      def evaluate(self, eval_dataset=None, eval_examples=None, ignore_keys=None, metri...

[View in documentation](trainer_qa.py_docs.md)

### `eval_examples`

Occurrences: 9

Context: ...ngTrainer(Trainer):     def __init__(self, *args, eval_examples=None, post_process_function=None, **kwargs):     ...

[View in documentation](trainer_qa.py_docs.md)

### `eval_preds`

Occurrences: 2

Context: ...ain node write the results by default             eval_preds = self.post_process_function(eval_examples, eval_...

[View in documentation](trainer_qa.py_docs.md)

### `evaluate`

Occurrences: 1

Context: ...process_function = post_process_function      def evaluate(self, eval_dataset=None, eval_examples=None, igno...

[View in documentation](trainer_qa.py_docs.md)

### `evaluation_loop`

Occurrences: 2

Context: ...ime.time()         try:             output = self.evaluation_loop(                 eval_dataloader,                ...

[View in documentation](trainer_qa.py_docs.md)

### `get_eval_dataloader`

Occurrences: 1

Context: ... else eval_dataset         eval_dataloader = self.get_eval_dataloader(eval_dataset)         eval_examples = self.eval_e...

[View in documentation](trainer_qa.py_docs.md)

### `get_test_dataloader`

Occurrences: 1

Context: ... str = "test"):         predict_dataloader = self.get_test_dataloader(predict_dataset)          # Temporarily disable m...

[View in documentation](trainer_qa.py_docs.md)

### `ignore_keys`

Occurrences: 6

Context: ...uate(self, eval_dataset=None, eval_examples=None, ignore_keys=None, metric_key_prefix: str = "eval"):         e...

[View in documentation](trainer_qa.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...th import time  from transformers import Trainer, is_torch_xla_available from transformers.trainer_utils import Prediction...

[View in documentation](trainer_qa.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...ictionOutput(predictions=predictions.predictions, label_ids=predictions.label_ids, metrics=metrics) ...

[View in documentation](trainer_qa.py_docs.md)

### `master_print`

Occurrences: 1

Context: ...compile, execute times, ops, etc.)             xm.master_print(met.metrics_report())          self.control = sel...

[View in documentation](trainer_qa.py_docs.md)

### `math`

Occurrences: 3

Context: ... specific to Question-Answering tasks """  import math import time  from transformers import Trainer, is...

[View in documentation](trainer_qa.py_docs.md)

### `metric_key_prefix`

Occurrences: 14

Context: ...taset=None, eval_examples=None, ignore_keys=None, metric_key_prefix: str = "eval"):         eval_dataset = self.eval_...

[View in documentation](trainer_qa.py_docs.md)

### `metrics_report`

Occurrences: 1

Context: ...times, ops, etc.)             xm.master_print(met.metrics_report())          self.control = self.callback_handler....

[View in documentation](trainer_qa.py_docs.md)

### `num_samples`

Occurrences: 6

Context: ...efix,                 start_time,                 num_samples=output.num_samples,                 num_steps=mat...

[View in documentation](trainer_qa.py_docs.md)

### `num_steps`

Occurrences: 2

Context: ...  num_samples=output.num_samples,                 num_steps=math.ceil(output.num_samples / total_batch_size),...

[View in documentation](trainer_qa.py_docs.md)

### `on_evaluate`

Occurrences: 1

Context: ...())          self.control = self.callback_handler.on_evaluate(self.args, self.state, self.control, metrics)    ...

[View in documentation](trainer_qa.py_docs.md)

### `post_process_function`

Occurrences: 7

Context: ...    def __init__(self, *args, eval_examples=None, post_process_function=None, **kwargs):         super().__init__(*args, ...

[View in documentation](trainer_qa.py_docs.md)

### `predict`

Occurrences: 2

Context: ...control, metrics)         return metrics      def predict(self, predict_dataset, predict_examples, ignore_k...

[View in documentation](trainer_qa.py_docs.md)

### `predict_dataloader`

Occurrences: 2

Context: ...s=None, metric_key_prefix: str = "test"):         predict_dataloader = self.get_test_dataloader(predict_dataset)      ...

[View in documentation](trainer_qa.py_docs.md)

### `predict_dataset`

Occurrences: 3

Context: ...cs)         return metrics      def predict(self, predict_dataset, predict_examples, ignore_keys=None, metric_key_p...

[View in documentation](trainer_qa.py_docs.md)

### `predict_examples`

Occurrences: 2

Context: ...n metrics      def predict(self, predict_dataset, predict_examples, ignore_keys=None, metric_key_prefix: str = "test...

[View in documentation](trainer_qa.py_docs.md)

### `prediction_loss_only`

Occurrences: 4

Context: ...otherwise we defer to                 # self.args.prediction_loss_only                 prediction_loss_only=True if comp...

[View in documentation](trainer_qa.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...   metrics = output.metrics          if self.args.should_log:             # Only the main node log the results...

[View in documentation](trainer_qa.py_docs.md)

### `should_save`

Occurrences: 1

Context: ...nd self.compute_metrics is not None and self.args.should_save:             # Only the main node write the resul...

[View in documentation](trainer_qa.py_docs.md)

### `speed_metrics`

Occurrences: 3

Context: ...ansformers.trainer_utils import PredictionOutput, speed_metrics   if is_torch_xla_available():     import torch_x...

[View in documentation](trainer_qa.py_docs.md)

### `start_time`

Occurrences: 4

Context: ...trics         self.compute_metrics = None         start_time = time.time()         try:             output = s...

[View in documentation](trainer_qa.py_docs.md)

### `time`

Occurrences: 5

Context: ... Question-Answering tasks """  import math import time  from transformers import Trainer, is_torch_xla_a...

[View in documentation](trainer_qa.py_docs.md)

### `torch_xla`

Occurrences: 2

Context: ...metrics   if is_torch_xla_available():     import torch_xla.core.xla_model as xm     import torch_xla.debug.m...

[View in documentation](trainer_qa.py_docs.md)

### `torch_xla.core.xla_model`

Occurrences: 1

Context: ...metrics   if is_torch_xla_available():     import torch_xla.core.xla_model as xm     import torch_xla.debug.metrics as met  ...

[View in documentation](trainer_qa.py_docs.md)

### `torch_xla.debug.metrics`

Occurrences: 1

Context: ... import torch_xla.core.xla_model as xm     import torch_xla.debug.metrics as met   class QuestionAnsweringTrainer(Trainer):...

[View in documentation](trainer_qa.py_docs.md)

### `total_batch_size`

Occurrences: 4

Context: ...   self.compute_metrics = compute_metrics         total_batch_size = self.args.eval_batch_size * self.args.world_siz...

[View in documentation](trainer_qa.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...Trainer, is_torch_xla_available from transformers.trainer_utils import PredictionOutput, speed_metrics   if is_to...

[View in documentation](trainer_qa.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...nswering tasks """  import math import time  from transformers import Trainer, is_torch_xla_available from trans...

[View in documentation](trainer_qa.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...rmers import Trainer, is_torch_xla_available from transformers.trainer_utils import PredictionOutput, speed_metrics   if is_to...

[View in documentation](trainer_qa.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...atch_size = self.args.eval_batch_size * self.args.world_size         output.metrics.update(             speed_...

[View in documentation](trainer_qa.py_docs.md)

### `xla_model`

Occurrences: 1

Context: ..._torch_xla_available():     import torch_xla.core.xla_model as xm     import torch_xla.debug.metrics as met  ...

[View in documentation](trainer_qa.py_docs.md)

