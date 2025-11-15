# Keywords: notebook.py

**File**: `src/transformers/utils/notebook.py`
**Keywords extracted**: 66

---

## Keyword Index

### `IPython.display`

Occurrences: 1

Context: ...e import time from typing import Optional  import IPython.display as disp  from ..trainer_callback import TrainerCa...

[View in documentation](notebook.py_docs.md)

### `IntervalStrategy`

Occurrences: 4

Context: ...mport TrainerCallback from ..trainer_utils import IntervalStrategy, has_length   def format_time(t):     "Format `t`...

[View in documentation](notebook.py_docs.md)

### `NotebookProgressBar`

Occurrences: 6

Context: ...tbody>\n</table><p>"     return html_code   class NotebookProgressBar:     """     A progress par for display in a note...

[View in documentation](notebook.py_docs.md)

### `NotebookProgressCallback`

Occurrences: 1

Context: ...f.child_bar = None         self.display()   class NotebookProgressCallback(TrainerCallback):     """     A [`TrainerCallback...

[View in documentation](notebook.py_docs.md)

### `NotebookTrainingTracker`

Occurrences: 6

Context: ...ke the bar disappear.         parent ([`~notebook.NotebookTrainingTracker`], *optional*):             A parent object (like...

[View in documentation](notebook.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...mport os import re import time from typing import Optional  import IPython.display as disp  from ..trainer_c...

[View in documentation](notebook.py_docs.md)

### `TrainerCallback`

Occurrences: 3

Context: ...n.display as disp  from ..trainer_callback import TrainerCallback from ..trainer_utils import IntervalStrategy, has...

[View in documentation](notebook.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..."      warmup = 5     update_every = 0.2      def __init__(         self,         total: int,         prefix...

[View in documentation](notebook.py_docs.md)

### `add_child`

Occurrences: 2

Context: ...ble.append([values[c] for c in columns])      def add_child(self, total, prefix=None, width=300):         """...

[View in documentation](notebook.py_docs.md)

### `average_time_per_item`

Occurrences: 9

Context: ...if value > self.start_value:                 self.average_time_per_item = self.elapsed_time / (value - self.start_value) ...

[View in documentation](notebook.py_docs.md)

### `child_bar`

Occurrences: 6

Context: ...mn_names is None else [column_names]         self.child_bar = None      def display(self):         self.html_...

[View in documentation](notebook.py_docs.md)

### `close`

Occurrences: 4

Context: ...            [`~utils.notebook.NotebookProgressBar.close`] method to make the bar disappear.         paren...

[View in documentation](notebook.py_docs.md)

### `column_names`

Occurrences: 7

Context: ...eps (`int`): The number of steps during training. column_names (`list[str]`, *optional*):             The list o...

[View in documentation](notebook.py_docs.md)

### `current_time`

Occurrences: 3

Context: ...                self.first_calls -= 1             current_time = time.time()             self.elapsed_time = cur...

[View in documentation](notebook.py_docs.md)

### `display`

Occurrences: 14

Context: ... time from typing import Optional  import IPython.display as disp  from ..trainer_callback import TrainerCa...

[View in documentation](notebook.py_docs.md)

### `display_id`

Occurrences: 2

Context: ....output = disp.display(disp.HTML(self.html_code), display_id=True)         else:             self.output.updat...

[View in documentation](notebook.py_docs.md)

### `elapsed_time`

Occurrences: 6

Context: ..._value = self.last_value = value             self.elapsed_time = self.predicted_remaining = None             sel...

