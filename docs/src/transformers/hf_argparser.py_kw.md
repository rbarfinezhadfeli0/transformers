# Keywords: hf_argparser.py

**File**: `src/transformers/hf_argparser.py`
**Keywords extracted**: 88

---

## Keyword Index

### `ArgumentDefaultsHelpFormatter`

Occurrences: 2

Context: ...t os import sys import types from argparse import ArgumentDefaultsHelpFormatter, ArgumentParser, ArgumentTypeError from collectio...

[View in documentation](hf_argparser.py_docs.md)

### `ArgumentParser`

Occurrences: 10

Context: ...om argparse import ArgumentDefaultsHelpFormatter, ArgumentParser, ArgumentTypeError from collections.abc import Ca...

[View in documentation](hf_argparser.py_docs.md)

### `ArgumentTypeError`

Occurrences: 2

Context: ...rt ArgumentDefaultsHelpFormatter, ArgumentParser, ArgumentTypeError from collections.abc import Callable, Iterable fr...

[View in documentation](hf_argparser.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...er, ArgumentTypeError from collections.abc import Callable, Iterable from copy import copy from enum import ...

[View in documentation](hf_argparser.py_docs.md)

### `DataClass`

Occurrences: 6

Context: ...e, Optional, Union, get_type_hints  import yaml   DataClass = NewType("DataClass", Any) DataClassType = NewTy...

[View in documentation](hf_argparser.py_docs.md)

### `DataClassType`

Occurrences: 8

Context: ...port yaml   DataClass = NewType("DataClass", Any) DataClassType = NewType("DataClassType", Any)   # From https://...

[View in documentation](hf_argparser.py_docs.md)

### `Enum`

Occurrences: 2

Context: ..., Iterable from copy import copy from enum import Enum from inspect import isclass from pathlib import P...

[View in documentation](hf_argparser.py_docs.md)

### `HfArg`

Occurrences: 3

Context: ...urn lambda arg: str_to_choice.get(arg, arg)   def HfArg(     *,     aliases: Optional[Union[str, list[str...

[View in documentation](hf_argparser.py_docs.md)

### `HfArgumentParser`

Occurrences: 4

Context: ...ntax to create dataclass fields for parsing with `HfArgumentParser`.      Example comparing the use of `HfArg` and `...

[View in documentation](hf_argparser.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](hf_argparser.py_docs.md)

### `NameError`

Occurrences: 1

Context: ...str, type] = get_type_hints(dtype)         except NameError:             raise RuntimeError(                 ...

[View in documentation](hf_argparser.py_docs.md)

### `NewType`

Occurrences: 3

Context: ...hlib import Path from typing import Any, Literal, NewType, Optional, Union, get_type_hints  import yaml   D...

[View in documentation](hf_argparser.py_docs.md)

### `NoneType`

Occurrences: 3

Context: ...e ValueError(                     "Only `Union[X, NoneType]` (i.e., `Optional[X]`) is allowed for `Union` be...

[View in documentation](hf_argparser.py_docs.md)

### `Path`

Occurrences: 6

Context: ...m from inspect import isclass from pathlib import Path from typing import Any, Literal, NewType, Optiona...

[View in documentation](hf_argparser.py_docs.md)

### `PathLike`

Occurrences: 4

Context: ...json_file(         self, json_file: Union[str, os.PathLike], allow_extra_keys: bool = False     ) -> tuple[D...

[View in documentation](hf_argparser.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...if isinstance(field.type, str):             raise RuntimeError(                 "Unresolved type detected, which...

[View in documentation](hf_argparser.py_docs.md)

### `UnionType`

Occurrences: 2

Context: ...      if origin_type is Union or (hasattr(types, "UnionType") and isinstance(origin_type, types.UnionType)): ...

[View in documentation](hf_argparser.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ype.__args__             ):                 raise ValueError(                     "Only `Union[X, NoneType]` (...

[View in documentation](hf_argparser.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...cope or "                 "removing line of `from __future__ import annotations` which opts in Postponed "    ...

[View in documentation](hf_argparser.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dataclass_types: Iterable[DataClassType]      def __init__(self, dataclass_types: Optional[Union[DataClassTy...

[View in documentation](hf_argparser.py_docs.md)

### `_add_dataclass_arguments`

Occurrences: 2

Context: ...r dtype in self.dataclass_types:             self._add_dataclass_arguments(dtype)      @staticmethod     def _parse_dataclas...

[View in documentation](hf_argparser.py_docs.md)

### `_parse_dataclass_field`

Occurrences: 2

Context: ...class_arguments(dtype)      @staticmethod     def _parse_dataclass_field(parser: ArgumentParser, field: dataclasses.Field)...

[View in documentation](hf_argparser.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...         kwargs["required"] = True         parser.add_argument(*long_options, *aliases, **kwargs)          # Add...

[View in documentation](hf_argparser.py_docs.md)

### `add_argument_group`

Occurrences: 1

Context: ..._argument_group_name"):             parser = self.add_argument_group(dtype._argument_group_name)         else:        ...

[View in documentation](hf_argparser.py_docs.md)

### `allow_extra_keys`

Occurrences: 11

Context: ...)      def parse_dict(self, args: dict[str, Any], allow_extra_keys: bool = False) -> tuple[DataClass, ...]:         ...

[View in documentation](hf_argparser.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...        "removing line of `from __future__ import annotations` which opts in Postponed "                 "Evalu...

[View in documentation](hf_argparser.py_docs.md)

### `argparse`

Occurrences: 17

Context: ...mport json import os import sys import types from argparse import ArgumentDefaultsHelpFormatter, ArgumentPar...

[View in documentation](hf_argparser.py_docs.md)

### `args_file`

Occurrences: 3

Context: ...ths])              file_args = []             for args_file in args_files:                 if args_file.exist...

[View in documentation](hf_argparser.py_docs.md)

### `args_file_flag`

Occurrences: 8

Context: ...gs_file=True,         args_filename=None,         args_file_flag=None,     ) -> tuple[DataClass, ...]:         """...

[View in documentation](hf_argparser.py_docs.md)

### `args_file_parser`

Occurrences: 3

Context: ...extract the args_file_flag values                 args_file_parser = ArgumentParser()                 args_file_pars...

[View in documentation](hf_argparser.py_docs.md)

### `args_filename`

Occurrences: 5

Context: ...s=False,         look_for_args_file=True,         args_filename=None,         args_file_flag=None,     ) -> tuple...

[View in documentation](hf_argparser.py_docs.md)

### `args_files`

Occurrences: 5

Context: ...ook_for_args_file and len(sys.argv)):             args_files = []              if args_filename:              ...

[View in documentation](hf_argparser.py_docs.md)

### `backed`

Occurrences: 2

Context: ...e. In particular, you can add more (non-dataclass backed)     arguments to the parser after initialization...

[View in documentation](hf_argparser.py_docs.md)

### `bool_kwargs`

Occurrences: 4

Context: ... a `no_*` complement argument (see below)         bool_kwargs = {}         if origin_type is Literal or (isinst...

[View in documentation](hf_argparser.py_docs.md)

### `class`

Occurrences: 4

Context: ...d `dataclasses.field`:     ```     @dataclass     class Args:         regular_arg: str = dataclasses.fiel...

[View in documentation](hf_argparser.py_docs.md)

### `cmd_args_file_paths`

Occurrences: 3

Context: ...arser.parse_known_args(args=args)                 cmd_args_file_paths = vars(cfg).get(args_file_flag.lstrip("-"), None)...

[View in documentation](hf_argparser.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...Formatter, ArgumentParser, ArgumentTypeError from collections.abc import Callable, Iterable from copy import copy f...

[View in documentation](hf_argparser.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](hf_argparser.py_docs.md)

### `dataclass_types`

Occurrences: 17

Context: ...e` attribute in the dataclass.      Args:         dataclass_types (`DataClassType` or `Iterable[DataClassType]`, *o...

[View in documentation](hf_argparser.py_docs.md)

### `dataclasses`

Occurrences: 24

Context: ...ions and # limitations under the License.  import dataclasses import json import os import sys import types fro...

[View in documentation](hf_argparser.py_docs.md)

### `default_factory`

Occurrences: 11

Context: ...None,     default: Any = dataclasses.MISSING,     default_factory: Callable[[], Any] = dataclasses.MISSING,     met...

[View in documentation](hf_argparser.py_docs.md)

### `difference_update`

Occurrences: 1

Context: ...rgs.items() if k in keys}             unused_keys.difference_update(inputs.keys())             obj = dtype(**inputs) ...

[View in documentation](hf_argparser.py_docs.md)

### `each`

Occurrences: 2

Context: ...Any]:     """     Creates a mapping function from each choices string representation to the actual value...

[View in documentation](hf_argparser.py_docs.md)

### `enum`

Occurrences: 1

Context: ...ort Callable, Iterable from copy import copy from enum import Enum from inspect import isclass from path...

[View in documentation](hf_argparser.py_docs.md)

### `fields`

Occurrences: 4

Context: ...per enabling a concise syntax to create dataclass fields for parsing with `HfArgumentParser`.      Example...

[View in documentation](hf_argparser.py_docs.md)

### `file_args`

Occurrences: 4

Context: ...th(p) for p in cmd_args_file_paths])              file_args = []             for args_file in args_files:    ...

[View in documentation](hf_argparser.py_docs.md)

### `files`

Occurrences: 3

Context: ...rgv[0]).with_suffix(".args"))              # args files specified via command line flag should overwrite ...

[View in documentation](hf_argparser.py_docs.md)

### `formatter_class`

Occurrences: 2

Context: ... the default appear when using --help         if "formatter_class" not in kwargs:             kwargs["formatter_cla...

[View in documentation](hf_argparser.py_docs.md)

### `from`

Occurrences: 12

Context: ...ses import json import os import sys import types from argparse import ArgumentDefaultsHelpFormatter, Ar...

[View in documentation](hf_argparser.py_docs.md)

### `get_type_hints`

Occurrences: 3

Context: ...ng import Any, Literal, NewType, Optional, Union, get_type_hints  import yaml   DataClass = NewType("DataClass", A...

[View in documentation](hf_argparser.py_docs.md)

### `hf_arg`

Occurrences: 1

Context: ... "help": "This syntax could be better!"})         hf_arg: str = HfArg(default="Huggingface", aliases=["--e...

[View in documentation](hf_argparser.py_docs.md)

### `inspect`

Occurrences: 1

Context: ... from copy import copy from enum import Enum from inspect import isclass from pathlib import Path from typi...

[View in documentation](hf_argparser.py_docs.md)

### `instances`

Occurrences: 6

Context: ... list of dataclass types for which we will "fill" instances with the parsed args.         kwargs (`dict[str, ...

[View in documentation](hf_argparser.py_docs.md)

### `is_dataclass`

Occurrences: 1

Context: ...super().__init__(**kwargs)         if dataclasses.is_dataclass(dataclass_types):             dataclass_types = [...

[View in documentation](hf_argparser.py_docs.md)

### `isclass`

Occurrences: 2

Context: ...rt copy from enum import Enum from inspect import isclass from pathlib import Path from typing import Any, ...

[View in documentation](hf_argparser.py_docs.md)

### `json`

Occurrences: 6

Context: ...ons under the License.  import dataclasses import json import os import sys import types from argparse i...

[View in documentation](hf_argparser.py_docs.md)

### `json_file`

Occurrences: 3

Context: ...(outputs)      def parse_json_file(         self, json_file: Union[str, os.PathLike], allow_extra_keys: bool ...

[View in documentation](hf_argparser.py_docs.md)

### `long_format`

Occurrences: 1

Context: ...underscores, e.g., "--long-format" rather than "--long_format".         # Argparse converts hyphens to undersco...

[View in documentation](hf_argparser.py_docs.md)

### `long_options`

Occurrences: 3

Context: ...te name. Hf_argparser should do the same.         long_options = [f"--{field.name}"]         if "_" in field.nam...

[View in documentation](hf_argparser.py_docs.md)

### `look_for_args_file`

Occurrences: 4

Context: ...,         return_remaining_strings=False,         look_for_args_file=True,         args_filename=None,         args_fi...

[View in documentation](hf_argparser.py_docs.md)

### `make_choice_type_function`

Occurrences: 2

Context: .../f, y/n, 1/0 (case insensitive)."         )   def make_choice_type_function(choices: list) -> Callable[[str], Any]:     """  ...

[View in documentation](hf_argparser.py_docs.md)

### `open_json_file`

Occurrences: 2

Context: ...  with open(Path(json_file), encoding="utf-8") as open_json_file:             data = json.loads(open_json_file.rea...

[View in documentation](hf_argparser.py_docs.md)

### `origin_type`

Occurrences: 9

Context: ...s, str):             aliases = [aliases]          origin_type = getattr(field.type, "__origin__", field.type)  ...

[View in documentation](hf_argparser.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...g/3/library/argparse.html#argparse.ArgumentParser.parse_args          Args:             args:                 ...

[View in documentation](hf_argparser.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...lf._parse_dataclass_field(parser, field)      def parse_args_into_dataclasses(         self,         args=None,         return_...

[View in documentation](hf_argparser.py_docs.md)

### `parse_dict`

Occurrences: 3

Context: ..._args}")              return (*outputs,)      def parse_dict(self, args: dict[str, Any], allow_extra_keys: boo...

[View in documentation](hf_argparser.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...d_keys)}")         return tuple(outputs)      def parse_json_file(         self, json_file: Union[str, os.PathLike]...

[View in documentation](hf_argparser.py_docs.md)

### `parse_known_args`

Occurrences: 4

Context: ...        This relies on argparse's `ArgumentParser.parse_known_args`. See the doc at:         docs.python.org/3/libra...

[View in documentation](hf_argparser.py_docs.md)

### `parse_yaml_file`

Occurrences: 1

Context: ...xtra_keys)         return tuple(outputs)      def parse_yaml_file(         self, yaml_file: Union[str, os.PathLike]...

[View in documentation](hf_argparser.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...enum import Enum from inspect import isclass from pathlib import Path from typing import Any, Literal, NewT...

[View in documentation](hf_argparser.py_docs.md)

### `read_text`

Occurrences: 2

Context: ...sts():                     file_args += args_file.read_text().split()              # in case of duplicate arg...

[View in documentation](hf_argparser.py_docs.md)

### `regular_arg`

Occurrences: 1

Context: ...`:     ```     @dataclass     class Args:         regular_arg: str = dataclasses.field(default="Huggingface", m...

[View in documentation](hf_argparser.py_docs.md)

### `remaining_args`

Occurrences: 4

Context: ... else file_args + sys.argv[1:]         namespace, remaining_args = self.parse_known_args(args=args)         output...

[View in documentation](hf_argparser.py_docs.md)

### `return_remaining_strings`

Occurrences: 3

Context: ...classes(         self,         args=None,         return_remaining_strings=False,         look_for_args_file=True,         a...

[View in documentation](hf_argparser.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ...       """         outputs = self.parse_dict(yaml.safe_load(Path(yaml_file).read_text()), allow_extra_keys=al...

[View in documentation](hf_argparser.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...name.replace('_', '-')}",                 action="store_false",                 dest=field.name,               ...

[View in documentation](hf_argparser.py_docs.md)

### `str_to_choice`

Occurrences: 2

Context: ...tion to actual value for each choice.     """     str_to_choice = {str(choice): choice for choice in choices}    ...

[View in documentation](hf_argparser.py_docs.md)

### `string`

Occurrences: 5

Context: ...     Creates a mapping function from each choices string representation to the actual value. Used to suppo...

[View in documentation](hf_argparser.py_docs.md)

### `string_to_bool`

Occurrences: 2

Context: ...15008758/parsing-boolean-values-with-argparse def string_to_bool(v):     if isinstance(v, bool):         return v ...

[View in documentation](hf_argparser.py_docs.md)

### `type`

Occurrences: 47

Context: ...  This subclass of `argparse.ArgumentParser` uses type hints on dataclasses to generate arguments.      ...

[View in documentation](hf_argparser.py_docs.md)

### `type_hints`

Occurrences: 2

Context: ...          parser = self          try:             type_hints: dict[str, type] = get_type_hints(dtype)         ...

[View in documentation](hf_argparser.py_docs.md)

### `types`

Occurrences: 10

Context: ...taclasses import json import os import sys import types from argparse import ArgumentDefaultsHelpFormatte...

[View in documentation](hf_argparser.py_docs.md)

### `typing`

Occurrences: 2

Context: ...pect import isclass from pathlib import Path from typing import Any, Literal, NewType, Optional, Union, ge...

[View in documentation](hf_argparser.py_docs.md)

### `unused_keys`

Occurrences: 4

Context: ...re passed to the initializer.         """         unused_keys = set(args.keys())         outputs = []         f...

[View in documentation](hf_argparser.py_docs.md)

### `with_suffix`

Occurrences: 1

Context: ...              args_files.append(Path(sys.argv[0]).with_suffix(".args"))              # args files specified via...

[View in documentation](hf_argparser.py_docs.md)

### `yaml`

Occurrences: 4

Context: ... NewType, Optional, Union, get_type_hints  import yaml   DataClass = NewType("DataClass", Any) DataClass...

[View in documentation](hf_argparser.py_docs.md)

### `yaml_file`

Occurrences: 3

Context: ...(outputs)      def parse_yaml_file(         self, yaml_file: Union[str, os.PathLike], allow_extra_keys: bool ...

[View in documentation](hf_argparser.py_docs.md)

