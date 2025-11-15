# Keywords: run.py

**File**: `src/transformers/cli/run.py`
**Keywords extracted**: 25

---

## Keyword Index

### `Annotated`

Occurrences: 11

Context: ...License. from enum import Enum from typing import Annotated, Optional  import typer  from ..pipelines import ...

[View in documentation](run.py_docs.md)

### `Enum`

Occurrences: 3

Context: ...# limitations under the License. from enum import Enum from typing import Annotated, Optional  import ty...

[View in documentation](run.py_docs.md)

### `FormatEnum`

Occurrences: 3

Context: ...ask for task in get_supported_tasks()}, type=str) FormatEnum = Enum("FormatEnum", {fmt.upper(): fmt for fmt in...

[View in documentation](run.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](run.py_docs.md)

### `PipelineDataFormat`

Occurrences: 5

Context: ..., Optional  import typer  from ..pipelines import PipelineDataFormat, get_supported_tasks, pipeline from ..utils impor...

[View in documentation](run.py_docs.md)

### `TaskEnum`

Occurrences: 3

Context: ... logging   logger = logging.get_logger(__name__)  TaskEnum = Enum("TaskEnum", {task.upper(): task for task i...

[View in documentation](run.py_docs.md)

### `_try_infer_format_from_ext`

Occurrences: 2

Context: ...der = PipelineDataFormat.from_str(         format=_try_infer_format_from_ext(input) if format == "infer" else format,         ...

[View in documentation](run.py_docs.md)

### `binary_output`

Occurrences: 1

Context: ... outputs += output      # Saving data     if pipe.binary_output:         binary_path = reader.save_binary(outputs...

[View in documentation](run.py_docs.md)

### `binary_path`

Occurrences: 2

Context: ... # Saving data     if pipe.binary_output:         binary_path = reader.save_binary(outputs)         logger.warn...

[View in documentation](run.py_docs.md)

### `case_sensitive`

Occurrences: 2

Context: ...ated[TaskEnum, typer.Argument(help="Task to run", case_sensitive=False)],  # type: ignore     input: Annotated[Opt...

[View in documentation](run.py_docs.md)

### `default_input_names`

Occurrences: 1

Context: ...=input,         column=column if column else pipe.default_input_names,         overwrite=overwrite,     )      # Run   ...

[View in documentation](run.py_docs.md)

### `enum`

Occurrences: 1

Context: ...issions and # limitations under the License. from enum import Enum from typing import Annotated, Optiona...

[View in documentation](run.py_docs.md)

### `file`

Occurrences: 7

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](run.py_docs.md)

### `from_str`

Occurrences: 1

Context: ...Initialize reader     reader = PipelineDataFormat.from_str(         format=_try_infer_format_from_ext(input)...

[View in documentation](run.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ne from ..utils import logging   logger = logging.get_logger(__name__)  TaskEnum = Enum("TaskEnum", {task.uppe...

[View in documentation](run.py_docs.md)

### `get_supported_tasks`

Occurrences: 2

Context: ...yper  from ..pipelines import PipelineDataFormat, get_supported_tasks, pipeline from ..utils import logging   logger = ...

[View in documentation](run.py_docs.md)

### `input_path`

Occurrences: 1

Context: ... else format,         output_path=output,         input_path=input,         column=column if column else pipe....

[View in documentation](run.py_docs.md)

### `is_multi_columns`

Occurrences: 1

Context: ... reader:         output = pipe(**entry) if reader.is_multi_columns else pipe(entry)         if isinstance(output, di...

[View in documentation](run.py_docs.md)

### `logging`

Occurrences: 2

Context: ...get_supported_tasks, pipeline from ..utils import logging   logger = logging.get_logger(__name__)  TaskEnum...

[View in documentation](run.py_docs.md)

### `output_path`

Occurrences: 1

Context: ...(input) if format == "infer" else format,         output_path=output,         input_path=input,         column=...

[View in documentation](run.py_docs.md)

### `save_binary`

Occurrences: 1

Context: ... pipe.binary_output:         binary_path = reader.save_binary(outputs)         logger.warning(f"Current pipelin...

[View in documentation](run.py_docs.md)

### `typer`

Occurrences: 11

Context: ...um from typing import Annotated, Optional  import typer  from ..pipelines import PipelineDataFormat, get_...

[View in documentation](run.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ons under the License. from enum import Enum from typing import Annotated, Optional  import typer  from .....

[View in documentation](run.py_docs.md)

