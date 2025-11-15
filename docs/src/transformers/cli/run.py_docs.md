# Documentation for `src/transformers/cli/run.py`

## File Metadata

- **Full Path**: `src/transformers/cli/run.py`
- **File Size**: 3,856 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2020 The HuggingFace Team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from enum import Enum
from typing import Annotated, Optional

import typer

from ..pipelines import PipelineDataFormat, get_supported_tasks, pipeline
from ..utils import logging


logger = logging.get_logger(__name__)

TaskEnum = Enum("TaskEnum", {task.upper(): task for task in get_supported_tasks()}, type=str)
FormatEnum = Enum("FormatEnum", {fmt.upper(): fmt for fmt in PipelineDataFormat.SUPPORTED_FORMATS}, type=str)


def run(
    task: Annotated[TaskEnum, typer.Argument(help="Task to run", case_sensitive=False)],  # type: ignore
    input: Annotated[Optional[str], typer.Option(help="Path to the file to use for inference")] = None,
    output: Annotated[
        Optional[str], typer.Option(help="Path to the file that will be used post to write results.")
    ] = None,
    model: Annotated[
        Optional[str],
        typer.Option(
            help="Name or path to the model to instantiate. If not provided, will use the default model for that task."
        ),
    ] = None,
    config: Annotated[
        Optional[str],
        typer.Option(
            help="Name or path to the model's config to instantiate. If not provided, will use the model's one."
        ),
    ] = None,
    tokenizer: Annotated[
        Optional[str], typer.Option(help="Name of the tokenizer to use. If not provided, will use the model's one.")
    ] = None,
    column: Annotated[
        Optional[str],
        typer.Option(help="Name of the column to use as input. For multi columns input use 'column1,columns2'"),
    ] = None,
    format: Annotated[FormatEnum, typer.Option(help="Input format to read from", case_sensitive=False)] = "pipe",  # type: ignore
    device: Annotated[
        int, typer.Option(help="Indicate the device to run onto, -1 indicates CPU, >= 0 indicates GPU.")
    ] = -1,
    overwrite: Annotated[bool, typer.Option(help="Allow overwriting the output file.")] = False,
):
    """Run a pipeline on a given input file."""
    # Initialize pipeline
    pipe = pipeline(task=task, model=model, config=config, tokenizer=tokenizer, device=device)

    # Initialize reader
    reader = PipelineDataFormat.from_str(
        format=_try_infer_format_from_ext(input) if format == "infer" else format,
        output_path=output,
        input_path=input,
        column=column if column else pipe.default_input_names,
        overwrite=overwrite,
    )

    # Run
    outputs = []
    for entry in reader:
        output = pipe(**entry) if reader.is_multi_columns else pipe(entry)
        if isinstance(output, dict):
            outputs.append(output)
        else:
            outputs += output

    # Saving data
    if pipe.binary_output:
        binary_path = reader.save_binary(outputs)
        logger.warning(f"Current pipeline requires output to be in binary format, saving at {binary_path}")
    else:
        reader.save(outputs)


def _try_infer_format_from_ext(path: str) -> str:
    if not path:
        return "pipe"

    for ext in PipelineDataFormat.SUPPORTED_FORMATS:
        if path.endswith(ext):
            return ext

    raise Exception(
        f"Unable to determine file format from file extension {path}. "
        f"Please provide the format through --format {PipelineDataFormat.SUPPORTED_FORMATS}"
    )

```

## High-Level Overview

This file `run.py` is located at `src/transformers/cli` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `from enum import Enum`
- `from typing import Annotated, Optional`
- `import typer`
- `from ..pipelines import PipelineDataFormat, get_supported_tasks, pipeline`
- `from ..utils import logging`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`run()`**: Function providing specific functionality
- **`_try_infer_format_from_ext()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.cli.run import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/cli/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 102
- **File Size**: 3,856 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=run`

## Related Files

- See `src/transformers/cli/index.md` for an index of related files in this folder
- See `src/transformers/cli/doc.md` for folder-level documentation
- See `src/transformers/cli/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`run.py_kw.md`](./run.py_kw.md)
- **Original source**: `../../src/transformers/cli/run.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
