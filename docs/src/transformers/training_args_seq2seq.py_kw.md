# Keywords: training_args_seq2seq.py

**File**: `src/transformers/training_args_seq2seq.py`
**Keywords extracted**: 29

---

## Keyword Index

### `GenerationConfig`

Occurrences: 9

Context: ...nion  from .generation.configuration_utils import GenerationConfig from .training_args import TrainingArguments from...

[View in documentation](training_args_seq2seq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](training_args_seq2seq.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...field from pathlib import Path from typing import Optional, Union  from .generation.configuration_utils impo...

[View in documentation](training_args_seq2seq.py_docs.md)

### `Path`

Occurrences: 3

Context: ...asses import dataclass, field from pathlib import Path from typing import Optional, Union  from .generat...

[View in documentation](training_args_seq2seq.py_docs.md)

### `Seq2SeqTrainingArguments`

Occurrences: 1

Context: ...start_docstrings(TrainingArguments.__doc__) class Seq2SeqTrainingArguments(TrainingArguments):     """     Args:         pre...

[View in documentation](training_args_seq2seq.py_docs.md)

### `SortishSampler`

Occurrences: 1

Context: ...(default=False, metadata={"help": "Whether to use SortishSampler or not."})     predict_with_generate: bool = fiel...

[View in documentation](training_args_seq2seq.py_docs.md)

### `TrainingArguments`

Occurrences: 3

Context: ...mport GenerationConfig from .training_args import TrainingArguments from .utils import add_start_docstrings   logger ...

[View in documentation](training_args_seq2seq.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ..._args import TrainingArguments from .utils import add_start_docstrings   logger = logging.getLogger(__name__)   @datacla...

[View in documentation](training_args_seq2seq.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...m typing import Optional, Union  from .generation.configuration_utils import GenerationConfig from .training_args impor...

[View in documentation](training_args_seq2seq.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ... License.  import logging from dataclasses import dataclass, field from pathlib import Path from typing impor...

[View in documentation](training_args_seq2seq.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mitations under the License.  import logging from dataclasses import dataclass, field from pathlib import Path ...

[View in documentation](training_args_seq2seq.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...load a [`~generation.GenerationConfig`] from the `from_pretrained` method. This can be either:              - a str...

[View in documentation](training_args_seq2seq.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ..._beams` value of the model configuration.         generation_config (`str` or `Path` or [`~generation.GenerationConfi...

[View in documentation](training_args_seq2seq.py_docs.md)

### `generation_max_length`

Occurrences: 2

Context: ...lculate generative metrics (ROUGE, BLEU).         generation_max_length (`int`, *optional*):             The `max_length`...

[View in documentation](training_args_seq2seq.py_docs.md)

### `generation_num_beams`

Occurrences: 2

Context: ...length` value of the model configuration.         generation_num_beams (`int`, *optional*):             The `num_beams` ...

[View in documentation](training_args_seq2seq.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ions and # limitations under the License.  import logging from dataclasses import dataclass, field from pat...

[View in documentation](training_args_seq2seq.py_docs.md)

### `max_length`

Occurrences: 4

Context: ..._max_length (`int`, *optional*):             The `max_length` to use on each evaluation loop when `predict_wit...

[View in documentation](training_args_seq2seq.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...nerationConfig.save_pretrained`] method, e.g., `./my_model_directory/`.             - a [`~generation.GenerationConfig...

[View in documentation](training_args_seq2seq.py_docs.md)

### `num_beams`

Occurrences: 4

Context: ...n_num_beams (`int`, *optional*):             The `num_beams` to use on each evaluation loop when `predict_wit...

[View in documentation](training_args_seq2seq.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ing from dataclasses import dataclass, field from pathlib import Path from typing import Optional, Union  f...

[View in documentation](training_args_seq2seq.py_docs.md)

### `predict_with_generate`

Occurrences: 6

Context: ...nts(TrainingArguments):     """     Args:         predict_with_generate (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args_seq2seq.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...saved using the               [`~GenerationConfig.save_pretrained`] method, e.g., `./my_model_directory/`.         ...

[View in documentation](training_args_seq2seq.py_docs.md)

### `sortish_sampler`

Occurrences: 1

Context: ...eneration.GenerationConfig`] object.     """      sortish_sampler: bool = field(default=False, metadata={"help": "W...

[View in documentation](training_args_seq2seq.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...use during prediction."         },     )      def to_dict(self):         """         Serializes this instan...

[View in documentation](training_args_seq2seq.py_docs.md)

### `training_args`

Occurrences: 1

Context: ...configuration_utils import GenerationConfig from .training_args import TrainingArguments from .utils import add_s...

[View in documentation](training_args_seq2seq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt dataclass, field from pathlib import Path from typing import Optional, Union  from .generation.configur...

[View in documentation](training_args_seq2seq.py_docs.md)

