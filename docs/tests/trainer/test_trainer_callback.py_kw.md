# Keywords: test_trainer_callback.py

**File**: `tests/trainer/test_trainer_callback.py`
**Keywords extracted**: 106

---

## Keyword Index

### `DEFAULT_CALLBACKS`

Occurrences: 4

Context: ...available():     from transformers.trainer import DEFAULT_CALLBACKS, TRAINER_STATE_NAME      from .test_trainer impor...

[View in documentation](test_trainer_callback.py_docs.md)

### `DefaultFlowCallback`

Occurrences: 9

Context: ...mock import patch  from transformers import (     DefaultFlowCallback,     EarlyStoppingCallback,     IntervalStrategy,...

[View in documentation](test_trainer_callback.py_docs.md)

### `EarlyStoppingCallback`

Occurrences: 9

Context: ...ransformers import (     DefaultFlowCallback,     EarlyStoppingCallback,     IntervalStrategy,     PrinterCallback,     P...

[View in documentation](test_trainer_callback.py_docs.md)

### `ExportableState`

Occurrences: 2

Context: ...e_torch from transformers.trainer_callback import ExportableState   if is_torch_available():     from transformers....

[View in documentation](test_trainer_callback.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_trainer_callback.py_docs.md)

### `IntervalStrategy`

Occurrences: 3

Context: ...faultFlowCallback,     EarlyStoppingCallback,     IntervalStrategy,     PrinterCallback,     ProgressCallback,     T...

[View in documentation](test_trainer_callback.py_docs.md)

### `MyTestExportableCallback`

Occurrences: 6

Context: ...ionModelConfig, RegressionPreTrainedModel   class MyTestExportableCallback(TrainerCallback, ExportableState):     def __init...

[View in documentation](test_trainer_callback.py_docs.md)

### `MyTestTrainerCallback`

Occurrences: 15

Context: ...f.my_test_state,             },         }   class MyTestTrainerCallback(TrainerCallback):     "A callback that registers ...

[View in documentation](test_trainer_callback.py_docs.md)

### `OnEndCallback`

Occurrences: 2

Context: ...egy(self):         times_saved = 0          class OnEndCallback(TrainerCallback):             def on_step_end(sel...

[View in documentation](test_trainer_callback.py_docs.md)

### `PrinterCallback`

Occurrences: 3

Context: ... EarlyStoppingCallback,     IntervalStrategy,     PrinterCallback,     ProgressCallback,     Trainer,     TrainerCa...

[View in documentation](test_trainer_callback.py_docs.md)

### `ProgressCallback`

Occurrences: 4

Context: ...k,     IntervalStrategy,     PrinterCallback,     ProgressCallback,     Trainer,     TrainerCallback,     TrainerSta...

[View in documentation](test_trainer_callback.py_docs.md)

### `RegressionDataset`

Occurrences: 3

Context: ...TRAINER_STATE_NAME      from .test_trainer import RegressionDataset, RegressionModelConfig, RegressionPreTrainedModel...

[View in documentation](test_trainer_callback.py_docs.md)

### `RegressionModelConfig`

Occurrences: 2

Context: ...     from .test_trainer import RegressionDataset, RegressionModelConfig, RegressionPreTrainedModel   class MyTestExportab...

[View in documentation](test_trainer_callback.py_docs.md)

### `RegressionPreTrainedModel`

Occurrences: 2

Context: ... import RegressionDataset, RegressionModelConfig, RegressionPreTrainedModel   class MyTestExportableCallback(TrainerCallback,...

[View in documentation](test_trainer_callback.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...@require_torch class TrainerCallbackTest(unittest.TestCase):     def setUp(self):         self.output_dir = ...

[View in documentation](test_trainer_callback.py_docs.md)

### `TrainerCallback`

Occurrences: 4

Context: ...rCallback,     ProgressCallback,     Trainer,     TrainerCallback,     TrainerState,     TrainingArguments,     is_...

[View in documentation](test_trainer_callback.py_docs.md)

### `TrainerCallbackTest`

Occurrences: 1

Context: ...pend("on_prediction_step")   @require_torch class TrainerCallbackTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_trainer_callback.py_docs.md)

### `TrainerState`

Occurrences: 4

Context: ...ssCallback,     Trainer,     TrainerCallback,     TrainerState,     TrainingArguments,     is_torch_available, )...

[View in documentation](test_trainer_callback.py_docs.md)

### `TrainingArguments`

Occurrences: 6

Context: ...ainer,     TrainerCallback,     TrainerState,     TrainingArguments,     is_torch_available, ) from transformers.test...

