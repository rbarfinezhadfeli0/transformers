# Keywords: test_hf_argparser.py

**File**: `tests/utils/test_hf_argparser.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ArgumentParser`

Occurrences: 12

Context: ...tCase):     def argparsersEqual(self, a: argparse.ArgumentParser, b: argparse.ArgumentParser):         """        ...

[View in documentation](test_hf_argparser.py_docs.md)

### `BasicEnum`

Occurrences: 6

Context: ...: bool = True     opt: bool | None = None   class BasicEnum(Enum):     titi = "titi"     toto = "toto"   clas...

[View in documentation](test_hf_argparser.py_docs.md)

### `BasicExample`

Occurrences: 9

Context: ...a: default, metadata=metadata)   @dataclass class BasicExample:     foo: int     bar: float     baz: str     fla...

[View in documentation](test_hf_argparser.py_docs.md)

### `Enum`

Occurrences: 3

Context: ...aclasses import dataclass, field from enum import Enum from pathlib import Path from typing import Liter...

[View in documentation](test_hf_argparser.py_docs.md)

### `EnumExample`

Occurrences: 1

Context: ...to = "toto"     fourtytwo = 42   @dataclass class EnumExample:     foo: BasicEnum = "toto"      def __post_init...

[View in documentation](test_hf_argparser.py_docs.md)

### `HfArgumentParser`

Occurrences: 16

Context: ...port patch  import yaml  from transformers import HfArgumentParser, TrainingArguments from transformers.hf_argparser...

[View in documentation](test_hf_argparser.py_docs.md)

### `HfArgumentParserTest`

Occurrences: 1

Context: ...list[int] | None = list_field(default=[])   class HfArgumentParserTest(unittest.TestCase):     def argparsersEqual(self,...

[View in documentation](test_hf_argparser.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_hf_argparser.py_docs.md)

### `ListExample`

Occurrences: 2

Context: ... None = list_field(default=[])   @dataclass class ListExample:     foo_int: list[int] = list_field(default=[]) ...

[View in documentation](test_hf_argparser.py_docs.md)

### `Literal`

Occurrences: 2

Context: ... Enum from pathlib import Path from typing import Literal, Union, get_args, get_origin from unittest.mock i...

[View in documentation](test_hf_argparser.py_docs.md)

### `LiteralExample`

Occurrences: 2

Context: ...h_literal(self):         @dataclass         class LiteralExample:             foo: Literal["titi", "toto", 42] = "...

[View in documentation](test_hf_argparser.py_docs.md)

### `MixedTypeEnum`

Occurrences: 6

Context: ...num):     titi = "titi"     toto = "toto"   class MixedTypeEnum(Enum):     titi = "titi"     toto = "toto"     fo...

[View in documentation](test_hf_argparser.py_docs.md)

### `MixedTypeEnumExample`

Occurrences: 2

Context: ...self.foo = BasicEnum(self.foo)   @dataclass class MixedTypeEnumExample:     foo: MixedTypeEnum = "toto"      def __post_...

[View in documentation](test_hf_argparser.py_docs.md)

### `Namespace`

Occurrences: 12

Context: ...ort tempfile import unittest from argparse import Namespace from dataclasses import dataclass, field from enu...

[View in documentation](test_hf_argparser.py_docs.md)

### `OptionalExample`

Occurrences: 2

Context: ....foo = MixedTypeEnum(self.foo)   @dataclass class OptionalExample:     foo: int | None = None     bar: float | None...

[View in documentation](test_hf_argparser.py_docs.md)

### `Path`

Occurrences: 3

Context: ..., field from enum import Enum from pathlib import Path from typing import Literal, Union, get_args, get_...

[View in documentation](test_hf_argparser.py_docs.md)

### `RequiredExample`

Occurrences: 2

Context: ...field(default=[0.1, 0.2, 0.3])   @dataclass class RequiredExample:     required_list: list[int] = field()     requi...

[View in documentation](test_hf_argparser.py_docs.md)

### `StringLiteralAnnotationExample`

Occurrences: 2

Context: ... BasicEnum(self.required_enum)   @dataclass class StringLiteralAnnotationExample:     foo: int     required_enum: "BasicEnum" = fi...

[View in documentation](test_hf_argparser.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...    "flag": True,         }         with tempfile.TemporaryDirectory() as tmp_dir:             temp_local_path = os.pa...

[View in documentation](test_hf_argparser.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...default=[])   class HfArgumentParserTest(unittest.TestCase):     def argparsersEqual(self, a: argparse.Argum...

[View in documentation](test_hf_argparser.py_docs.md)

### `TrainingArgument`

Occurrences: 1

Context: ...         f"Found invalid raw `dict` types in the `TrainingArgument` typings, which are {raw_dict_fields}. "         ...

[View in documentation](test_hf_argparser.py_docs.md)

### `TrainingArguments`

Occurrences: 8

Context: ... yaml  from transformers import HfArgumentParser, TrainingArguments from transformers.hf_argparser import make_choice...

[View in documentation](test_hf_argparser.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..."extra": 42,         }          self.assertRaises(ValueError, parser.parse_dict, args_dict, allow_extra_keys=F...

[View in documentation](test_hf_argparser.py_docs.md)

### `WithDefaultBoolExample`

Occurrences: 2

Context: ...data={"help": "help message"})   @dataclass class WithDefaultBoolExample:     foo: bool = False     baz: bool = True     o...

[View in documentation](test_hf_argparser.py_docs.md)

### `WithDefaultExample`

Occurrences: 2

Context: ...at     baz: str     flag: bool   @dataclass class WithDefaultExample:     foo: int = 42     baz: str = field(default="...

[View in documentation](test_hf_argparser.py_docs.md)

### `__post_init__`

Occurrences: 3

Context: ...EnumExample:     foo: BasicEnum = "toto"      def __post_init__(self):         self.foo = BasicEnum(self.foo)   @...

[View in documentation](test_hf_argparser.py_docs.md)

### `accelerator_config`

Occurrences: 5

Context: ...              output_dir=tmp_dir,                 accelerator_config='{"split_batches": "True", "gradient_accumulation...

[View in documentation](test_hf_argparser.py_docs.md)

### `add_argument`

Occurrences: 29

Context: ...cted = argparse.ArgumentParser()         expected.add_argument("--foo", type=int, required=True)         expecte...

[View in documentation](test_hf_argparser.py_docs.md)

### `allow_extra_keys`

Occurrences: 1

Context: ...tRaises(ValueError, parser.parse_dict, args_dict, allow_extra_keys=False)      def test_11_parse_json(self):        ...

[View in documentation](test_hf_argparser.py_docs.md)

### `argparse`

Occurrences: 13

Context: ...ions and # limitations under the License.  import argparse import json import os import sys import tempfile ...

[View in documentation](test_hf_argparser.py_docs.md)

### `argparsersEqual`

Occurrences: 10

Context: ... HfArgumentParserTest(unittest.TestCase):     def argparsersEqual(self, a: argparse.ArgumentParser, b: argparse.Arg...

[View in documentation](test_hf_argparser.py_docs.md)

### `args_dict`

Occurrences: 5

Context: ... parser = HfArgumentParser(BasicExample)          args_dict = {             "foo": 12,             "bar": 3.1...

[View in documentation](test_hf_argparser.py_docs.md)

### `args_dict_for_json`

Occurrences: 3

Context: ... parser = HfArgumentParser(BasicExample)          args_dict_for_json = {             "foo": 12,             "bar": 3.1...

[View in documentation](test_hf_argparser.py_docs.md)

### `args_dict_for_yaml`

Occurrences: 3

Context: ... parser = HfArgumentParser(BasicExample)          args_dict_for_yaml = {             "foo": 12,             "bar": 3.1...

[View in documentation](test_hf_argparser.py_docs.md)

### `bar_int`

Occurrences: 6

Context: ...  foo_int: list[int] = list_field(default=[])     bar_int: list[int] = list_field(default=[1, 2, 3])     fo...

[View in documentation](test_hf_argparser.py_docs.md)

### `base_list`

Occurrences: 3

Context: ...        needed on a new input         """         base_list = TrainingArguments._VALID_DICT_FIELDS.copy()    ...

