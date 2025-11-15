# Keywords: trainer_seq2seq_qa.py

**File**: `examples/pytorch/question-answering/trainer_seq2seq_qa.py`
**Keywords extracted**: 56

---

## Keyword Index

### `Dataset`

Occurrences: 2

Context: ...ing import Optional  from torch.utils.data import Dataset  from transformers import Seq2SeqTrainer, is_torc...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...s """  import math import time from typing import Optional  from torch.utils.data import Dataset  from trans...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `PredictionOutput`

Occurrences: 2

Context: ..._available from transformers.trainer_utils import PredictionOutput, speed_metrics   if is_torch_xla_available():    ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...         # tpu-comment: Logging debug metrics for PyTorch/XLA (compile, execute times, ops, etc.)          ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `QuestionAnsweringSeq2SeqTrainer`

Occurrences: 1

Context: ...    import torch_xla.debug.metrics as met   class QuestionAnsweringSeq2SeqTrainer(Seq2SeqTrainer):     def __init__(self, *args, ev...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `Seq2SeqTrainer`

Occurrences: 2

Context: ...ils.data import Dataset  from transformers import Seq2SeqTrainer, is_torch_xla_available from transformers.trainer...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nAnsweringSeq2SeqTrainer(Seq2SeqTrainer):     def __init__(self, *args, eval_examples=None, post_process_fun...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `callback_handler`

Occurrences: 1

Context: ...et.metrics_report())          self.control = self.callback_handler.on_evaluate(self.args, self.state, self.control, ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `compute_metrics`

Occurrences: 16

Context: ...putation, we will do it in the loop here.         compute_metrics = self.compute_metrics         self.compute_metri...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `eval_batch_size`

Occurrences: 2

Context: ...pute_metrics         total_batch_size = self.args.eval_batch_size * self.args.world_size         output.metrics.upd...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `eval_dataloader`

Occurrences: 2

Context: ...if eval_dataset is None else eval_dataset         eval_dataloader = self.get_eval_dataloader(eval_dataset)         ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `eval_dataset`

Occurrences: 8

Context: ...= post_process_function      # def evaluate(self, eval_dataset=None, eval_examples=None, ignore_keys=None, metri...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `eval_examples`

Occurrences: 10

Context: ...er(Seq2SeqTrainer):     def __init__(self, *args, eval_examples=None, post_process_function=None, **kwargs):     ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `eval_preds`

Occurrences: 2

Context: ...ain node write the results by default             eval_preds = self.post_process_function(eval_examples, eval_...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `evaluate`

Occurrences: 2

Context: ...ocess_function = post_process_function      # def evaluate(self, eval_dataset=None, eval_examples=None, igno...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `evaluation_loop`

Occurrences: 2

Context: ...ime.time()         try:             output = self.evaluation_loop(                 eval_dataloader,                ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `gen_kwargs`

Occurrences: 10

Context: ...       metric_key_prefix: str = "eval",         **gen_kwargs,     ) -> dict[str, float]:         gen_kwargs = ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `generation_max_length`

Occurrences: 2

Context: ...en_kwargs.get("max_length") is None and self.args.generation_max_length is not None:             gen_kwargs["max_length"]...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `generation_num_beams`

Occurrences: 2

Context: ...gen_kwargs.get("num_beams") is None and self.args.generation_num_beams is not None:             gen_kwargs["num_beams"] ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `get_eval_dataloader`

Occurrences: 1

Context: ... else eval_dataset         eval_dataloader = self.get_eval_dataloader(eval_dataset)         eval_examples = self.eval_e...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `get_test_dataloader`

Occurrences: 1

Context: ..._kwargs.copy()          predict_dataloader = self.get_test_dataloader(predict_dataset)          # Temporarily disable m...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `ignore_keys`

Occurrences: 7

Context: ...uate(self, eval_dataset=None, eval_examples=None, ignore_keys=None, metric_key_prefix: str = "eval"):     def e...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...Dataset  from transformers import Seq2SeqTrainer, is_torch_xla_available from transformers.trainer_utils import Prediction...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...ictionOutput(predictions=predictions.predictions, label_ids=predictions.label_ids, metrics=metrics) ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `master_print`

Occurrences: 1

Context: ...compile, execute times, ops, etc.)             xm.master_print(met.metrics_report())          self.control = sel...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `math`

Occurrences: 3

Context: ... specific to Question-Answering tasks """  import math import time from typing import Optional  from tor...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...       # training args         if gen_kwargs.get("max_length") is None and self.args.generation_max_length is ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `metric_key_prefix`

