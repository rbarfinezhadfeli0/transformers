# Keywords: trainer_callback.py

**File**: `src/transformers/trainer_callback.py`
**Keywords extracted**: 137

---

## Keyword Index

### `.utils`

Occurrences: 2

Context: ...he learning rate.         train_dataloader (`torch.utils.data.DataLoader`, *optional*):             The cu...

[View in documentation](trainer_callback.py_docs.md)

### `BaseImageProcessor`

Occurrences: 1

Context: ...     processing_class ([`PreTrainedTokenizer` or `BaseImageProcessor` or `ProcessorMixin` or `FeatureExtractionMixin`]...

[View in documentation](trainer_callback.py_docs.md)

### `CallbackHandler`

Occurrences: 1

Context: ...lled after a prediction step.         """   class CallbackHandler(TrainerCallback):     """Internal class that just...

[View in documentation](trainer_callback.py_docs.md)

### `DataLoader`

Occurrences: 2

Context: ...rate.         train_dataloader (`torch.utils.data.DataLoader`, *optional*):             The current dataloader...

[View in documentation](trainer_callback.py_docs.md)

### `DefaultFlowCallback`

Occurrences: 4

Context: ...aloader = None          if not any(isinstance(cb, DefaultFlowCallback) for cb in self.callbacks):             logger.wa...

[View in documentation](trainer_callback.py_docs.md)

### `EarlyStoppingCallback`

Occurrences: 5

Context: ...O writing.      Example:      ```python     class EarlyStoppingCallback(TrainerCallback, ExportableState):         def __...

[View in documentation](trainer_callback.py_docs.md)

### `ExportableState`

Occurrences: 6

Context: ...cks:                 if not isinstance(callback, (ExportableState)):                     raise TypeError(          ...

[View in documentation](trainer_callback.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 1

Context: ...` or `BaseImageProcessor` or `ProcessorMixin` or `FeatureExtractionMixin`]):             The processing class used for enc...

[View in documentation](trainer_callback.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020-present the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](trainer_callback.py_docs.md)

### `IntervalStrategy`

Occurrences: 7

Context: ...tqdm.auto import tqdm  from .trainer_utils import IntervalStrategy, SaveStrategy, has_length from .training_args imp...