[View in documentation](notebook.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...ef on_prediction_step(self, args, state, control, eval_dataloader=None, **kwargs):         if not has_length(eval_d...

[View in documentation](notebook.py_docs.md)

### `eval_strategy`

Occurrences: 3

Context: ...rgs):         self.first_column = "Epoch" if args.eval_strategy == IntervalStrategy.EPOCH else "Step"         sel...

[View in documentation](notebook.py_docs.md)

### `first_calls`

Occurrences: 4

Context: ... self.predicted_remaining = None             self.first_calls = self.warmup             self.wait_for = 1      ...

[View in documentation](notebook.py_docs.md)

### `first_column`

Occurrences: 5

Context: ...ast_values = self.inner_table[-1]                 first_column = self.inner_table[0][0]                 if last_...

[View in documentation](notebook.py_docs.md)

### `force_update`

Occurrences: 6

Context: ...ng html rending      def update(self, value: int, force_update: bool = False, comment: str | None = None):      ...

[View in documentation](notebook.py_docs.md)

### `format_time`

Occurrences: 4

Context: ...r_utils import IntervalStrategy, has_length   def format_time(t):     "Format `t` (in seconds) to (h):mm:ss"   ...

[View in documentation](notebook.py_docs.md)

### `global_step`

Occurrences: 4

Context: ...  self.training_tracker.update(             state.global_step + 1,             comment=f"Epoch {epoch}/{state.n...

[View in documentation](notebook.py_docs.md)

### `has_length`

Occurrences: 2

Context: ...ack from ..trainer_utils import IntervalStrategy, has_length   def format_time(t):     "Format `t` (in seconds...

[View in documentation](notebook.py_docs.md)

### `html_code`

Occurrences: 18

Context: ... "Put the texts in `items` in an HTML table."     html_code = """<table border="1" class="dataframe">\n"""   ...

[View in documentation](notebook.py_docs.md)

### `html_progress_bar`

Occurrences: 3

Context: ...:{s:02d}" if h != 0 else f"{m:02d}:{s:02d}"   def html_progress_bar(value, total, prefix, label, width=300):     # do...

[View in documentation](notebook.py_docs.md)

### `inner_table`

Occurrences: 13

Context: ...         super().__init__(num_steps)         self.inner_table = None if column_names is None else [column_names...

[View in documentation](notebook.py_docs.md)

### `last_log`

Occurrences: 1

Context: ...Step"         self.training_loss = 0         self.last_log = 0         column_names = [self.first_column] + ...

[View in documentation](notebook.py_docs.md)

### `last_time`

Occurrences: 2

Context: ...value is None:             self.start_time = self.last_time = time.time()             self.start_value = self...

[View in documentation](notebook.py_docs.md)

### `last_value`

Occurrences: 6

Context: ... = parent         self.width = width         self.last_value = None         self.comment = None         self.o...

[View in documentation](notebook.py_docs.md)

### `last_values`

Occurrences: 3

Context: ...    if len(self.inner_table) > 1:                 last_values = self.inner_table[-1]                 first_colu...

[View in documentation](notebook.py_docs.md)

### `log_history`

Occurrences: 1

Context: ...: "No log"}             for log in reversed(state.log_history):                 if "loss" in log:              ...

[View in documentation](notebook.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ....training_tracker = NotebookTrainingTracker(state.max_steps, column_names)      def on_step_end(self, args, s...

[View in documentation](notebook.py_docs.md)

### `metric_key_prefix`

Occurrences: 5

Context: ...   values["Step"] = state.global_step             metric_key_prefix = "eval"             for k in metrics:           ...

[View in documentation](notebook.py_docs.md)

### `new_values`

Occurrences: 4

Context: ...           # update last line                     new_values = values                     for c in columns:   ...

[View in documentation](notebook.py_docs.md)

### `num_steps`

Occurrences: 3

Context: ... nice table reporting metrics.      Args:         num_steps (`int`): The number of steps during training. col...

[View in documentation](notebook.py_docs.md)

### `num_train_epochs`

Occurrences: 2

Context: ...p + 1,             comment=f"Epoch {epoch}/{state.num_train_epochs}",             force_update=self._force_next_upda...

[View in documentation](notebook.py_docs.md)

### `on_evaluate`

Occurrences: 1

Context: ...self.training_tracker.write_line(values)      def on_evaluate(self, args, state, control, metrics=None, **kwarg...

[View in documentation](notebook.py_docs.md)

### `on_log`

Occurrences: 1

Context: ...ose()         self.prediction_bar = None      def on_log(self, args, state, control, logs=None, **kwargs):...

[View in documentation](notebook.py_docs.md)

### `on_predict`

Occurrences: 1

Context: ...ar.update(self.prediction_bar.value + 1)      def on_predict(self, args, state, control, **kwargs):         if...

[View in documentation](notebook.py_docs.md)

### `on_prediction_step`

Occurrences: 1

Context: ...         self._force_next_update = False      def on_prediction_step(self, args, state, control, eval_dataloader=None,...

[View in documentation](notebook.py_docs.md)

### `on_step_end`

Occurrences: 1

Context: ...ngTracker(state.max_steps, column_names)      def on_step_end(self, args, state, control, **kwargs):         ep...

[View in documentation](notebook.py_docs.md)

### `on_train_begin`

Occurrences: 1

Context: ...         self._force_next_update = False      def on_train_begin(self, args, state, control, **kwargs):         se...

[View in documentation](notebook.py_docs.md)

### `on_train_end`

Occurrences: 1

Context: ...          self._force_next_update = True      def on_train_end(self, args, state, control, **kwargs):         se...

[View in documentation](notebook.py_docs.md)

### `predicted_remaining`

Occurrences: 5

Context: ...alue = value             self.elapsed_time = self.predicted_remaining = None             self.first_calls = self.warmup...

[View in documentation](notebook.py_docs.md)

### `prediction_bar`

Occurrences: 11

Context: ...        self.training_tracker = None         self.prediction_bar = None         self._force_next_update = False   ...

[View in documentation](notebook.py_docs.md)

### `remove_child`

Occurrences: 2

Context: ...dth=width)         return self.child_bar      def remove_child(self):         """         Closes the child progr...

[View in documentation](notebook.py_docs.md)

### `spaced_value`

Occurrences: 4

Context: ...ef update_bar(self, value, comment=None):         spaced_value = " " * (len(str(self.total)) - len(str(value))) ...

[View in documentation](notebook.py_docs.md)

### `start_time`

Occurrences: 2

Context: ...     if self.last_value is None:             self.start_time = self.last_time = time.time()             self.s...

[View in documentation](notebook.py_docs.md)

### `start_value`

Occurrences: 4

Context: ...e = self.last_time = time.time()             self.start_value = self.last_value = value             self.elapse...

[View in documentation](notebook.py_docs.md)

### `text_to_html_table`

Occurrences: 2

Context: .../progress>       {label}     </div>     """   def text_to_html_table(items):     "Put the texts in `items` in an HTML ...

[View in documentation](notebook.py_docs.md)

### `time`

Occurrences: 12

Context: ...ns under the License.  import os import re import time from typing import Optional  import IPython.displ...

[View in documentation](notebook.py_docs.md)

### `total_flos`

Occurrences: 1

Context: ...b(r"\_loss$", "", k)             _ = metrics.pop("total_flos", None)             _ = metrics.pop("epoch", None...

[View in documentation](notebook.py_docs.md)

### `trainer_callback`

Occurrences: 1

Context: ... Optional  import IPython.display as disp  from ..trainer_callback import TrainerCallback from ..trainer_utils impor...

[View in documentation](notebook.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ... ..trainer_callback import TrainerCallback from ..trainer_utils import IntervalStrategy, has_length   def format_...

[View in documentation](notebook.py_docs.md)

### `training_loss`

Occurrences: 1

Context: ...= IntervalStrategy.EPOCH else "Step"         self.training_loss = 0         self.last_log = 0         column_name...

[View in documentation](notebook.py_docs.md)

### `training_tracker`

Occurrences: 11

Context: ...ab.     """      def __init__(self):         self.training_tracker = None         self.prediction_bar = None        ...

[View in documentation](notebook.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License.  import os import re import time from typing import Optional  import IPython.display as disp  ...

[View in documentation](notebook.py_docs.md)

### `update`

Occurrences: 17

Context: ...e next value           for which it will call the update.      Args:         total (`int`):             Th...

[View in documentation](notebook.py_docs.md)

### `update_bar`

Occurrences: 3

Context: ...up             self.wait_for = 1             self.update_bar(value)         elif value <= self.last_value and ...

[View in documentation](notebook.py_docs.md)

### `update_every`

Occurrences: 7

Context: ...iterations to do at the beginning while ignoring `update_every`.         - **update_every** (`float`) -- Since c...

[View in documentation](notebook.py_docs.md)

### `wait_for`

Occurrences: 4

Context: ...  self.first_calls = self.warmup             self.wait_for = 1             self.update_bar(value)         el...

[View in documentation](notebook.py_docs.md)

### `write_line`

Occurrences: 4

Context: ...        [`~utils.notebook.NotebookTrainingTracker.write_line`] if not set).     """      def __init__(self, nu...

[View in documentation](notebook.py_docs.md)