[View in documentation](test_hf_argparser.py_docs.md)

### `class`

Occurrences: 15

Context: ...=lambda: default, metadata=metadata)   @dataclass class BasicExample:     foo: int     bar: float     baz...

[View in documentation](test_hf_argparser.py_docs.md)

### `dataclass`

Occurrences: 13

Context: ...argparse import Namespace from dataclasses import dataclass, field from enum import Enum from pathlib import ...

[View in documentation](test_hf_argparser.py_docs.md)

### `dataclass_type`

Occurrences: 4

Context: ...append(WithDefaultBoolExamplePep604)          for dataclass_type in dataclass_types:             parser = HfArgume...

[View in documentation](test_hf_argparser.py_docs.md)

### `dataclass_types`

Occurrences: 6

Context: ...opt", type=string_to_bool, default=None)          dataclass_types = [WithDefaultBoolExample]         if is_python_n...

[View in documentation](test_hf_argparser.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...port unittest from argparse import Namespace from dataclasses import dataclass, field from enum import Enum fro...

[View in documentation](test_hf_argparser.py_docs.md)

### `default_factory`

Occurrences: 1

Context: ...ld(default=None, metadata=None):     return field(default_factory=lambda: default, metadata=metadata)   @dataclass ...

[View in documentation](test_hf_argparser.py_docs.md)

### `enum`

Occurrences: 3

Context: ...ace from dataclasses import dataclass, field from enum import Enum from pathlib import Path from typing ...

[View in documentation](test_hf_argparser.py_docs.md)

### `enum_ex`

Occurrences: 6

Context: ...       self.assertEqual(args.foo, "toto")         enum_ex = parser.parse_args_into_dataclasses([])[0]      ...

[View in documentation](test_hf_argparser.py_docs.md)

### `expected_choice`

Occurrences: 3

Context: ...ices") and yy.get("choices"):                 for expected_choice in yy["choices"] + xx["choices"]:                ...

[View in documentation](test_hf_argparser.py_docs.md)

### `foo_float`

Occurrences: 6

Context: ..._field(default=["Hallo", "Bonjour", "Hello"])     foo_float: list[float] = list_field(default=[0.1, 0.2, 0.3]...

[View in documentation](test_hf_argparser.py_docs.md)

### `foo_int`

Occurrences: 6

Context: ...d(default=[])   @dataclass class ListExample:     foo_int: list[int] = list_field(default=[])     bar_int: ...

[View in documentation](test_hf_argparser.py_docs.md)

### `foo_str`

Occurrences: 8

Context: ...nt: list[int] = list_field(default=[1, 2, 3])     foo_str: list[str] = list_field(default=["Hallo", "Bonjou...

[View in documentation](test_hf_argparser.py_docs.md)

### `get_args`

Occurrences: 3

Context: ...ib import Path from typing import Literal, Union, get_args, get_origin from unittest.mock import patch  impo...

[View in documentation](test_hf_argparser.py_docs.md)

### `get_origin`

Occurrences: 2

Context: ...Path from typing import Literal, Union, get_args, get_origin from unittest.mock import patch  import yaml  fro...

[View in documentation](test_hf_argparser.py_docs.md)

### `gradient_accumulation_kwargs`

Occurrences: 4

Context: ...   accelerator_config='{"split_batches": "True", "gradient_accumulation_kwargs": {"num_steps": 2}}',             )             s...

[View in documentation](test_hf_argparser.py_docs.md)

### `hf_argparser`

Occurrences: 1

Context: ...gumentParser, TrainingArguments from transformers.hf_argparser import make_choice_type_function, string_to_bool ...

[View in documentation](test_hf_argparser.py_docs.md)

### `json`

Occurrences: 4

Context: ...ations under the License.  import argparse import json import os import sys import tempfile import unitt...

[View in documentation](test_hf_argparser.py_docs.md)

### `list_field`

Occurrences: 10

Context: ...ess_than_3_10 = sys.version_info >= (3, 10)   def list_field(default=None, metadata=None):     return field(de...

[View in documentation](test_hf_argparser.py_docs.md)

### `look_for_args_file`

Occurrences: 1

Context: ...mple,) = parser.parse_args_into_dataclasses(args, look_for_args_file=False)         self.assertFalse(example.flag)    ...

[View in documentation](test_hf_argparser.py_docs.md)

### `make_choice_type_function`

Occurrences: 5

Context: ...ngArguments from transformers.hf_argparser import make_choice_type_function, string_to_bool from transformers.testing_utils i...

[View in documentation](test_hf_argparser.py_docs.md)

### `no_baz`

Occurrences: 2

Context: ... be set to False         expected.add_argument("--no_baz", "--no-baz", action="store_false", default=False...

[View in documentation](test_hf_argparser.py_docs.md)

### `num_steps`

Occurrences: 4

Context: ...tches": "True", "gradient_accumulation_kwargs": {"num_steps": 2}}',             )             self.assertEqua...

[View in documentation](test_hf_argparser.py_docs.md)

### `optional_dict_fields`

Occurrences: 5

Context: ...ss_fields__          raw_dict_fields = []         optional_dict_fields = []          for field in fields.values():      ...

[View in documentation](test_hf_argparser.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...        args = TrainingArguments(                 output_dir=tmp_dir,                 accelerator_config='{"sp...

[View in documentation](test_hf_argparser.py_docs.md)

### `parse_args`

Occurrences: 17

Context: ...qual(parser, expected)              args = parser.parse_args([])             self.assertEqual(args, Namespace(...

[View in documentation](test_hf_argparser.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 5

Context: ...uux", "--bar", "0.5"]         (example,) = parser.parse_args_into_dataclasses(args, look_for_args_file=False)         self.asse...

[View in documentation](test_hf_argparser.py_docs.md)

### `parse_dict`

Occurrences: 2

Context: ...g": True,         }          parsed_args = parser.parse_dict(args_dict)[0]         args = BasicExample(**args_...

[View in documentation](test_hf_argparser.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...ict_for_json, f)             parsed_args = parser.parse_json_file(Path(temp_local_path + ".json"))[0]          args...

[View in documentation](test_hf_argparser.py_docs.md)

### `parse_yaml_file`

Occurrences: 1

Context: ...ict_for_yaml, f)             parsed_args = parser.parse_yaml_file(Path(temp_local_path + ".yaml"))[0]         args ...

[View in documentation](test_hf_argparser.py_docs.md)

### `parsed_args`

Occurrences: 6

Context: ...42",             "flag": True,         }          parsed_args = parser.parse_dict(args_dict)[0]         args = ...

[View in documentation](test_hf_argparser.py_docs.md)

### `patch`

Occurrences: 2

Context: ...n, get_args, get_origin from unittest.mock import patch  import yaml  from transformers import HfArgument...

[View in documentation](test_hf_argparser.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport dataclass, field from enum import Enum from pathlib import Path from typing import Literal, Union, ge...

[View in documentation](test_hf_argparser.py_docs.md)

### `raw_dict_fields`

Occurrences: 5

Context: ...      fields = args.__dataclass_fields__          raw_dict_fields = []         optional_dict_fields = []          f...

[View in documentation](test_hf_argparser.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ng_to_bool from transformers.testing_utils import require_torch   # Since Python 3.10, we can use the builtin `|`...

[View in documentation](test_hf_argparser.py_docs.md)

### `required_enum`

Occurrences: 6

Context: ...nt] = field()     required_str: str = field()     required_enum: BasicEnum = field()      def __post_init__(self)...

[View in documentation](test_hf_argparser.py_docs.md)

### `required_list`

Occurrences: 2

Context: ....2, 0.3])   @dataclass class RequiredExample:     required_list: list[int] = field()     required_str: str = fiel...

[View in documentation](test_hf_argparser.py_docs.md)

### `required_str`

Occurrences: 2

Context: ...ample:     required_list: list[int] = field()     required_str: str = field()     required_enum: BasicEnum = fie...

[View in documentation](test_hf_argparser.py_docs.md)

### `split_batches`

Occurrences: 2

Context: ...ir=tmp_dir,                 accelerator_config='{"split_batches": "True", "gradient_accumulation_kwargs": {"num_s...

[View in documentation](test_hf_argparser.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...cted.add_argument("--no_baz", "--no-baz", action="store_false", default=False, dest="baz")         expected.add...

[View in documentation](test_hf_argparser.py_docs.md)

### `string_to_bool`

Occurrences: 6

Context: ...rs.hf_argparser import make_choice_type_function, string_to_bool from transformers.testing_utils import require_to...

[View in documentation](test_hf_argparser.py_docs.md)

### `temp_json`

Occurrences: 1

Context: ...         temp_local_path = os.path.join(tmp_dir, "temp_json")             os.mkdir(temp_local_path)          ...

[View in documentation](test_hf_argparser.py_docs.md)

### `temp_local_path`

Occurrences: 8

Context: ...file.TemporaryDirectory() as tmp_dir:             temp_local_path = os.path.join(tmp_dir, "temp_json")             ...

[View in documentation](test_hf_argparser.py_docs.md)

### `temp_yaml`

Occurrences: 1

Context: ...         temp_local_path = os.path.join(tmp_dir, "temp_yaml")             os.mkdir(temp_local_path)          ...

[View in documentation](test_hf_argparser.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... argparse import json import os import sys import tempfile import unittest from argparse import Namespace fr...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_00_basic`

Occurrences: 1

Context: ..."]              self.assertEqual(xx, yy)      def test_00_basic(self):         parser = HfArgumentParser(BasicExa...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_01_with_default`

Occurrences: 1

Context: ...)         self.assertFalse(example.flag)      def test_01_with_default(self):         parser = HfArgumentParser(WithDefa...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_02_with_default_bool`

Occurrences: 1

Context: ...  self.argparsersEqual(parser, expected)      def test_02_with_default_bool(self):         expected = argparse.ArgumentParser...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_03_with_enum`

Occurrences: 1

Context: ...espace(foo=False, baz=False, opt=False))      def test_03_with_enum(self):         parser = HfArgumentParser(MixedTyp...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_04_with_literal`

Occurrences: 1

Context: ...al(enum_ex.foo, MixedTypeEnum.fourtytwo)      def test_04_with_literal(self):         @dataclass         class LiteralEx...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_05_with_list`

Occurrences: 1

Context: ...)         self.assertEqual(args.foo, 42)      def test_05_with_list(self):         parser = HfArgumentParser(ListExam...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_06_with_optional`

Occurrences: 1

Context: ...=["a", "b", "c"], foo_float=[0.1, 0.7]))      def test_06_with_optional(self):         expected = argparse.ArgumentParser...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_07_with_required`

Occurrences: 1

Context: ...2", ces=["a", "b", "c"], des=[1, 2, 3]))      def test_07_with_required(self):         parser = HfArgumentParser(Required...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_08_with_string_literal_annotation`

Occurrences: 1

Context: ...  self.argparsersEqual(parser, expected)      def test_08_with_string_literal_annotation(self):         parser = HfArgumentParser(StringLi...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_09_parse_dict`

Occurrences: 1

Context: ...  self.argparsersEqual(parser, expected)      def test_09_parse_dict(self):         parser = HfArgumentParser(BasicExa...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_10_parse_dict_extra_key`

Occurrences: 1

Context: ...     self.assertEqual(parsed_args, args)      def test_10_parse_dict_extra_key(self):         parser = HfArgumentParser(BasicExa...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_11_parse_json`

Occurrences: 1

Context: ...dict, args_dict, allow_extra_keys=False)      def test_11_parse_json(self):         parser = HfArgumentParser(BasicExa...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_12_parse_yaml`

Occurrences: 1

Context: ...     self.assertEqual(parsed_args, args)      def test_12_parse_yaml(self):         parser = HfArgumentParser(BasicExa...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_13_valid_dict_annotation`

Occurrences: 1

Context: ...     self.assertEqual(parsed_args, args)      def test_13_valid_dict_annotation(self):         """         Tests to make sure tha...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_14_valid_dict_input_parsing`

Occurrences: 1

Context: ...ELDS`",             )      @require_torch     def test_14_valid_dict_input_parsing(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_15_integration_training_args`

Occurrences: 1

Context: ...ent_accumulation_kwargs["num_steps"], 2)      def test_15_integration_training_args(self):         parser = HfArgumentParser(Training...

[View in documentation](test_hf_argparser.py_docs.md)

### `test_16_cli_input_parsing`

Occurrences: 1

Context: ...ccumulation_kwargs": {"num_steps": 2}}'])     def test_16_cli_input_parsing(self):         parser = HfArgumentParser(Training...

[View in documentation](test_hf_argparser.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...e_type_function, string_to_bool from transformers.testing_utils import require_torch   # Since Python 3.10, we ca...

[View in documentation](test_hf_argparser.py_docs.md)

### `tmp_dir`

Occurrences: 6

Context: ...  }         with tempfile.TemporaryDirectory() as tmp_dir:             temp_local_path = os.path.join(tmp_d...

[View in documentation](test_hf_argparser.py_docs.md)

### `training_args`

Occurrences: 2

Context: ...ser = HfArgumentParser(TrainingArguments)         training_args = parser.parse_args_into_dataclasses()[0]        ...

[View in documentation](test_hf_argparser.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rom unittest.mock import patch  import yaml  from transformers import HfArgumentParser, TrainingArguments from t...

[View in documentation](test_hf_argparser.py_docs.md)

### `transformers.hf_argparser`

Occurrences: 1

Context: ...s import HfArgumentParser, TrainingArguments from transformers.hf_argparser import make_choice_type_function, string_to_bool ...

[View in documentation](test_hf_argparser.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rt make_choice_type_function, string_to_bool from transformers.testing_utils import require_torch   # Since Python 3.10, we ca...

[View in documentation](test_hf_argparser.py_docs.md)

### `typing`

Occurrences: 4

Context: ...om enum import Enum from pathlib import Path from typing import Literal, Union, get_args, get_origin from ...

[View in documentation](test_hf_argparser.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... json import os import sys import tempfile import unittest from argparse import Namespace from dataclasses i...

[View in documentation](test_hf_argparser.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ... import Literal, Union, get_args, get_origin from unittest.mock import patch  import yaml  from transformers impo...

[View in documentation](test_hf_argparser.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...on.org/pep-0604 is_python_no_less_than_3_10 = sys.version_info >= (3, 10)   def list_field(default=None, metadat...

[View in documentation](test_hf_argparser.py_docs.md)

### `yaml`

Occurrences: 4

Context: ...et_origin from unittest.mock import patch  import yaml  from transformers import HfArgumentParser, Train...

[View in documentation](test_hf_argparser.py_docs.md)