Occurrences: 15

Context: ...taset=None, eval_examples=None, ignore_keys=None, metric_key_prefix: str = "eval"):     def evaluate(         self,  ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `metrics_report`

Occurrences: 1

Context: ...times, ops, etc.)             xm.master_print(met.metrics_report())          self.control = self.callback_handler....

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ....generation_max_length         if gen_kwargs.get("num_beams") is None and self.args.generation_num_beams is n...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `num_samples`

Occurrences: 6

Context: ...efix,                 start_time,                 num_samples=output.num_samples,                 num_steps=mat...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `num_steps`

Occurrences: 2

Context: ...  num_samples=output.num_samples,                 num_steps=math.ceil(output.num_samples / total_batch_size),...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `on_evaluate`

Occurrences: 1

Context: ...())          self.control = self.callback_handler.on_evaluate(self.args, self.state, self.control, metrics)    ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `post_process_function`

Occurrences: 7

Context: ...    def __init__(self, *args, eval_examples=None, post_process_function=None, **kwargs):         super().__init__(*args, ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `predict`

Occurrences: 2

Context: ...control, metrics)         return metrics      def predict(         self, predict_dataset, predict_examples,...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `predict_dataloader`

Occurrences: 2

Context: ...    self._gen_kwargs = gen_kwargs.copy()          predict_dataloader = self.get_test_dataloader(predict_dataset)      ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `predict_dataset`

Occurrences: 3

Context: ...   return metrics      def predict(         self, predict_dataset, predict_examples, ignore_keys=None, metric_key_p...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `predict_examples`

Occurrences: 2

Context: ...      def predict(         self, predict_dataset, predict_examples, ignore_keys=None, metric_key_prefix: str = "test...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `prediction_loss_only`

Occurrences: 4

Context: ...otherwise we defer to                 # self.args.prediction_loss_only                 prediction_loss_only=True if comp...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...   metrics = output.metrics          if self.args.should_log:             # Only the main node log the results...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `should_save`

Occurrences: 1

Context: ...nd self.compute_metrics is not None and self.args.should_save:             # Only the main node write the resul...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `speed_metrics`

Occurrences: 3

Context: ...ansformers.trainer_utils import PredictionOutput, speed_metrics   if is_torch_xla_available():     import torch_x...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `start_time`

Occurrences: 4

Context: ...trics         self.compute_metrics = None         start_time = time.time()         try:             output = s...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `time`

Occurrences: 5

Context: ... Question-Answering tasks """  import math import time from typing import Optional  from torch.utils.dat...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ath import time from typing import Optional  from torch.utils.data import Dataset  from transformers import Seq2SeqT...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `torch_xla`

Occurrences: 2

Context: ...metrics   if is_torch_xla_available():     import torch_xla.core.xla_model as xm     import torch_xla.debug.m...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `torch_xla.core.xla_model`

Occurrences: 1

Context: ...metrics   if is_torch_xla_available():     import torch_xla.core.xla_model as xm     import torch_xla.debug.metrics as met  ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `torch_xla.debug.metrics`

Occurrences: 1

Context: ... import torch_xla.core.xla_model as xm     import torch_xla.debug.metrics as met   class QuestionAnsweringSeq2SeqTrainer(Se...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `total_batch_size`

Occurrences: 4

Context: ...   self.compute_metrics = compute_metrics         total_batch_size = self.args.eval_batch_size * self.args.world_siz...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...Trainer, is_torch_xla_available from transformers.trainer_utils import PredictionOutput, speed_metrics   if is_to...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ional  from torch.utils.data import Dataset  from transformers import Seq2SeqTrainer, is_torch_xla_available fro...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...mport Seq2SeqTrainer, is_torch_xla_available from transformers.trainer_utils import PredictionOutput, speed_metrics   if is_to...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Answering tasks """  import math import time from typing import Optional  from torch.utils.data import Dat...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...atch_size = self.args.eval_batch_size * self.args.world_size         output.metrics.update(             speed_...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

### `xla_model`

Occurrences: 1

Context: ..._torch_xla_available():     import torch_xla.core.xla_model as xm     import torch_xla.debug.metrics as met  ...

[View in documentation](trainer_seq2seq_qa.py_docs.md)