[View in documentation](trainer_callback.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...``"""      def state(self) -> dict:         raise NotImplementedError("You must implement a `state` function to utilize...

[View in documentation](trainer_callback.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np from tqdm.auto import ...

[View in documentation](trainer_callback.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ... be used to make some decisions.         model ([`PreTrainedModel`] or `torch.nn.Module`):             The model be...

[View in documentation](trainer_callback.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ... model being trained.         processing_class ([`PreTrainedTokenizer` or `BaseImageProcessor` or `ProcessorMixin` or `...

[View in documentation](trainer_callback.py_docs.md)

### `PrinterCallback`

Occurrences: 3

Context: ...e, see the code of the     simple [`~transformers.PrinterCallback`].      Example:      ```python     class Printer...

[View in documentation](trainer_callback.py_docs.md)

### `ProcessorMixin`

Occurrences: 1

Context: ...`PreTrainedTokenizer` or `BaseImageProcessor` or `ProcessorMixin` or `FeatureExtractionMixin`]):             The p...

[View in documentation](trainer_callback.py_docs.md)

### `ProgressCallback`

Occurrences: 1

Context: ...hould_save = True          return control   class ProgressCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](trainer_callback.py_docs.md)

### `SaveStrategy`

Occurrences: 4

Context: ...qdm  from .trainer_utils import IntervalStrategy, SaveStrategy, has_length from .training_args import TrainingAr...

[View in documentation](trainer_callback.py_docs.md)

### `StatefulTrainerCallback`

Occurrences: 1

Context: ...in TensorBoard.         stateful_callbacks (`list[StatefulTrainerCallback]`, *optional*):             Callbacks attached to...

[View in documentation](trainer_callback.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...            impact the way data will be logged in TensorBoard.         stateful_callbacks (`list[StatefulTraine...

[View in documentation](trainer_callback.py_docs.md)

### `TrainerCallback`

Occurrences: 15

Context: ...imizer when checkpointing     and passed to the [`TrainerCallback`].      <Tip>      In all this class, one step is...

[View in documentation](trainer_callback.py_docs.md)

### `TrainerControl`

Occurrences: 34

Context: ... k, v)         return instance   @dataclass class TrainerControl(ExportableState):     """     A class that handle...

[View in documentation](trainer_callback.py_docs.md)

### `TrainerState`

Occurrences: 35

Context: ...= logging.get_logger(__name__)   @dataclass class TrainerState:     """     A class containing the [`Trainer`] i...

[View in documentation](trainer_callback.py_docs.md)

### `TrainingArguments`

Occurrences: 37

Context: ...veStrategy, has_length from .training_args import TrainingArguments from .utils import logging   logger = logging.get...

[View in documentation](trainer_callback.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ck, (ExportableState)):                     raise TypeError(                         f"All callbacks passed t...

[View in documentation](trainer_callback.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...ck(TrainerCallback, ExportableState):         def __init__(self, early_stopping_patience: int = 1, early_sto...

[View in documentation](trainer_callback.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...Optional[list["TrainerCallback"]] = None      def __post_init__(self):         if self.log_history is None:      ...

[View in documentation](trainer_callback.py_docs.md)

### `_new_epoch`

Occurrences: 1

Context: ...       self.should_training_stop = False      def _new_epoch(self):         """Internal method that resets the...

[View in documentation](trainer_callback.py_docs.md)

### `_new_step`

Occurrences: 1

Context: ..."         self.should_epoch_stop = False      def _new_step(self):         """Internal method that resets the...

[View in documentation](trainer_callback.py_docs.md)

### `_new_training`

Occurrences: 1

Context: ...ool = False     should_log: bool = False      def _new_training(self):         """Internal method that resets the...

[View in documentation](trainer_callback.py_docs.md)

### `add_callback`

Occurrences: 3

Context: ... []         for cb in callbacks:             self.add_callback(cb)         self.model = model         self.proce...

[View in documentation](trainer_callback.py_docs.md)

### `auto_find_batch_size`

Occurrences: 1

Context: ...raining dataloader. Only needed when             `auto_find_batch_size` has been used.         num_input_tokens_seen (`i...

[View in documentation](trainer_callback.py_docs.md)

### `best_global_step`

Occurrences: 2

Context: ...ue of the best metric encountered so far.         best_global_step (`int`, *optional*):             When tracking th...

[View in documentation](trainer_callback.py_docs.md)

### `best_metric`

Occurrences: 7

Context: ...ogs done since the beginning of training.         best_metric (`float`, *optional*):             When tracking ...

[View in documentation](trainer_callback.py_docs.md)

### `best_model_checkpoint`

Occurrences: 3

Context: ...ic was encountered.             Used for setting `best_model_checkpoint`.         best_model_checkpoint (`str`, *optional...

[View in documentation](trainer_callback.py_docs.md)

### `call_event`

Occurrences: 16

Context: ...te, control: TrainerControl):         return self.call_event("on_init_end", args, state, control)      def on_...

[View in documentation](trainer_callback.py_docs.md)

### `callback_list`

Occurrences: 3

Context: ...       + "callbacks is\n:"                 + self.callback_list             )      def add_callback(self, callbac...

[View in documentation](trainer_callback.py_docs.md)

### `cb_class`

Occurrences: 3

Context: ... isinstance(callback, type) else callback         cb_class = callback if isinstance(callback, type) else cal...

[View in documentation](trainer_callback.py_docs.md)

### `check_metric_value`

Occurrences: 2

Context: ...self.early_stopping_patience_counter = 0      def check_metric_value(self, args, state, control, metric_value):       ...

[View in documentation](trainer_callback.py_docs.md)

### `class`

Occurrences: 21

Context: ...he License. """ Callbacks to use with the Trainer class and customize the training loop. """  import data...

[View in documentation](trainer_callback.py_docs.md)

### `compute_steps`

Occurrences: 1

Context: ...)         return cls(**json.loads(text))      def compute_steps(self, args, max_steps):         """         Calcu...

[View in documentation](trainer_callback.py_docs.md)

### `containing`

Occurrences: 1

Context: ...dataclass class TrainerState:     """     A class containing the [`Trainer`] inner state that will be saved al...

[View in documentation](trainer_callback.py_docs.md)

### `current_step`

Occurrences: 3

Context: ...state.max_steps, dynamic_ncols=True)         self.current_step = 0      def on_step_end(self, args, state, contr...

[View in documentation](trainer_callback.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...s import json import math from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](trainer_callback.py_docs.md)

### `dataclasses`

Occurrences: 3

Context: ...lass and customize the training loop. """  import dataclasses import json import math from dataclasses import d...

[View in documentation](trainer_callback.py_docs.md)

### `dynamic_ncols`

Occurrences: 2

Context: ...  self.training_bar = tqdm(total=state.max_steps, dynamic_ncols=True)         self.current_step = 0      def on_s...

[View in documentation](trainer_callback.py_docs.md)

### `early_stopping_patience`

Occurrences: 14

Context: ...ack, ExportableState):         def __init__(self, early_stopping_patience: int = 1, early_stopping_threshold: Optional[floa...

[View in documentation](trainer_callback.py_docs.md)

### `early_stopping_patience_counter`

Occurrences: 11

Context: ...hreshold = early_stopping_threshold             # early_stopping_patience_counter denotes the number of times validation metrics fa...

[View in documentation](trainer_callback.py_docs.md)

### `early_stopping_threshold`

Occurrences: 12

Context: ... __init__(self, early_stopping_patience: int = 1, early_stopping_threshold: Optional[float] = 0.0):             self.early_s...

[View in documentation](trainer_callback.py_docs.md)

### `eval_dataloader`

Occurrences: 7

Context: ...The current dataloader used for training.         eval_dataloader (`torch.utils.data.DataLoader`, *optional*):     ...

[View in documentation](trainer_callback.py_docs.md)

### `eval_delay`

Occurrences: 2

Context: ...step % state.eval_steps == 0             and args.eval_delay <= state.global_step         ):             contr...

[View in documentation](trainer_callback.py_docs.md)

### `eval_steps`

Occurrences: 4

Context: ...0):             Log every X updates steps         eval_steps (`int`, *optional*):             Run an evaluatio...

