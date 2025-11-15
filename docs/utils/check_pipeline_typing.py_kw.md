# Keywords: check_pipeline_typing.py

**File**: `utils/check_pipeline_typing.py`
**Keywords extracted**: 24

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...in__":     import argparse      parser = argparse.ArgumentParser()     parser.add_argument("--fix_and_overwrite", ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `Literal`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from typing import Literal, overload   """  FOOTER = """ #                🚨🚨...

[View in documentation](check_pipeline_typing.py_docs.md)

### `SUPPORTED_TASKS`

Occurrences: 2

Context: ...import re  from transformers.pipelines import SUPPORTED_TASKS, Pipeline   HEADER = """ # fmt: off #            ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...TERN not in pipeline_signature:             raise ValueError(f"Can't find `{TASK_PATTERN}` in pipeline signatu...

[View in documentation](check_pipeline_typing.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--fix_and_overwrite", action="store_true", help=...

[View in documentation](check_pipeline_typing.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...(message)   if __name__ == "__main__":     import argparse      parser = argparse.ArgumentParser()     parse...

[View in documentation](check_pipeline_typing.py_docs.md)

### `check_pipeline_typing`

Occurrences: 2

Context: ...function #            below and run `python utils/check_pipeline_typing.py --fix_and_overwrite` to update the file. #    ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `content_without_generated_code`

Occurrences: 2

Context: ...enerated-code>", content, re.DOTALL).group(1)     content_without_generated_code = content.replace(current_generated_code, "")    ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `current_generated_code`

Occurrences: 5

Context: ...etween <generated-code> and </generated-code>     current_generated_code = re.search(r"# <generated-code>(.*)# </generated...

[View in documentation](check_pipeline_typing.py_docs.md)

### `fix_and_overwrite`

Occurrences: 7

Context: ... and run `python utils/check_pipeline_typing.py --fix_and_overwrite` to update the file. #                🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨...

[View in documentation](check_pipeline_typing.py_docs.md)

### `new_generated_code`

Occurrences: 9

Context: ...e))      # generate new `pipeline` signatures     new_generated_code = ""     for task, pipeline_class in pipelines:  ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `new_pipeline_signature`

Occurrences: 2

Context: ..._class, str) else pipeline_class.__name__         new_pipeline_signature = pipeline_signature.replace(TASK_PATTERN, f"task...

[View in documentation](check_pipeline_typing.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...h to the pipeline file.",     )     args = parser.parse_args()     main(args.pipeline_file_path, args.fix_and_...

[View in documentation](check_pipeline_typing.py_docs.md)

### `pipeline`

Occurrences: 8

Context: ... should be done, please apply the changes to the `pipeline` function #            below and run `python util...

[View in documentation](check_pipeline_typing.py_docs.md)

### `pipeline_class`

Occurrences: 4

Context: ...natures     new_generated_code = ""     for task, pipeline_class in pipelines:         if TASK_PATTERN not in pipe...

[View in documentation](check_pipeline_typing.py_docs.md)

### `pipeline_file_path`

Occurrences: 7

Context: ...PATTERN = "task: Optional[str] = None"   def main(pipeline_file_path: str, fix_and_overwrite: bool = False):     with ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `pipeline_signature`

Occurrences: 10

Context: ...e in between `def pipeline` and `-> Pipeline`     pipeline_signature = re.search(r"def pipeline(.*) -> Pipeline:", con...

[View in documentation](check_pipeline_typing.py_docs.md)

### `pipeline_type`

Occurrences: 2

Context: ...ipeline signature: {pipeline_signature}")         pipeline_type = pipeline_class if isinstance(pipeline_class, st...

[View in documentation](check_pipeline_typing.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...arser.add_argument("--fix_and_overwrite", action="store_true", help="Whether to fix inconsistencies.")     par...

[View in documentation](check_pipeline_typing.py_docs.md)

### `task_info`

Occurrences: 2

Context: ...vailable pipelines     pipelines = [(f'"{task}"', task_info["impl"]) for task, task_info in SUPPORTED_TASKS.i...

[View in documentation](check_pipeline_typing.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...import re  from transformers.pipelines import SUPPORTED_TASKS, Pipeline   HEADER = """ #...

[View in documentation](check_pipeline_typing.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from typing import Literal, overload   """  FOOTER = """ #   ...

[View in documentation](check_pipeline_typing.py_docs.md)

### `wrapped_current_generated_code`

Occurrences: 2

Context: ...rint(f"Updating {pipeline_file_path}...")         wrapped_current_generated_code = "# <generated-code>" + current_generated_code +...

[View in documentation](check_pipeline_typing.py_docs.md)

### `wrapped_new_generated_code`

Occurrences: 2

Context: ...nt_generated_code + "# </generated-code>"         wrapped_new_generated_code = "# <generated-code>" + new_generated_code + "# ...

[View in documentation](check_pipeline_typing.py_docs.md)