[View in documentation](test_trainer_callback.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...  warnings.simplefilter(action="ignore", category=UserWarning)              trainer = self.get_trainer(callback...

[View in documentation](test_trainer_callback.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...llback(TrainerCallback, ExportableState):     def __init__(self, my_test_state="test"):         self.my_test...

[View in documentation](test_trainer_callback.py_docs.md)

### `add_callback`

Occurrences: 2

Context: ...r.callbacks, expected_callbacks)          trainer.add_callback(DefaultFlowCallback)         expected_callbacks.i...

[View in documentation](test_trainer_callback.py_docs.md)

### `call_args`

Occurrences: 2

Context: ...   assert str(MyTestTrainerCallback) in warn_mock.call_args[0][0]      def test_stateful_callbacks(self):    ...

[View in documentation](test_trainer_callback.py_docs.md)

### `callback_handler`

Occurrences: 20

Context: ...ck]         self.check_callbacks_equality(trainer.callback_handler.callbacks, expected_callbacks)          # Callbac...

[View in documentation](test_trainer_callback.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...vant to what's being tested         with warnings.catch_warnings():             warnings.simplefilter(action="igno...

[View in documentation](test_trainer_callback.py_docs.md)

### `check_callbacks_equality`

Occurrences: 10

Context: ...          callbacks=callbacks,         )      def check_callbacks_equality(self, cbs1, cbs2):         self.assertEqual(len(c...

[View in documentation](test_trainer_callback.py_docs.md)

### `disable_tqdm`

Occurrences: 6

Context: ..., b=0, train_len=64, eval_len=64, callbacks=None, disable_tqdm=False, **kwargs):         # disable_tqdm in Train...

[View in documentation](test_trainer_callback.py_docs.md)

### `early_stopping`

Occurrences: 3

Context: ...  ]         assert len(cbs) == 2         my_test, early_stopping = cbs         assert early_stopping.early_stoppin...

[View in documentation](test_trainer_callback.py_docs.md)

### `early_stopping_patience`

Occurrences: 4

Context: ...h non-defaults         cb = EarlyStoppingCallback(early_stopping_patience=5, early_stopping_threshold=0.2)         trainer ...

[View in documentation](test_trainer_callback.py_docs.md)

### `early_stopping_threshold`

Occurrences: 4

Context: ... EarlyStoppingCallback(early_stopping_patience=5, early_stopping_threshold=0.2)         trainer = self.get_trainer(         ...

[View in documentation](test_trainer_callback.py_docs.md)

### `eval_dataset`

Occurrences: 3

Context: ...set = RegressionDataset(length=train_len)         eval_dataset = RegressionDataset(length=eval_len)         conf...

[View in documentation](test_trainer_callback.py_docs.md)

### `eval_len`

Occurrences: 2

Context: ...    def get_trainer(self, a=0, b=0, train_len=64, eval_len=64, callbacks=None, disable_tqdm=False, **kwargs)...

[View in documentation](test_trainer_callback.py_docs.md)

### `eval_steps`

Occurrences: 11

Context: ...== IntervalStrategy.STEPS and step % trainer.args.eval_steps == 0:                     expected_events += eval...

[View in documentation](test_trainer_callback.py_docs.md)

### `eval_strategy`

Occurrences: 13

Context: ....append("on_log")                 if trainer.args.eval_strategy == IntervalStrategy.STEPS and step % trainer.args...

[View in documentation](test_trainer_callback.py_docs.md)

### `evaluation_events`

Occurrences: 3

Context: ..._len = len(trainer.get_eval_dataloader())         evaluation_events = ["on_prediction_step"] * len(trainer.get_eval_d...

[View in documentation](test_trainer_callback.py_docs.md)

### `expected_callbacks`

Occurrences: 17

Context: ...lf):         trainer = self.get_trainer()         expected_callbacks = DEFAULT_CALLBACKS.copy() + [ProgressCallback]  ...

[View in documentation](test_trainer_callback.py_docs.md)

### `expected_events`

Occurrences: 10

Context: ...  def get_expected_events(self, trainer):         expected_events = ["on_init_end", "on_train_begin"]         step ...

[View in documentation](test_trainer_callback.py_docs.md)

### `get_eval_dataloader`

Occurrences: 2

Context: ...      step = 0         train_dl_len = len(trainer.get_eval_dataloader())         evaluation_events = ["on_prediction_st...

[View in documentation](test_trainer_callback.py_docs.md)

### `get_expected_events`

Occurrences: 7

Context: ...              self.assertEqual(cb1, cb2)      def get_expected_events(self, trainer):         expected_events = ["on_in...

[View in documentation](test_trainer_callback.py_docs.md)

### `get_trainer`

Occurrences: 26

Context: ...:         shutil.rmtree(self.output_dir)      def get_trainer(self, a=0, b=0, train_len=64, eval_len=64, callba...

[View in documentation](test_trainer_callback.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ack,     TrainerState,     TrainingArguments,     is_torch_available, ) from transformers.testing_utils import require...

[View in documentation](test_trainer_callback.py_docs.md)

### `load_best_model_at_end`

Occurrences: 7

Context: ..._trainer(             callbacks=[cb],             load_best_model_at_end=True,             save_strategy="steps",         ...

[View in documentation](test_trainer_callback.py_docs.md)

### `load_from_json`

Occurrences: 1

Context: ...eckpoint-2")         trainer.state = TrainerState.load_from_json(os.path.join(checkpoint, TRAINER_STATE_NAME))    ...

[View in documentation](test_trainer_callback.py_docs.md)

### `logging_steps`

Occurrences: 3

Context: ...step_end"]                 if step % trainer.args.logging_steps == 0:                     expected_events.append(...

[View in documentation](test_trainer_callback.py_docs.md)

### `max_steps`

Occurrences: 12

Context: ...ner.args.save_steps == 0 or step == trainer.state.max_steps:                     expected_events.append("on_s...

[View in documentation](test_trainer_callback.py_docs.md)

### `my_test`

Occurrences: 2

Context: ...))         ]         assert len(cbs) == 2         my_test, early_stopping = cbs         assert early_stoppi...

[View in documentation](test_trainer_callback.py_docs.md)

### `my_test_state`

Occurrences: 12

Context: ...allback, ExportableState):     def __init__(self, my_test_state="test"):         self.my_test_state = my_test_sta...

[View in documentation](test_trainer_callback.py_docs.md)

### `name`

Occurrences: 1

Context: ...()          # We can add, pop, or remove by class name         trainer.remove_callback(DefaultFlowCallba...

[View in documentation](test_trainer_callback.py_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...n_evaluate"]         for _ in range(trainer.state.num_train_epochs):             expected_events.append("on_epoch_be...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_epoch_begin`

Occurrences: 3

Context: ...      self.events.append("on_train_end")      def on_epoch_begin(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_epoch_end`

Occurrences: 4

Context: ...    self.events.append("on_epoch_begin")      def on_epoch_end(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_evaluate`

Occurrences: 3

Context: ...       self.events.append("on_step_end")      def on_evaluate(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_init_end`

Occurrences: 3

Context: ...      self.my_test_state = my_test_state      def on_init_end(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_log`

Occurrences: 5

Context: ...):         self.events.append("on_save")      def on_log(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_optimizer_step`

Occurrences: 3

Context: ...f.events.append("on_pre_optimizer_step")      def on_optimizer_step(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_pre_optimizer_step`

Occurrences: 3

Context: ...     self.events.append("on_step_begin")      def on_pre_optimizer_step(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_predict`

Occurrences: 2

Context: ...       self.events.append("on_evaluate")      def on_predict(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_prediction_step`

Occurrences: 3

Context: ...s):         self.events.append("on_log")      def on_prediction_step(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_save`

Occurrences: 3

Context: ...        self.events.append("on_predict")      def on_save(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_step_begin`

Occurrences: 3

Context: ...      self.events.append("on_epoch_end")      def on_step_begin(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_step_end`

Occurrences: 4

Context: ... self.events.append("on_optimizer_step")      def on_step_end(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_train_begin`

Occurrences: 3

Context: ...       self.events.append("on_init_end")      def on_train_begin(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `on_train_end`

Occurrences: 3

Context: ...    self.events.append("on_train_begin")      def on_train_end(self, args, state, control, **kwargs):         se...

[View in documentation](test_trainer_callback.py_docs.md)

### `output_dir`

Occurrences: 8

Context: ...test.TestCase):     def setUp(self):         self.output_dir = tempfile.mkdtemp()      def tearDown(self):    ...

[View in documentation](test_trainer_callback.py_docs.md)

### `patch`

Occurrences: 3

Context: ...empfile import unittest from unittest.mock import patch  from transformers import (     DefaultFlowCallba...

[View in documentation](test_trainer_callback.py_docs.md)

### `pop_callback`

Occurrences: 2

Context: ...trainer = self.get_trainer()         cb = trainer.pop_callback(DefaultFlowCallback)         self.assertEqual(cb....

[View in documentation](test_trainer_callback.py_docs.md)

### `remove_callback`

Occurrences: 2

Context: ...add, pop, or remove by class name         trainer.remove_callback(DefaultFlowCallback)         expected_callbacks.r...

[View in documentation](test_trainer_callback.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...ments(self.output_dir, disable_tqdm=disable_tqdm, report_to=[], **kwargs)         return Trainer(            ...

[View in documentation](test_trainer_callback.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ailable, ) from transformers.testing_utils import require_torch from transformers.trainer_callback import Exporta...

[View in documentation](test_trainer_callback.py_docs.md)

### `restore_callback_states_from_checkpoint`

Occurrences: 5

Context: ...val_steps=2,             max_steps=2,             restore_callback_states_from_checkpoint=True,         )         # Load it back in and ver...

[View in documentation](test_trainer_callback.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 4

Context: ...output_dir, "checkpoint-2")         trainer.train(resume_from_checkpoint=checkpoint)         cb = [             callback f...

[View in documentation](test_trainer_callback.py_docs.md)

### `save_steps`

Occurrences: 12

Context: ...nts.copy()                 if step % trainer.args.save_steps == 0 or step == trainer.state.max_steps:         ...

[View in documentation](test_trainer_callback.py_docs.md)

### `save_strategy`

Occurrences: 10

Context: ...         load_best_model_at_end=True,             save_strategy="steps",             eval_strategy="steps",      ...

[View in documentation](test_trainer_callback.py_docs.md)

### `scatter_gather`

Occurrences: 1

Context: ...   import warnings          # XXX: for now ignore scatter_gather warnings in this test since it's not relevant to ...

[View in documentation](test_trainer_callback.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s TrainerCallbackTest(unittest.TestCase):     def setUp(self):         self.output_dir = tempfile.mkdtemp...

[View in documentation](test_trainer_callback.py_docs.md)

### `should_save`

Occurrences: 2

Context: ...  nonlocal times_saved                 if control.should_save:                     times_saved += 1            ...

[View in documentation](test_trainer_callback.py_docs.md)

### `should_training_stop`

Occurrences: 1

Context: ...d_callback_state()         assert trainer.control.should_training_stop      def test_no_duplicate_save_on_epoch_save_str...

[View in documentation](test_trainer_callback.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...limitations under the License.   import os import shutil import tempfile import unittest from unittest.moc...

[View in documentation](test_trainer_callback.py_docs.md)

### `state`

Occurrences: 20

Context: ...      self.my_test_state = my_test_state      def state(self):         return {             "args": {    ...

[View in documentation](test_trainer_callback.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...    self.output_dir = tempfile.mkdtemp()      def tearDown(self):         shutil.rmtree(self.output_dir)    ...

[View in documentation](test_trainer_callback.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...der the License.   import os import shutil import tempfile import unittest from unittest.mock import patch  ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_add_remove_callback`

Occurrences: 1

Context: ...k_handler.callbacks, expected_callbacks)      def test_add_remove_callback(self):         expected_callbacks = DEFAULT_CALLB...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_event_flow`

Occurrences: 1

Context: ...k_handler.callbacks, expected_callbacks)      def test_event_flow(self):         import warnings          # XXX: fo...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_init_callback`

Occurrences: 1

Context: ...ain_end"]         return expected_events      def test_init_callback(self):         trainer = self.get_trainer()      ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_missing_stateful_callback`

Occurrences: 1

Context: ... assert cbs[1].my_test_state == "second"      def test_missing_stateful_callback(self):         cb = EarlyStoppingCallback()      ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_no_duplicate_save_on_epoch_save_strategy`

Occurrences: 1

Context: ...ert trainer.control.should_training_stop      def test_no_duplicate_save_on_epoch_save_strategy(self):         times_saved = 0          class OnE...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_stateful_callbacks`

Occurrences: 1

Context: ...erCallback) in warn_mock.call_args[0][0]      def test_stateful_callbacks(self):         # Use something with non-defaults ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_stateful_control`

Occurrences: 1

Context: ...ngCallback" in warn_mock.call_args[0][0]      def test_stateful_control(self):         trainer = self.get_trainer(       ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_stateful_duplicate_callbacks`

Occurrences: 1

Context: ...  assert my_test.my_test_state == "test"      def test_stateful_duplicate_callbacks(self):         # Use something with non-defaults ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_stateful_mixed_callbacks`

Occurrences: 1

Context: ...ssert cb.early_stopping_threshold == 0.2      def test_stateful_mixed_callbacks(self):         # Use two callbacks, one stateful ...

[View in documentation](test_trainer_callback.py_docs.md)

### `test_trainer`

Occurrences: 1

Context: ... DEFAULT_CALLBACKS, TRAINER_STATE_NAME      from .test_trainer import RegressionDataset, RegressionModelConfig, ...

[View in documentation](test_trainer_callback.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ents,     is_torch_available, ) from transformers.testing_utils import require_torch from transformers.trainer_ca...

[View in documentation](test_trainer_callback.py_docs.md)

### `times_saved`

Occurrences: 6

Context: ...licate_save_on_epoch_save_strategy(self):         times_saved = 0          class OnEndCallback(TrainerCallback)...

[View in documentation](test_trainer_callback.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...e the tests later on depend on its value.         train_dataset = RegressionDataset(length=train_len)         eva...

[View in documentation](test_trainer_callback.py_docs.md)

### `train_dl_len`

Occurrences: 2

Context: ..._end", "on_train_begin"]         step = 0         train_dl_len = len(trainer.get_eval_dataloader())         eval...

[View in documentation](test_trainer_callback.py_docs.md)

### `train_len`

Occurrences: 2

Context: ....output_dir)      def get_trainer(self, a=0, b=0, train_len=64, eval_len=64, callbacks=None, disable_tqdm=Fal...

[View in documentation](test_trainer_callback.py_docs.md)

### `trainer_callback`

Occurrences: 2

Context: ...ting_utils import require_torch from transformers.trainer_callback import ExportableState   if is_torch_available():...

[View in documentation](test_trainer_callback.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...rt unittest from unittest.mock import patch  from transformers import (     DefaultFlowCallback,     EarlyStoppi...

[View in documentation](test_trainer_callback.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...TrainingArguments,     is_torch_available, ) from transformers.testing_utils import require_torch from transformers.trainer_ca...

[View in documentation](test_trainer_callback.py_docs.md)

### `transformers.trainer`

Occurrences: 2

Context: ...portableState   if is_torch_available():     from transformers.trainer import DEFAULT_CALLBACKS, TRAINER_STATE_NAME     ...

[View in documentation](test_trainer_callback.py_docs.md)

### `transformers.trainer_callback`

Occurrences: 2

Context: ...nsformers.testing_utils import require_torch from transformers.trainer_callback import ExportableState   if is_torch_available():...

[View in documentation](test_trainer_callback.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...   import os import shutil import tempfile import unittest from unittest.mock import patch  from transformer...

[View in documentation](test_trainer_callback.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from unittest.mock import patch  from transformers import (     Defa...

[View in documentation](test_trainer_callback.py_docs.md)

### `warn_mock`

Occurrences: 4

Context: ...transformers.trainer_callback.logger.warning") as warn_mock:                 trainer = self.get_trainer(     ...

[View in documentation](test_trainer_callback.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...s)      def test_event_flow(self):         import warnings          # XXX: for now ignore scatter_gather war...

[View in documentation](test_trainer_callback.py_docs.md)