[View in documentation](trainer_callback.py_docs.md)

### `eval_strategy`

Occurrences: 3

Context: ...         # Evaluate         if (             args.eval_strategy == IntervalStrategy.STEPS             and state.g...

[View in documentation](trainer_callback.py_docs.md)

### `from`

Occurrences: 10

Context: .... """  import dataclasses import json import math from dataclasses import dataclass from typing import O...

[View in documentation](trainer_callback.py_docs.md)

### `from_state`

Occurrences: 2

Context: ...elevant callbacks should implement a `state` and `from_state` function.     """      epoch: Optional[float] = ...

[View in documentation](trainer_callback.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nts from .utils import logging   logger = logging.get_logger(__name__)   @dataclass class TrainerState:     ""...

[View in documentation](trainer_callback.py_docs.md)

### `global_step`

Occurrences: 10

Context: ...rcentage of the current epoch completed).         global_step (`int`, *optional*, defaults to 0):             D...

[View in documentation](trainer_callback.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 1

Context: ... several forward and backward passes: if you use `gradient_accumulation_steps=n`, then one update     step requires going throu...

[View in documentation](trainer_callback.py_docs.md)

### `greater_is_better`

Occurrences: 1

Context: ..._best_model         operator = np.greater if args.greater_is_better else np.less         if state.best_metric is None...

[View in documentation](trainer_callback.py_docs.md)

### `has_length`

Occurrences: 2

Context: ...iner_utils import IntervalStrategy, SaveStrategy, has_length from .training_args import TrainingArguments from...

[View in documentation](trainer_callback.py_docs.md)

### `hp_name`

Occurrences: 2

Context: ...s needed in `self`         """         if trainer.hp_name is not None and trainer._trial is not None:      ...

[View in documentation](trainer_callback.py_docs.md)

### `hp_params`

Occurrences: 2

Context: ...            from transformers.integrations import hp_params              self.trial_params = hp_params(trial)...

[View in documentation](trainer_callback.py_docs.md)

### `hyperparameter_search`

Occurrences: 1

Context: ...process of a hyper parameter search using Trainer.hyperparameter_search. This will             impact the way data will b...

[View in documentation](trainer_callback.py_docs.md)

### `init_training_references`

Occurrences: 1

Context: ...r(self, f"{step_kind}_steps", num_steps)      def init_training_references(self, trainer, max_steps, num_train_epochs, trial...

[View in documentation](trainer_callback.py_docs.md)

### `is_hyper_param_search`

Occurrences: 2

Context: ...only going to be `True` for one process).         is_hyper_param_search (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_callback.py_docs.md)

### `is_local_process_zero`

Occurrences: 6

Context: ...est model encountered so             far.         is_local_process_zero (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](trainer_callback.py_docs.md)

### `is_world_process_zero`

Occurrences: 11

Context: ...          several machines) main process.         is_world_process_zero (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](trainer_callback.py_docs.md)

### `json`

Occurrences: 3

Context: ...the training loop. """  import dataclasses import json import math from dataclasses import dataclass fro...

[View in documentation](trainer_callback.py_docs.md)

### `json_path`

Occurrences: 6

Context: ... = stateful_callbacks      def save_to_json(self, json_path: str):         """Save the content of this instan...

[View in documentation](trainer_callback.py_docs.md)

### `json_string`

Occurrences: 2

Context: ...nce in JSON format inside `json_path`."""         json_string = json.dumps(dataclasses.asdict(self), indent=2, ...

[View in documentation](trainer_callback.py_docs.md)

### `load_best_model`

Occurrences: 1

Context: ..._value):         # best_metric is set by code for load_best_model         operator = np.greater if args.greater_is_...

[View in documentation](trainer_callback.py_docs.md)

### `load_best_model_at_end`

Occurrences: 3

Context: ...llback depends on [`TrainingArguments`] argument *load_best_model_at_end* functionality to set best_metric     in [`Traine...

[View in documentation](trainer_callback.py_docs.md)

### `load_from_json`

Occurrences: 1

Context: ...   f.write(json_string)      @classmethod     def load_from_json(cls, json_path: str):         """Create an instan...

[View in documentation](trainer_callback.py_docs.md)

### `log_history`

Occurrences: 4

Context: ...as floats             to avoid overflow).         log_history (`list[dict[str, float]]`, *optional*):          ...

[View in documentation](trainer_callback.py_docs.md)

### `logging`

Occurrences: 6

Context: ..._args import TrainingArguments from .utils import logging   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](trainer_callback.py_docs.md)

### `logging_first_step`

Occurrences: 1

Context: ... # Log         if state.global_step == 1 and args.logging_first_step:             control.should_log = True         if...

[View in documentation](trainer_callback.py_docs.md)

### `logging_steps`

Occurrences: 3

Context: ... steps to do during the current training.         logging_steps (`int`, *optional*, defaults to 500):            ...

[View in documentation](trainer_callback.py_docs.md)

### `logging_strategy`

Occurrences: 2

Context: ...        control.should_log = True         if args.logging_strategy == IntervalStrategy.STEPS and state.global_step %...

[View in documentation](trainer_callback.py_docs.md)

### `lr_scheduler`

Occurrences: 7

Context: ...he optimizer used for the training steps.         lr_scheduler (`torch.optim.lr_scheduler.LambdaLR`):           ...

[View in documentation](trainer_callback.py_docs.md)

### `math`

Occurrences: 2

Context: ... loop. """  import dataclasses import json import math from dataclasses import dataclass from typing imp...

[View in documentation](trainer_callback.py_docs.md)

### `max_steps`

Occurrences: 9

Context: ...nts the number of update steps completed.         max_steps (`int`, *optional*, defaults to 0):             T...

[View in documentation](trainer_callback.py_docs.md)

### `max_str_len`

Occurrences: 9

Context: ...ss of training or evaluation.     You can modify `max_str_len` to control how long strings are truncated when l...

[View in documentation](trainer_callback.py_docs.md)

### `metric_for_best_model`

Occurrences: 6

Context: ..._stopping_patience (`int`):             Use with `metric_for_best_model` to stop training when the specified metric worse...

[View in documentation](trainer_callback.py_docs.md)

### `metric_to_check`

Occurrences: 6

Context: ...args, state, control, metrics, **kwargs):         metric_to_check = args.metric_for_best_model         if not metri...

[View in documentation](trainer_callback.py_docs.md)

### `metric_value`

Occurrences: 6

Context: ...ef check_metric_value(self, args, state, control, metric_value):         # best_metric is set by code for load_b...

[View in documentation](trainer_callback.py_docs.md)

### `num_input_tokens_seen`

Occurrences: 2

Context: ...    `auto_find_batch_size` has been used.         num_input_tokens_seen (`int`, *optional*, defaults to 0):             W...

[View in documentation](trainer_callback.py_docs.md)

### `num_steps`

Occurrences: 6

Context: ..._kind in ("logging", "eval", "save"):             num_steps = getattr(args, f"{step_kind}_steps")            ...

[View in documentation](trainer_callback.py_docs.md)

### `num_train_epochs`

Occurrences: 4

Context: ...00     train_batch_size: Optional[int] = None     num_train_epochs: int = 0     num_input_tokens_seen: int = 0     t...

[View in documentation](trainer_callback.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np from tqdm.auto import tqdm  from .trainer_u...

[View in documentation](trainer_callback.py_docs.md)

### `on_epoch_begin`

Occurrences: 3

Context: ...lled at the end of training.         """      def on_epoch_begin(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_epoch_end`

Occurrences: 4

Context: ...t the beginning of an epoch.         """      def on_epoch_end(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_evaluate`

Occurrences: 6

Context: ...          Those are only accessible in the event `on_evaluate`.         logs  (`dict[str, float]`):            ...

[View in documentation](trainer_callback.py_docs.md)

### `on_init_end`

Occurrences: 3

Context: ...:                 print(logs)     ```"""      def on_init_end(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_log`

Occurrences: 7

Context: ...          Those are only accessible in the event `on_log`.      The `control` object is the only one that ...

[View in documentation](trainer_callback.py_docs.md)

### `on_optimizer_step`

Occurrences: 3

Context: ...ul for monitoring gradients.         """      def on_optimizer_step(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_pre_optimizer_step`

Occurrences: 3

Context: ...take         several inputs.         """      def on_pre_optimizer_step(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_predict`

Occurrences: 4

Context: ...d after an evaluation phase.         """      def on_predict(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_prediction_step`

Occurrences: 4

Context: ...after logging the last logs.         """      def on_prediction_step(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_save`

Occurrences: 3

Context: ...ter a successful prediction.         """      def on_save(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_step_begin`

Occurrences: 3

Context: ...lled at the end of an epoch.         """      def on_step_begin(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_step_end`

Occurrences: 5

Context: ...uring gradient accumulation.         """      def on_step_end(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_substep_end`

Occurrences: 3

Context: ...ul for monitoring gradients.         """      def on_substep_end(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_train_begin`

Occurrences: 5

Context: ...lization of the [`Trainer`].         """      def on_train_begin(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `on_train_end`

Occurrences: 4

Context: ...t the beginning of training.         """      def on_train_end(self, args: TrainingArguments, state: TrainerStat...

[View in documentation](trainer_callback.py_docs.md)

### `pop_callback`

Occurrences: 1

Context: ...     )         self.callbacks.append(cb)      def pop_callback(self, callback):         if isinstance(callback, ...

[View in documentation](trainer_callback.py_docs.md)

### `prediction_bar`

Occurrences: 10

Context: ..."""         self.training_bar = None         self.prediction_bar = None         self.max_str_len = max_str_len    ...

[View in documentation](trainer_callback.py_docs.md)

### `processing_class`

Occurrences: 6

Context: ...e`):             The model being trained.         processing_class ([`PreTrainedTokenizer` or `BaseImageProcessor` o...

[View in documentation](trainer_callback.py_docs.md)

### `remove_callback`

Occurrences: 1

Context: ...remove(cb)                     return cb      def remove_callback(self, callback):         if isinstance(callback, ...

[View in documentation](trainer_callback.py_docs.md)

### `save_steps`

Occurrences: 5

Context: ...         Run an evaluation every X steps.         save_steps (`int`, *optional*, defaults to 500):            ...

[View in documentation](trainer_callback.py_docs.md)

### `save_strategy`

Occurrences: 3

Context: ...rue          # Save         if (             args.save_strategy == SaveStrategy.STEPS             and state.save_...

[View in documentation](trainer_callback.py_docs.md)

### `save_to_json`

Occurrences: 1

Context: ....stateful_callbacks = stateful_callbacks      def save_to_json(self, json_path: str):         """Save the conten...

[View in documentation](trainer_callback.py_docs.md)

### `shallow_logs`

Occurrences: 8

Context: ...# but avoid doing any value pickling.             shallow_logs = {}             for k, v in logs.items():       ...

[View in documentation](trainer_callback.py_docs.md)

### `should_epoch_stop`

Occurrences: 6

Context: ... to `False`. The training will just stop.         should_epoch_stop (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_callback.py_docs.md)

### `should_evaluate`

Occurrences: 9

Context: ...False` at the beginning of the next step.         should_evaluate (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_callback.py_docs.md)

### `should_log`

Occurrences: 10

Context: ...False` at the beginning of the next step.         should_log (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_callback.py_docs.md)

### `should_save`

Occurrences: 10

Context: ...alse` at the beginning of the next epoch.         should_save (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_callback.py_docs.md)

### `should_training_stop`

Occurrences: 8

Context: ...switches in the training loop.      Args:         should_training_stop (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_callback.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ... = json.dumps(dataclasses.asdict(self), indent=2, sort_keys=True) + "\n"         with open(json_path, "w", en...

[View in documentation](trainer_callback.py_docs.md)

### `state`

Occurrences: 109

Context: ... """     A class containing the [`Trainer`] inner state that will be saved along the model and optimizer ...

[View in documentation](trainer_callback.py_docs.md)

### `stateful_callbacks`

Occurrences: 15

Context: ...e way data will be logged in TensorBoard.         stateful_callbacks (`list[StatefulTrainerCallback]`, *optional*):   ...

[View in documentation](trainer_callback.py_docs.md)

### `step_kind`

Occurrences: 3

Context: ...roportion         or not.         """         for step_kind in ("logging", "eval", "save"):             num_s...

[View in documentation](trainer_callback.py_docs.md)

### `that`

Occurrences: 19

Context: ...   A class containing the [`Trainer`] inner state that will be saved along the model and optimizer when ...

[View in documentation](trainer_callback.py_docs.md)

### `total_flos`

Occurrences: 5

Context: ...            number of prediction tokens).         total_flos (`float`, *optional*, defaults to 0):            ...

[View in documentation](trainer_callback.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...g import Optional, Union  import numpy as np from tqdm.auto import tqdm  from .trainer_utils import Inte...

[View in documentation](trainer_callback.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...g import Optional, Union  import numpy as np from tqdm.auto import tqdm  from .trainer_utils import IntervalS...

[View in documentation](trainer_callback.py_docs.md)

### `train_batch_size`

Occurrences: 2

Context: ...   Save checkpoint every X updates steps.         train_batch_size (`int`, *optional*):             The batch size f...

[View in documentation](trainer_callback.py_docs.md)

### `train_dataloader`

Occurrences: 4

Context: ...duler used for setting the learning rate.         train_dataloader (`torch.utils.data.DataLoader`, *optional*):     ...

[View in documentation](trainer_callback.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...ort numpy as np from tqdm.auto import tqdm  from .trainer_utils import IntervalStrategy, SaveStrategy, has_length...

[View in documentation](trainer_callback.py_docs.md)

### `training_args`

Occurrences: 1

Context: ... IntervalStrategy, SaveStrategy, has_length from .training_args import TrainingArguments from .utils import loggi...

[View in documentation](trainer_callback.py_docs.md)

### `training_bar`

Occurrences: 8

Context: ...runcated with a message.         """         self.training_bar = None         self.prediction_bar = None        ...

[View in documentation](trainer_callback.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...ne         if trial is not None:             from transformers.integrations import hp_params              self.trial_params =...

[View in documentation](trainer_callback.py_docs.md)

### `trial_name`

Occurrences: 2

Context: ... True     is_hyper_param_search: bool = False     trial_name: Optional[str] = None     trial_params: Optional[...

[View in documentation](trainer_callback.py_docs.md)

### `trial_params`

Occurrences: 3

Context: ... = False     trial_name: Optional[str] = None     trial_params: Optional[dict[str, Union[str, float, int, bool]]...

[View in documentation](trainer_callback.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import numpy as np from t...

[View in documentation](trainer_callback.py_docs.md)

### `used`

Occurrences: 9

Context: ... when             `auto_find_batch_size` has been used.         num_input_tokens_seen (`int`, *optional*...

[View in documentation](trainer_callback.py_docs.md)

