# Keywords: test_trainer_tpu.py

**File**: `tests/trainer/test_trainer_tpu.py`
**Keywords extracted**: 38

---

## Keyword Index

### `Dataset`

Occurrences: 2

Context: ... torch import nn     from torch.utils.data import Dataset      from transformers import Trainer      class ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `DummyDataCollator`

Occurrences: 2

Context: ...(self, i) -> int:             return i      class DummyDataCollator:         def __call__(self, features):           ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `DummyDataset`

Occurrences: 2

Context: ...      from transformers import Trainer      class DummyDataset(Dataset):         def __init__(self, length: int ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `DummyModel`

Occurrences: 2

Context: ...es), "labels": torch.tensor(features)}      class DummyModel(nn.Module):         def __init__(self):          ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `EvalPrediction`

Occurrences: 2

Context: ...you have. #  import sys  from transformers import EvalPrediction, HfArgumentParser, TrainingArguments, is_torch_av...

[View in documentation](test_trainer_tpu.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...ort sys  from transformers import EvalPrediction, HfArgumentParser, TrainingArguments, is_torch_available from trans...

[View in documentation](test_trainer_tpu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_trainer_tpu.py_docs.md)

### `Trainer`

Occurrences: 2

Context: ...data import Dataset      from transformers import Trainer      class DummyDataset(Dataset):         def __i...

[View in documentation](test_trainer_tpu.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...sformers import EvalPrediction, HfArgumentParser, TrainingArguments, is_torch_available from transformers.utils impor...

[View in documentation](test_trainer_tpu.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...eturn i      class DummyDataCollator:         def __call__(self, features):             return {"input_ids":...

[View in documentation](test_trainer_tpu.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...elf):             return self.length          def __getitem__(self, i) -> int:             return i      class ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ner      class DummyDataset(Dataset):         def __init__(self, length: int = 101):             self.length...

[View in documentation](test_trainer_tpu.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...1):             self.length = length          def __len__(self):             return self.length          de...

[View in documentation](test_trainer_tpu.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...er.info("All distributed tests successful")   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](test_trainer_tpu.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...taset = DummyDataset(dataset_length)          def compute_metrics(p: EvalPrediction) -> dict:             sequentia...

[View in documentation](test_trainer_tpu.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...el(),             args=training_args,             data_collator=DummyDataCollator(),             eval_dataset=dat...

[View in documentation](test_trainer_tpu.py_docs.md)

### `dataset_length`

Occurrences: 2

Context: ...s is crucial for prediction for instance)     for dataset_length in [1001, 256, 15]:         dataset = DummyDatase...

[View in documentation](test_trainer_tpu.py_docs.md)

### `eval_accumulation_steps`

Occurrences: 2

Context: ...etrics)             exit(1)          trainer.args.eval_accumulation_steps = 2          metrics = trainer.evaluate()        ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...   data_collator=DummyDataCollator(),             eval_dataset=dataset,             compute_metrics=compute_metr...

[View in documentation](test_trainer_tpu.py_docs.md)

### `eval_success`

Occurrences: 2

Context: ...         logger.info(metrics)         if metrics["eval_success"] is not True:             logger.error(metrics) ...

[View in documentation](test_trainer_tpu.py_docs.md)

### `forward`

Occurrences: 1

Context: ...        self.fc = nn.Linear(120, 80)          def forward(self, input_ids, labels=None):             if lab...

[View in documentation](test_trainer_tpu.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__)   if is_torch_available():     import t...

[View in documentation](test_trainer_tpu.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...ef __call__(self, features):             return {"input_ids": torch.tensor(features), "labels": torch.tensor(...

[View in documentation](test_trainer_tpu.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...lPrediction, HfArgumentParser, TrainingArguments, is_torch_available from transformers.utils import logging   logger =...

[View in documentation](test_trainer_tpu.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ...cess = p.predictions.tolist() == sequential and p.label_ids.tolist() == sequential             return {"succe...

[View in documentation](test_trainer_tpu.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...    logger.warning(f"Process rank: {training_args.local_process_index}, device: {training_args.device}, ")      # Essen...

[View in documentation](test_trainer_tpu.py_docs.md)

### `logging`

Occurrences: 2

Context: ...is_torch_available from transformers.utils import logging   logger = logging.get_logger(__name__)   if is_t...

[View in documentation](test_trainer_tpu.py_docs.md)

### `num_cores`

Occurrences: 1

Context: ...his: # #   python examples/pytorch/xla_spawn.py --num_cores=8 tests/test_trainer_tpu.py # # Replace 8 with th...

[View in documentation](test_trainer_tpu.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...tParser((TrainingArguments,))     sys.argv += ["--output_dir", "./examples"]     training_args = parser.parse_...

[View in documentation](test_trainer_tpu.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...ut_dir", "./examples"]     training_args = parser.parse_args_into_dataclasses()[0]      logger.warning(f"Process rank: {trainin...

[View in documentation](test_trainer_tpu.py_docs.md)

### `test_success`

Occurrences: 2

Context: ...     logger.info(p.metrics)         if p.metrics["test_success"] is not True:             logger.error(p.metrics...

[View in documentation](test_trainer_tpu.py_docs.md)

### `test_trainer_tpu`

Occurrences: 1

Context: ...examples/pytorch/xla_spawn.py --num_cores=8 tests/test_trainer_tpu.py # # Replace 8 with the number of TPU cores you...

[View in documentation](test_trainer_tpu.py_docs.md)

### `torch`

Occurrences: 6

Context: ...r(__name__)   if is_torch_available():     import torch     from torch import nn     from torch.utils.dat...

[View in documentation](test_trainer_tpu.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...   import torch     from torch import nn     from torch.utils.data import Dataset      from transformers import Trai...

[View in documentation](test_trainer_tpu.py_docs.md)

### `training_args`

Occurrences: 4

Context: ...   sys.argv += ["--output_dir", "./examples"]     training_args = parser.parse_args_into_dataclasses()[0]      lo...

[View in documentation](test_trainer_tpu.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...number of TPU cores you have. #  import sys  from transformers import EvalPrediction, HfArgumentParser, Training...

[View in documentation](test_trainer_tpu.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...arser, TrainingArguments, is_torch_available from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](test_trainer_tpu.py_docs.md)

### `xla_spawn`

Occurrences: 2

Context: ...ith TPUs like this: # #   python examples/pytorch/xla_spawn.py --num_cores=8 tests/test_trainer_tpu.py # # Re...

[View in documentation](test_trainer_tpu.py_docs.md)

