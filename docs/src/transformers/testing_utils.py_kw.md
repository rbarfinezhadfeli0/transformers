# Keywords: testing_utils.py

**File**: `src/transformers/testing_utils.py`
**Keywords extracted**: 766

---

## Keyword Index

### `.utils`

Occurrences: 2

Context: ...AcceleratorState, PartialState     from accelerate.utils.imports import is_fp8_available   if is_pytest_av...

[View in documentation](testing_utils.py_docs.md)

### `AcceleratorState`

Occurrences: 2

Context: ...ate_available():     from accelerate.state import AcceleratorState, PartialState     from accelerate.utils.imports i...

[View in documentation](testing_utils.py_docs.md)

### `AssertionError`

Occurrences: 4

Context: ...      orig_method(*args, **kwargs)         except AssertionError as e:             captured_exception = e         ...

[View in documentation](testing_utils.py_docs.md)

### `AttributeError`

Occurrences: 5

Context: ...e = device_spec_module.DEVICE_NAME         except AttributeError as e:             raise AttributeError("Device sp...

[View in documentation](testing_utils.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...thon     with LoggingLevel(logging.INFO):         AutoModel.from_pretrained("openai-community/gpt2")  # calls...

[View in documentation](testing_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...    with RequestCounter() as counter:         _ = AutoTokenizer.from_pretrained("hf-internal-testing/tiny-random-...

[View in documentation](testing_utils.py_docs.md)

### `BatchNorm`

Occurrences: 1

Context: ...       "LayerNorm",         "GroupNorm",         "BatchNorm",         "RMSNorm",         "BatchNorm2d",      ...

[View in documentation](testing_utils.py_docs.md)

### `BitGroupNormActivation`

Occurrences: 1

Context: ...   "BatchNorm2d",         "BatchNorm1d",         "BitGroupNormActivation",         "WeightStandardizedConv2d",     )     t...

[View in documentation](testing_utils.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...UserDict, defaultdict from collections.abc import Callable, Generator, Iterable, Iterator, Mapping from data...

[View in documentation](testing_utils.py_docs.md)

### `CalledProcessError`

Occurrences: 3

Context: ...)             return output     except subprocess.CalledProcessError as e:         raise SubprocessCallException(     ...

[View in documentation](testing_utils.py_docs.md)

### `CaptureLogger`

Occurrences: 3

Context: ...uper().__init__(out=False, replay=replay)   class CaptureLogger:     """     Context manager to capture `logging`...

[View in documentation](testing_utils.py_docs.md)

### `CaptureStd`

Occurrences: 12

Context: ...               setattr(module, attr, 1.0)   class CaptureStd:     """     Context manager to capture:         ...

[View in documentation](testing_utils.py_docs.md)

### `CaptureStderr`

Occurrences: 2

Context: ...rr only with auto-replay     import sys      with CaptureStderr() as cs:         print("Warning: ", file=sys.stde...

[View in documentation](testing_utils.py_docs.md)

### `CaptureStdout`

Occurrences: 2

Context: ... to capture stdout only with auto-replay     with CaptureStdout() as cs:         print("Secret message")     asse...

[View in documentation](testing_utils.py_docs.md)

### `CompileConfig`

Occurrences: 1

Context: ...e there is no graph break.      After PR #40137, `CompileConfig.fullgraph` is `False` by default, this patch is n...

[View in documentation](testing_utils.py_docs.md)

### `ConnectError`

Occurrences: 1

Context: ...     httpx.ReadTimeout,                     httpx.ConnectError,                     httpx.NetworkError,         ...

[View in documentation](testing_utils.py_docs.md)

### `DeviceProperties`

Occurrences: 8

Context: ...e definition of key used in `Expectations` class. DeviceProperties = tuple[Optional[str], Optional[int], Optional[in...

[View in documentation](testing_utils.py_docs.md)

### `DocTestFinder`

Occurrences: 1

Context: ...em]:         class MockAwareDocTestFinder(doctest.DocTestFinder):             """A hackish doctest finder that ov...

[View in documentation](testing_utils.py_docs.md)

### `DocTestParser`

Occurrences: 2

Context: ...n modified_string   class HfDocTestParser(doctest.DocTestParser):     """     Overwrites the DocTestParser from d...

[View in documentation](testing_utils.py_docs.md)

### `DoctestItem`

Occurrences: 4

Context: ...pathlib import import_path     from pytest import DoctestItem else:     Module = object     DoctestItem = objec...

[View in documentation](testing_utils.py_docs.md)

### `DoctestModule`

Occurrences: 1

Context: ...octestModule(Module):     """     Overwrites the `DoctestModule` of the pytest package to make sure the HFDocTest...

[View in documentation](testing_utils.py_docs.md)

### `Expectations`

Occurrences: 9

Context: ...ynamo.reset()   # Type definition of key used in `Expectations` class. DeviceProperties = tuple[Optional[str], O...

[View in documentation](testing_utils.py_docs.md)

### `ExtendSysPath`

Occurrences: 2

Context: ... https://stackoverflow.com/a/64789046/9201239 def ExtendSysPath(path: Union[str, os.PathLike]) -> Iterator[None]:...

[View in documentation](testing_utils.py_docs.md)

### `ForQuestionAnswering`

Occurrences: 1

Context: ...: "ForCausalLM",     "question_answering_class": "ForQuestionAnswering",     "sequence_classification_class": "ForSequen...

[View in documentation](testing_utils.py_docs.md)

### `ForSequenceClassification`

Occurrences: 1

Context: ...Answering",     "sequence_classification_class": "ForSequenceClassification",     "token_classification_class": "ForTokenClas...

[View in documentation](testing_utils.py_docs.md)

### `ForTokenClassification`

Occurrences: 1

Context: ...assification",     "token_classification_class": "ForTokenClassification", }   if is_torch_available():     import torch  ...

[View in documentation](testing_utils.py_docs.md)

### `FrameSummary`

Occurrences: 1

Context: ...raceback.StackSummary` with each element of type `FrameSummary`     stack = traceback.extract_stack()     # The ...

[View in documentation](testing_utils.py_docs.md)

### `FuXi`

Occurrences: 1

Context: ...eckpoint function, see https://github.com/NetEase-FuXi/EETQ/issues/34.                 # TODO: Remove on...

[View in documentation](testing_utils.py_docs.md)

### `FunctionType`

Occurrences: 1

Context: ... attr_name)             if isinstance(attr, types.FunctionType):                 if getattr(attr, "__require_rea...

[View in documentation](testing_utils.py_docs.md)

### `GaLore`

Occurrences: 5

Context: ...   """     Decorator marking a test that requires GaLore. These tests are skipped when GaLore isn't instal...

[View in documentation](testing_utils.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...   target_names = (         "LayerNorm",         "GroupNorm",         "BatchNorm",         "RMSNorm",        ...

[View in documentation](testing_utils.py_docs.md)

### `HfDocTestParser`

Occurrences: 2

Context: ...n(codeblocks)      return modified_string   class HfDocTestParser(doctest.DocTestParser):     """     Overwrites th...

[View in documentation](testing_utils.py_docs.md)

### `HfDoctestModule`

Occurrences: 1

Context: ...       return super().parse(string, name)   class HfDoctestModule(Module):     """     Overwrites the `DoctestModul...

[View in documentation](testing_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](testing_utils.py_docs.md)

### `ImportError`

Occurrences: 5

Context: ...ency on pytest in the main library         except ImportError:             return test_case         else:      ...

[View in documentation](testing_utils.py_docs.md)

### `JoinableQueue`

Occurrences: 1

Context: ...input_queue = ctx.Queue(1)     output_queue = ctx.JoinableQueue(1)      # We can't send `unittest.TestCase` to th...

[View in documentation](testing_utils.py_docs.md)

### `KeyError`

Occurrences: 3

Context: ...  try:         value = os.environ[key]     except KeyError:         # KEY isn't set, default to `default`.  ...

[View in documentation](testing_utils.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...t from its config.)     target_names = (         "LayerNorm",         "GroupNorm",         "BatchNorm",      ...

[View in documentation](testing_utils.py_docs.md)

### `LoggingLevel`

Occurrences: 2

Context: ...d: {self.out}\n"   @contextlib.contextmanager def LoggingLevel(level):     """     This is a context manager to ...

[View in documentation](testing_utils.py_docs.md)

### `MISSING`

Occurrences: 3

Context: ...erable, Iterator, Mapping from dataclasses import MISSING, fields from functools import cache, wraps from i...

[View in documentation](testing_utils.py_docs.md)

### `MockAwareDocTestFinder`

Occurrences: 2

Context: ...ect(self) -> Iterable[DoctestItem]:         class MockAwareDocTestFinder(doctest.DocTestFinder):             """A hackish ...

[View in documentation](testing_utils.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 2

Context: ...= importlib.import_module(backend)         except ModuleNotFoundError as e:             raise ModuleNotFoundError(     ...

[View in documentation](testing_utils.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...aptures errors as necessary."""     with tempfile.NamedTemporaryFile(mode="w+", suffix=".py") as tmp:         tmp.writ...

[View in documentation](testing_utils.py_docs.md)

### `NetEase`

Occurrences: 1

Context: ...shard_checkpoint function, see https://github.com/NetEase-FuXi/EETQ/issues/34.                 # TODO: Remo...

[View in documentation](testing_utils.py_docs.md)

### `NetworkError`

Occurrences: 1

Context: ...    httpx.ConnectError,                     httpx.NetworkError,                 ) as err:                     lo...

[View in documentation](testing_utils.py_docs.md)

### `NeuronCore`

Occurrences: 2

Context: ...   """     Decorator marking a test that requires NeuronCore (in PyTorch).     """     return unittest.skipUnl...

[View in documentation](testing_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ... return test_func(*args, **kwargs)         except NotImplementedError as e:             raise unittest.SkipTest(f"Test ...

[View in documentation](testing_utils.py_docs.md)

### `PackedDeviceProperties`

Occurrences: 5

Context: ...es creating instances of `Expectations` smoother. PackedDeviceProperties = tuple[Optional[str], Union[None, int, tuple[int...

[View in documentation](testing_utils.py_docs.md)

### `PartialState`

Occurrences: 2

Context: ...   from accelerate.state import AcceleratorState, PartialState     from accelerate.utils.imports import is_fp8_a...

[View in documentation](testing_utils.py_docs.md)

### `Path`

Occurrences: 7

Context: ...wraps from io import StringIO from pathlib import Path from typing import Any, Optional, Union from unit...

[View in documentation](testing_utils.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...046/9201239 def ExtendSysPath(path: Union[str, os.PathLike]) -> Iterator[None]:     """     Temporary add gi...

[View in documentation](testing_utils.py_docs.md)

### `PyTesseract`

Occurrences: 3

Context: ...   """     Decorator marking a test that requires PyTesseract. These tests are skipped when PyTesseract isn't i...

[View in documentation](testing_utils.py_docs.md)

### `PyTorch`

Occurrences: 44

Context: ...   """     Decorator marking a test that requires PyTorch.      These tests are skipped when PyTorch isn't ...

[View in documentation](testing_utils.py_docs.md)

### `ReadTimeout`

Occurrences: 1

Context: ...httpx.TimeoutException,                     httpx.ReadTimeout,                     httpx.ConnectError,         ...

[View in documentation](testing_utils.py_docs.md)

### `RepoUrl`

Occurrences: 1

Context: ...Create a temporary Hub repository and return its `RepoUrl` object. This is similar to     `tempfile.Tempora...

[View in documentation](testing_utils.py_docs.md)

### `RequestCounter`

Occurrences: 2

Context: ...\n\n{e.output.decode()}"         ) from e   class RequestCounter:     """     Helper class that will count all req...

[View in documentation](testing_utils.py_docs.md)

### `RequestError`

Occurrences: 1

Context: ...       httpx.HTTPError,                     httpx.RequestError,                     httpx.TimeoutException,     ...

[View in documentation](testing_utils.py_docs.md)

### `RuntimeError`

Occurrences: 4

Context: ...    _ = torch.device(torch_device)         except RuntimeError as e:             raise RuntimeError(            ...

[View in documentation](testing_utils.py_docs.md)

### `SentencePiece`

Occurrences: 7

Context: ...hat requires g2p_en. These tests are skipped when SentencePiece isn't installed.     """     return unittest.skip...

[View in documentation](testing_utils.py_docs.md)

### `SkipTest`

Occurrences: 1

Context: ...ImplementedError as e:             raise unittest.SkipTest(f"Test skipped due to NotImplementedError: {e}") ...

[View in documentation](testing_utils.py_docs.md)

### `Source`

Occurrences: 4

Context: ...: off     _EXAMPLE_RE = re.compile(r'''         # Source consists of a PS1 line followed by zero or more P...

[View in documentation](testing_utils.py_docs.md)

### `SpaCy`

Occurrences: 2

Context: ...   """     Decorator marking a test that requires SpaCy. These tests are skipped when SpaCy isn't install...

[View in documentation](testing_utils.py_docs.md)

### `StackSummary`

Occurrences: 1

Context: ...ig_method"]      # An iterable of type `traceback.StackSummary` with each element of type `FrameSummary`     sta...

[View in documentation](testing_utils.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...   self.io = StringIO()         self.sh = logging.StreamHandler(self.io)         self.out = ""      def __enter__...

[View in documentation](testing_utils.py_docs.md)

### `StringIO`

Occurrences: 4

Context: ...from functools import cache, wraps from io import StringIO from pathlib import Path from typing import Any, ...

[View in documentation](testing_utils.py_docs.md)

### `SubprocessCallException`

Occurrences: 2

Context: ...or message is received when running scripts class SubprocessCallException(Exception):     pass   def run_command(command: l...

[View in documentation](testing_utils.py_docs.md)

### `SyntaxError`

Occurrences: 1

Context: ... arg_name              return result      except (SyntaxError, AttributeError) as e:         print(f"Error pars...

[View in documentation](testing_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...RepoUrl` object. This is similar to     `tempfile.TemporaryDirectory` and can be used as a context manager. For exampl...

[View in documentation](testing_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 3

Context: ...formers_logging.set_verbosity(orig_level)   class TemporaryHubRepo:     """Create a temporary Hub repository and ret...

[View in documentation](testing_utils.py_docs.md)

### `TestCase`

Occurrences: 19

Context: ...if len(args) > 0 and isinstance(args[0], unittest.TestCase):                         return test_case(*args[...

[View in documentation](testing_utils.py_docs.md)

### `TestCasePlus`

Occurrences: 1

Context: ...   finally:         sys.path.remove(path)   class TestCasePlus(unittest.TestCase):     """     This class extend...

[View in documentation](testing_utils.py_docs.md)

### `TikToken`

Occurrences: 3

Context: ...   """     Decorator marking a test that requires TikToken. These tests are skipped when TikToken isn't inst...

[View in documentation](testing_utils.py_docs.md)

### `TimeoutException`

Occurrences: 1

Context: ...    httpx.RequestError,                     httpx.TimeoutException,                     httpx.ReadTimeout,          ...

[View in documentation](testing_utils.py_docs.md)

### `TracebackType`

Occurrences: 1

Context: ... in reversed(captured_frames):         tb = types.TracebackType(tb_next, frame_info.frame, frame_info.frame.f_las...

[View in documentation](testing_utils.py_docs.md)

### `Trainer`

Occurrences: 2

Context: ...ackaging import version  from transformers import Trainer from transformers import logging as transformers_...

[View in documentation](testing_utils.py_docs.md)

### `UserDict`

Occurrences: 2

Context: ...ort types import unittest from collections import UserDict, defaultdict from collections.abc import Callable...

[View in documentation](testing_utils.py_docs.md)

### `ValueError`

Occurrences: 17

Context: ...         _value = strtobool(value)         except ValueError:             # More values are supported, but let...

[View in documentation](testing_utils.py_docs.md)

### `_COMMON_MODEL_NAMES_MAP`

Occurrences: 1

Context: ...he common model classes from the base model class _COMMON_MODEL_NAMES_MAP = {     "config_class": "Config",     "causal_lm_...

[View in documentation](testing_utils.py_docs.md)

### `_RunOutput`

Occurrences: 5

Context: ...a/59041913/9201239 import asyncio  # noqa   class _RunOutput:     def __init__(self, returncode, stdout, stder...

[View in documentation](testing_utils.py_docs.md)

### `__enter__`

Occurrences: 4

Context: ...       self.err = "not capturing stderr"      def __enter__(self):         if self.out_buf:             self....

[View in documentation](testing_utils.py_docs.md)

### `__exit__`

Occurrences: 4

Context: ...derr = self.err_buf          return self      def __exit__(self, *exc):         if self.out_buf:            ...

[View in documentation](testing_utils.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...       break         self.patcher.stop()      def __getitem__(self, key: str) -> int:         return self._coun...

[View in documentation](testing_utils.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...   assert "message" in cs.out     ```"""      def __init__(self, out=True, err=True, replay=True):         s...

[View in documentation](testing_utils.py_docs.md)

### `__repr__`

Occurrences: 3

Context: ...aptured)             self.err = captured      def __repr__(self):         msg = ""         if self.out_buf: ...

[View in documentation](testing_utils.py_docs.md)

### `_device_agnostic_dispatch`

Occurrences: 10

Context: ... name=test.name, runner=runner, dtest=test)   def _device_agnostic_dispatch(device: str, dispatch_table: dict[str, Callable],...

[View in documentation](testing_utils.py_docs.md)

### `_find`

Occurrences: 2

Context: ... source_lines,                 )              def _find(self, tests, obj, name, module, source_lines, glo...

[View in documentation](testing_utils.py_docs.md)

### `_find_lineno`

Occurrences: 2

Context: ...n.org/issue25532             """              def _find_lineno(self, obj, source_lines):                 """Doct...

[View in documentation](testing_utils.py_docs.md)

### `_format_py_obj`

Occurrences: 5

Context: ...sitional_args"][arg_pos]          arg_value_str = _format_py_obj(arg_value)         arg_info[arg_name] = {"arg_exp...

[View in documentation](testing_utils.py_docs.md)

### `_format_tensor`

Occurrences: 3

Context: ... following error was captured: {e.stderr}")   def _format_tensor(t, indent_level=0, sci_mode=None):     """Format ...

[View in documentation](testing_utils.py_docs.md)

### `_get_call_arguments`

Occurrences: 2

Context: ...ller_code_context,         test_info,     )   def _get_call_arguments(code_context):     """     Analyze the positional...

[View in documentation](testing_utils.py_docs.md)

### `_get_test_info`

Occurrences: 3

Context: ... **kwargs)          torch.compile = patched   def _get_test_info():     """     Collect some information about the...

[View in documentation](testing_utils.py_docs.md)

### `_parse_call_info`

Occurrences: 13

Context: ...etattr(module_or_class, attr_name, patched)   def _parse_call_info(func, args, kwargs, call_argument_expressions, ta...

[View in documentation](testing_utils.py_docs.md)

### `_patch_with_call_info`

Occurrences: 15

Context: ...ctions/methods refer to the `patched` defined in `_patch_with_call_info`, which is applied to     `torch.testing.assert_c...

[View in documentation](testing_utils.py_docs.md)

### `_patched_tearDown`

Occurrences: 7

Context: ...info}\n\n{'=' * 120}\n\n")      return info   def _patched_tearDown(self, *args, **kwargs):     """Used to report a t...

[View in documentation](testing_utils.py_docs.md)

### `_prepare_debugging_info`

Occurrences: 2

Context: ...int(f"Error parsing: {e}")      return None   def _prepare_debugging_info(test_info, info):     """Combine the information ...

[View in documentation](testing_utils.py_docs.md)

### `_pytest._code.source`

Occurrences: 1

Context: ...ode context in the test function/method.     from _pytest._code.source import Source      with open(actual_test_file) as...

[View in documentation](testing_utils.py_docs.md)

### `_pytest.config`

Occurrences: 1

Context: ...st-`     plugins and interfere.      """     from _pytest.config import create_terminal_writer      if not len(id)...

[View in documentation](testing_utils.py_docs.md)

### `_pytest.doctest`

Occurrences: 1

Context: ...p8_available   if is_pytest_available():     from _pytest.doctest import (         Module,         _get_checker,   ...

[View in documentation](testing_utils.py_docs.md)

### `_pytest.outcomes`

Occurrences: 1

Context: ...ck_aware,         get_optionflags,     )     from _pytest.outcomes import skip     from _pytest.pathlib import impor...

[View in documentation](testing_utils.py_docs.md)

### `_pytest.pathlib`

Occurrences: 1

Context: ... )     from _pytest.outcomes import skip     from _pytest.pathlib import import_path     from pytest import Doctest...

[View in documentation](testing_utils.py_docs.md)

### `_quote_string`

Occurrences: 2

Context: ...intoptions(sci_mode=None)      return t_str   def _quote_string(s):     """Given a string `s`, return a python li...

[View in documentation](testing_utils.py_docs.md)

### `_read_stream`

Occurrences: 3

Context: ...= stdout         self.stderr = stderr   async def _read_stream(stream, callback):     while True:         line =...

[View in documentation](testing_utils.py_docs.md)

### `_stream_subprocess`

Occurrences: 2

Context: ...line)         else:             break   async def _stream_subprocess(cmd, env=None, stdin=None, timeout=None, quiet=Fa...

[View in documentation](testing_utils.py_docs.md)

### `accelerate.state`

Occurrences: 1

Context: ...obool, )   if is_accelerate_available():     from accelerate.state import AcceleratorState, PartialState     from ac...

[View in documentation](testing_utils.py_docs.md)

### `accelerate.utils.imports`

Occurrences: 1

Context: ...te import AcceleratorState, PartialState     from accelerate.utils.imports import is_fp8_available   if is_pytest_available(...

[View in documentation](testing_utils.py_docs.md)

### `actual_test_file`

Occurrences: 4

Context: ... from the top frame to the most recent frame      actual_test_file, _actual_test_class = test_file, test_class     t...

[View in documentation](testing_utils.py_docs.md)

### `all_field_names`

Occurrences: 3

Context: ...   missing_keys = []     unexpected_keys = []     all_field_names = {field.name for field in fields(hub_spec)}     ...

[View in documentation](testing_utils.py_docs.md)

### `append_path`

Occurrences: 5

Context: ...()     else:         return 0   def get_tests_dir(append_path=None):     """     Args:         append_path: opt...

[View in documentation](testing_utils.py_docs.md)

### `apply_print_resets`

Occurrences: 3

Context: ... handle a single string or a multiline buffer def apply_print_resets(buf):     return re.sub(r"^.*\r", "", buf, 0, re....

[View in documentation](testing_utils.py_docs.md)

### `apply_skip_if_not_implemented`

Occurrences: 1

Context: ...ImplementedError: {e}")      return wrapper   def apply_skip_if_not_implemented(cls):     """     Class decorator to apply @skip_...

[View in documentation](testing_utils.py_docs.md)

### `arch`

Occurrences: 4

Context: ...arking a test that requires Ampere or a newer GPU arch, cuda>=11 and torch>=1.7."""     return unittest....

[View in documentation](testing_utils.py_docs.md)

### `are_deterministic_algorithms_enabled`

Occurrences: 1

Context: ...u_available():             original_state = torch.are_deterministic_algorithms_enabled()             try:                 torch.use_dete...

[View in documentation](testing_utils.py_docs.md)

### `arg_expr`

Occurrences: 7

Context: ...         arg_value = kwargs[arg_name]             arg_expr = call_argument_expressions["keyword_args"][arg_n...

[View in documentation](testing_utils.py_docs.md)

### `arg_info`

Occurrences: 5

Context: ...x, param_name in enumerate(signature_names)}      arg_info = {}     for arg_name in target_args:         if ...

[View in documentation](testing_utils.py_docs.md)

### `arg_name`

Occurrences: 14

Context: ...       for arg in call_node.args:                 arg_name = get_argument_name(arg)                 result["...

[View in documentation](testing_utils.py_docs.md)

### `arg_pos`

Occurrences: 3

Context: ...eyword_args"][arg_name]         else:             arg_pos = param_position_mapping[arg_name]             ar...

[View in documentation](testing_utils.py_docs.md)

### `arg_value`

Occurrences: 3

Context: ..._args:         if arg_name in kwargs:             arg_value = kwargs[arg_name]             arg_expr = call_ar...

[View in documentation](testing_utils.py_docs.md)

### `arg_value_str`

Occurrences: 6

Context: ..._expressions["positional_args"][arg_pos]          arg_value_str = _format_py_obj(arg_value)         arg_info[arg_...

[View in documentation](testing_utils.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...all_info`, which is applied to     `torch.testing.assert_close` and `unittest.case.TestCase.assertEqual`.      T...

[View in documentation](testing_utils.py_docs.md)

### `assert_screenout`

Occurrences: 1

Context: ... re.sub(r"^.*\r", "", buf, 0, re.MULTILINE)   def assert_screenout(out, what):     out_pr = apply_print_resets(out)....

[View in documentation](testing_utils.py_docs.md)

### `asyncio`

Occurrences: 11

Context: ...tps://stackoverflow.com/a/59041913/9201239 import asyncio  # noqa   class _RunOutput:     def __init__(self...

[View in documentation](testing_utils.py_docs.md)

### `attr_name`

Occurrences: 11

Context: ..._implemented to all test methods.     """     for attr_name in dir(cls):         if attr_name.startswith("tes...

[View in documentation](testing_utils.py_docs.md)

### `attribute_name`

Occurrences: 3

Context: ...ng_from_spec(device_fn_dict: dict[str, Callable], attribute_name: str):             try:                 # Try to ...

[View in documentation](testing_utils.py_docs.md)

### `audio_encoder`

Occurrences: 1

Context: ...["text_config", "vision_config", "text_encoder", "audio_encoder", "decoder"]     for attr in attrs:         if ha...

[View in documentation](testing_utils.py_docs.md)

### `auto_awq`

Occurrences: 1

Context: ...re_auto_awq(test_case):     """     Decorator for auto_awq dependency     """     return unittest.skipUnless...

[View in documentation](testing_utils.py_docs.md)

### `auto_gptq`

Occurrences: 1

Context: ...equire_gptq(test_case):     """     Decorator for auto_gptq dependency     """     return unittest.skipUnless...

[View in documentation](testing_utils.py_docs.md)

### `auto_round`

Occurrences: 1

Context: ..._auto_round(test_case):     """     Decorator for auto_round dependency     """     return unittest.skipUnless...

[View in documentation](testing_utils.py_docs.md)

### `backend_device_count`

Occurrences: 4

Context: ...orch")(test_case)      return unittest.skipUnless(backend_device_count(torch_device) > 1, "test requires multiple accele...

[View in documentation](testing_utils.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...dispatch(device, BACKEND_MANUAL_SEED, seed)   def backend_empty_cache(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `backend_manual_seed`

Occurrences: 1

Context: ...VICE_COUNT["xla"] = torch.cuda.device_count   def backend_manual_seed(device: str, seed: int):     return _device_agnos...

[View in documentation](testing_utils.py_docs.md)

### `backend_max_memory_allocated`

Occurrences: 1

Context: ...ch(device, BACKEND_RESET_PEAK_MEMORY_STATS)   def backend_max_memory_allocated(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `backend_memory_allocated`

Occurrences: 1

Context: ...patch(device, BACKEND_MAX_MEMORY_ALLOCATED)   def backend_memory_allocated(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `backend_reset_max_memory_allocated`

Occurrences: 1

Context: ...stic_dispatch(device, BACKEND_DEVICE_COUNT)   def backend_reset_max_memory_allocated(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `backend_reset_peak_memory_stats`

Occurrences: 1

Context: ...device, BACKEND_RESET_MAX_MEMORY_ALLOCATED)   def backend_reset_peak_memory_stats(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `backend_synchronize`

Occurrences: 1

Context: ..._dispatch(device, BACKEND_MEMORY_ALLOCATED)   def backend_synchronize(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `backend_torch_accelerator_module`

Occurrences: 1

Context: ...ostic_dispatch(device, BACKEND_SYNCHRONIZE)   def backend_torch_accelerator_module(device: str):     return _device_agnostic_dispatc...

[View in documentation](testing_utils.py_docs.md)

### `base_version`

Occurrences: 1

Context: ...sion.parse(importlib.metadata.version("torchao")).base_version         ) >= version.parse(torchao_version)      ...

[View in documentation](testing_utils.py_docs.md)

### `batch_norm_eps`

Occurrences: 1

Context: ..._epsilon",         "layer_norm_epsilon",         "batch_norm_eps",     ]     for target_attr in target_attrs:     ...

[View in documentation](testing_utils.py_docs.md)

### `buf_not_fit_into_one_line`

Occurrences: 2

Context: ...      if not should_finalize_buf:                 buf_not_fit_into_one_line = len(f"{' ' * (4 * (indent + 1))}") + len(", ".j...

[View in documentation](testing_utils.py_docs.md)

### `cache`

Occurrences: 14

Context: ...sses import MISSING, fields from functools import cache, wraps from io import StringIO from pathlib impor...

[View in documentation](testing_utils.py_docs.md)

### `call_args_list`

Occurrences: 2

Context: ..., **kwargs) -> None:         assert len(self.mock.call_args_list) == len(self._extra_info)         for thread_id, ...

[View in documentation](testing_utils.py_docs.md)

### `call_argument_expressions`

Occurrences: 8

Context: ...d.__module__}.{orig_method.__name__}"             call_argument_expressions = _get_call_arguments(caller_code_context)       ...

[View in documentation](testing_utils.py_docs.md)

### `call_node`

Occurrences: 4

Context: ...   assert isinstance(tree.body, ast.Call)         call_node = tree.body          if call_node:             re...

[View in documentation](testing_utils.py_docs.md)

### `caller__file__`

Occurrences: 2

Context: ...    """     # this function caller's __file__     caller__file__ = inspect.stack()[1][1]     tests_dir = os.path.a...

[View in documentation](testing_utils.py_docs.md)

### `caller_code_context`

Occurrences: 5

Context: ... s = fp.read()         source = Source(s)         caller_code_context = "\n".join(source.getstatement(caller_lineno - 1...

[View in documentation](testing_utils.py_docs.md)

### `caller_frame`

Occurrences: 4

Context: ...ich calls `the original method being patched`     caller_frame = None     # From the most inner (i.e. recent) fr...

[View in documentation](testing_utils.py_docs.md)

### `caller_lineno`

Occurrences: 5

Context: ...path = os.path.relpath(caller_frame.filename)     caller_lineno = caller_frame.lineno      test_lineno = line_num...

[View in documentation](testing_utils.py_docs.md)

### `caller_path`

Occurrences: 5

Context: ...frame.line:             caller_frame = frame      caller_path = os.path.relpath(caller_frame.filename)     call...

[View in documentation](testing_utils.py_docs.md)

### `capture_output`

Occurrences: 2

Context: ...     subprocess.run(command, env=env, check=True, capture_output=True)             except subprocess.CalledProcess...

[View in documentation](testing_utils.py_docs.md)

### `captured_exception`

Occurrences: 3

Context: ...)         except AssertionError as e:             captured_exception = e             # captured_traceback = e.__traceb...

[View in documentation](testing_utils.py_docs.md)

### `captured_exceptions`

Occurrences: 7

Context: ...test on the terminal? (Maybe not a good idea)     captured_exceptions = captured_failures[0]["exception"]     captured_...

[View in documentation](testing_utils.py_docs.md)

### `captured_failure`

Occurrences: 2

Context: ... raise at the end of the current test             captured_failure = {                 "result": "failed",          ...

[View in documentation](testing_utils.py_docs.md)

### `captured_failures`

Occurrences: 11

Context: ..._method = getattr(self, self._testMethodName)     captured_failures = test_method.__func__.captured_failures[id(test_...

[View in documentation](testing_utils.py_docs.md)

### `captured_frames`

Occurrences: 3

Context: ...the context.     frame_of_patched_obj = None      captured_frames = []     to_capture = False     # From the most o...

[View in documentation](testing_utils.py_docs.md)

### `captured_info`

Occurrences: 2

Context: ....get("_PATCHED_TESTING_METHODS_OUTPUT_DIR", ""), "captured_info.txt")     # TODO (ydshieh): This is not safe when...

[View in documentation](testing_utils.py_docs.md)

### `captured_traceback`

Occurrences: 3

Context: ...xceptions = captured_failures[0]["exception"]     captured_traceback = captured_failures[0]["traceback"]     # Show th...

[View in documentation](testing_utils.py_docs.md)

### `capturued_info`

Occurrences: 3

Context: ...how the cpatured information on the terminal.     capturued_info = [x["info"] for x in captured_failures]     capt...

[View in documentation](testing_utils.py_docs.md)

### `capturued_info_str`

Occurrences: 2

Context: ...info = [x["info"] for x in captured_failures]     capturued_info_str = f"\n\n{'=' * 80}\n\n".join(capturued_info)     ...

[View in documentation](testing_utils.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ..._NAMES_MAP = {     "config_class": "Config",     "causal_lm_class": "ForCausalLM",     "question_answering_class": ...

[View in documentation](testing_utils.py_docs.md)

### `check_device`

Occurrences: 1

Context: ...unittest.skipUnless(is_torch_neuroncore_available(check_device=False), "test requires PyTorch NeuronCore")(     ...

[View in documentation](testing_utils.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 1

Context: ...se Exception(f"Not supported: {type(obj)}")   def check_json_file_has_correct_format(file_path):     with open(file_path) as f:       ...

[View in documentation](testing_utils.py_docs.md)

### `check_output`

Occurrences: 2

Context: ...lse):     """     Runs `command` with `subprocess.check_output` and will potentially return the `stdout`. Will a...

[View in documentation](testing_utils.py_docs.md)

### `cleanup`

Occurrences: 1

Context: ...e KeyError("\n".join(error))   @require_torch def cleanup(device: str, gc_collect=False):     if gc_collect...

[View in documentation](testing_utils.py_docs.md)

### `cmd_exists`

Occurrences: 3

Context: ...(), "test requires pretty_midi")(test_case)   def cmd_exists(cmd):     return shutil.which(cmd) is not None   ...

[View in documentation](testing_utils.py_docs.md)

### `cmd_str`

Occurrences: 3

Context: ...meout=timeout, quiet=quiet, echo=echo)     )      cmd_str = " ".join(cmd)     if result.returncode > 0:    ...

[View in documentation](testing_utils.py_docs.md)

### `co_name`

Occurrences: 1

Context: ...ust.         elif "patched" == frame.frame.f_code.co_name:             frame_of_patched_obj = frame        ...

[View in documentation](testing_utils.py_docs.md)

### `code_context`

Occurrences: 6

Context: ...       test_info,     )   def _get_call_arguments(code_context):     """     Analyze the positional and keyword ...

[View in documentation](testing_utils.py_docs.md)

### `codeblock_pattern`

Occurrences: 2

Context: ...doctest will be run for     `string`.     """     codeblock_pattern = r"(```(?:python|py)\s*\n\s*>>> )(.*?```)"     c...

[View in documentation](testing_utils.py_docs.md)

### `collect`

Occurrences: 5

Context: ...used when discovering     tests.     """      def collect(self) -> Iterable[DoctestItem]:         class Moc...

[View in documentation](testing_utils.py_docs.md)

### `collections`

Occurrences: 4

Context: ...limitations under the License.  import ast import collections import contextlib import copy import doctest impo...

[View in documentation](testing_utils.py_docs.md)

### `collections.abc`

Occurrences: 2

Context: ...rom collections import UserDict, defaultdict from collections.abc import Callable, Generator, Iterable, Iterator, M...

[View in documentation](testing_utils.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 1

Context: ...ec(BACKEND_DEVICE_COUNT, "DEVICE_COUNT_FN")   def compare_pipeline_output_to_hub_spec(output, hub_spec):     missing_keys = []     unex...

[View in documentation](testing_utils.py_docs.md)

### `compressed_tensors`

Occurrences: 2

Context: ...sed_tensors(test_case):     """     Decorator for compressed_tensors dependency     """     return unittest.skipUnless...

[View in documentation](testing_utils.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...base model class _COMMON_MODEL_NAMES_MAP = {     "config_class": "Config",     "causal_lm_class": "ForCausalLM",...

[View in documentation](testing_utils.py_docs.md)

### `contextlib`

Occurrences: 5

Context: ...he License.  import ast import collections import contextlib import copy import doctest import functools impor...

[View in documentation](testing_utils.py_docs.md)

### `continue_on_failure`

Occurrences: 1

Context: ...,             checker=_get_checker(),             continue_on_failure=_get_continue_on_failure(self.config),         ) ...

[View in documentation](testing_utils.py_docs.md)

### `copy`

Occurrences: 7

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](testing_utils.py_docs.md)

### `correct_torchao_version`

Occurrences: 2

Context: ...o_version):     def decorator(test_case):         correct_torchao_version = is_torchao_available() and version.parse(      ...

[View in documentation](testing_utils.py_docs.md)

### `could_use_one_line`

Occurrences: 4

Context: ...n form a one-line representation of `obj`         could_use_one_line = no_new_line_in_elements          # if mode == "...

[View in documentation](testing_utils.py_docs.md)

### `create_circleci_config`

Occurrences: 1

Context: ... `FLAKY_TEST_FAILURE_PATTERNS`     (in `.circleci/create_circleci_config.py`), it will be rerun. If you find a recurrent p...

[View in documentation](testing_utils.py_docs.md)

### `create_repo`

Occurrences: 2

Context: ... httpx import urllib3 from huggingface_hub import create_repo, delete_repo from packaging import version  from ...

[View in documentation](testing_utils.py_docs.md)

### `create_subprocess_exec`

Occurrences: 1

Context: ...Running: ", " ".join(cmd))      p = await asyncio.create_subprocess_exec(         cmd[0],         *cmd[1:],         stdin=...

[View in documentation](testing_utils.py_docs.md)

### `create_task`

Occurrences: 2

Context: ...await asyncio.wait(         [             asyncio.create_task(_read_stream(p.stdout, lambda l: tee(l, out, sys....

[View in documentation](testing_utils.py_docs.md)

### `create_terminal_writer`

Occurrences: 9

Context: ...nterfere.      """     from _pytest.config import create_terminal_writer      if not len(id):         id = "tests"      co...

[View in documentation](testing_utils.py_docs.md)

### `current_type`

Occurrences: 5

Context: ...new line             prev_type = None             current_type = type(obj[idx]) if type(obj) is not dict else ty...

[View in documentation](testing_utils.py_docs.md)

### `custom_tokenizers`

Occurrences: 1

Context: ...ip_if_not_implemented(attr))     return cls   def custom_tokenizers(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...able, Generator, Iterable, Iterator, Mapping from dataclasses import MISSING, fields from functools import cach...

[View in documentation](testing_utils.py_docs.md)

### `decorator`

Occurrences: 15

Context: ...y_skip_if_not_implemented(cls):     """     Class decorator to apply @skip_if_not_implemented to all test met...

[View in documentation](testing_utils.py_docs.md)

### `delete_repo`

Occurrences: 2

Context: ... urllib3 from huggingface_hub import create_repo, delete_repo from packaging import version  from transformers ...

[View in documentation](testing_utils.py_docs.md)

### `device`

Occurrences: 51

Context: ...less(is_torch_xpu_available(), "test requires XPU device")(test_case)   def require_non_xpu(test_case):   ...

[View in documentation](testing_utils.py_docs.md)

### `device_architecture`

Occurrences: 1

Context: ...ob/sycl/sycl/include/sycl/ext/oneapi/experimental/device_architecture.def         arch = torch.xpu.get_device_capabilit...

[View in documentation](testing_utils.py_docs.md)

### `device_count`

Occurrences: 13

Context: ... torch      return unittest.skipUnless(torch.cuda.device_count() > 1, "test requires multiple CUDA GPUs")(test_c...

[View in documentation](testing_utils.py_docs.md)

### `device_fn_dict`

Occurrences: 3

Context: ...device_name          def update_mapping_from_spec(device_fn_dict: dict[str, Callable], attribute_name: str):      ...

[View in documentation](testing_utils.py_docs.md)

### `device_name`

Occurrences: 4

Context: ...oesn't, terminate early.         try:             device_name = device_spec_module.DEVICE_NAME         except A...

[View in documentation](testing_utils.py_docs.md)

### `device_spec_dir`

Occurrences: 2

Context: ...we are importing a         # python file.         device_spec_dir, _ = os.path.split(os.path.realpath(device_spec_p...

[View in documentation](testing_utils.py_docs.md)

### `device_spec_module`

Occurrences: 3

Context: ...e! Received '{device_spec_path}") from e          device_spec_module = importlib.import_module(import_name)          #...

[View in documentation](testing_utils.py_docs.md)

### `device_spec_path`

Occurrences: 8

Context: ...SFORMERS_TEST_DEVICE_SPEC" in os.environ:         device_spec_path = os.environ["TRANSFORMERS_TEST_DEVICE_SPEC"]    ...

[View in documentation](testing_utils.py_docs.md)

### `device_type`

Occurrences: 9

Context: ... None:         return get_device_properties()     device_type, major_minor = properties     if major_minor is N...

[View in documentation](testing_utils.py_docs.md)

### `dispatch_table`

Occurrences: 6

Context: ...est)   def _device_agnostic_dispatch(device: str, dispatch_table: dict[str, Callable], *args, **kwargs):     if de...

[View in documentation](testing_utils.py_docs.md)

### `doctest`

Occurrences: 14

Context: ... collections import contextlib import copy import doctest import functools import gc import importlib impor...

[View in documentation](testing_utils.py_docs.md)

### `doctest_ignore_import_errors`

Occurrences: 1

Context: ...rtError:                 if self.config.getvalue("doctest_ignore_import_errors"):                     skip("unable to import mod...

[View in documentation](testing_utils.py_docs.md)

### `durations_min`

Occurrences: 3

Context: ...report_files["durations"], "w") as f:             durations_min = 0.05  # sec             f.write("slowest durati...

[View in documentation](testing_utils.py_docs.md)

### `eetq`

Occurrences: 4

Context: ...   """     Decorator marking a test that requires eetq     """     eetq_available = is_eetq_available() ...

[View in documentation](testing_utils.py_docs.md)

### `eetq_available`

Occurrences: 4

Context: ...tor marking a test that requires eetq     """     eetq_available = is_eetq_available()     if eetq_available:     ...

[View in documentation](testing_utils.py_docs.md)

### `element_strings`

Occurrences: 4

Context: ...     output = f"{' ' * 4 * indent}{p1}\n"         element_strings = [f"{' ' * (4 * (indent + 1))}" + ", ".join(buf)...

[View in documentation](testing_utils.py_docs.md)

### `element_types`

Occurrences: 7

Context: ...              # get all types                     element_types = []                     if type(obj) is dict:   ...

[View in documentation](testing_utils.py_docs.md)

### `elements_without_indent`

Occurrences: 5

Context: ...p2 = parenthesis[obj.__class__.__name__]          elements_without_indent = []         if isinstance(obj, dict):           ...

[View in documentation](testing_utils.py_docs.md)

### `empty_cache`

Occurrences: 5

Context: ...ACKEND_EMPTY_CACHE = {         "cuda": torch.cuda.empty_cache,         "cpu": None,         "default": None,   ...

[View in documentation](testing_utils.py_docs.md)

### `enhanced_exception`

Occurrences: 4

Context: ...reate new exception with enhanced message         enhanced_exception = type(captured_exceptions)(enhanced_message)    ...

[View in documentation](testing_utils.py_docs.md)

### `enhanced_message`

Occurrences: 2

Context: ...ed failures     if regular_failures_info:         enhanced_message = f"""{str(captured_exceptions)}  {"=" * 80} Hand...

[View in documentation](testing_utils.py_docs.md)

### `err_buf`

Occurrences: 7

Context: ...pturing stdout"          if err:             self.err_buf = StringIO()             self.err = "error: Captu...

[View in documentation](testing_utils.py_docs.md)

### `err_old`

Occurrences: 2

Context: ...ut_buf          if self.err_buf:             self.err_old = sys.stderr             sys.stderr = self.err_bu...

[View in documentation](testing_utils.py_docs.md)

### `error_entry`

Occurrences: 2

Context: ...hasattr(self, "_outcome") and errors:         for error_entry in errors:             test_instance, (exc_type, ...

[View in documentation](testing_utils.py_docs.md)

### `evaluate_side_effect_factory`

Occurrences: 1

Context: ...ining_values[1]      return steps_per_epoch   def evaluate_side_effect_factory(     side_effect_values: list[dict[str, float]], ...

[View in documentation](testing_utils.py_docs.md)

### `examples_dir`

Occurrences: 2

Context: ...the directory of the `tests` test suite        - `examples_dir` - the directory of the `examples` test suite    ...

[View in documentation](testing_utils.py_docs.md)

### `examples_dir_str`

Occurrences: 3

Context: ..._file_dir_str`        - `tests_dir_str`        - `examples_dir_str`        - `repo_root_dir_str`        - `src_dir_s...

[View in documentation](testing_utils.py_docs.md)

### `exc_obj`

Occurrences: 2

Context: ... in errors:             test_instance, (exc_type, exc_obj, exc_tb) = error_entry             # breakpoint()...

[View in documentation](testing_utils.py_docs.md)

### `exc_tb`

Occurrences: 2

Context: ...s:             test_instance, (exc_type, exc_obj, exc_tb) = error_entry             # breakpoint()        ...

[View in documentation](testing_utils.py_docs.md)

### `exc_type`

Occurrences: 2

Context: ...rror_entry in errors:             test_instance, (exc_type, exc_obj, exc_tb) = error_entry             # bre...

[View in documentation](testing_utils.py_docs.md)

### `exception_message`

Occurrences: 4

Context: ...bprocess.CalledProcessError as e:                 exception_message = e.stdout.decode()                 lines = excep...

[View in documentation](testing_utils.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ...}'")         with CaptureStd() as cs:             execute_subprocess_async(cmd, env=self.get_env())         # returned data ...

[View in documentation](testing_utils.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...rrors=True)              path.mkdir(parents=True, exist_ok=True)          else:             # defining the m...

[View in documentation](testing_utils.py_docs.md)

### `expectation_key`

Occurrences: 3

Context: ...ta.items()]      @staticmethod     def is_default(expectation_key: PackedDeviceProperties) -> bool:         """    ...

[View in documentation](testing_utils.py_docs.md)

### `extends`

Occurrences: 1

Context: ...sePlus(unittest.TestCase):     """     This class extends *unittest.TestCase* with additional features.    ...

[View in documentation](testing_utils.py_docs.md)

### `extra`

Occurrences: 7

Context: ...True)             # chop off the optional leading extra frames, leaving only the last one             lon...

[View in documentation](testing_utils.py_docs.md)

### `extract_stack`

Occurrences: 1

Context: ...ment of type `FrameSummary`     stack = traceback.extract_stack()     # The frame which calls `the original metho...

[View in documentation](testing_utils.py_docs.md)

### `f_code`

Occurrences: 1

Context: ...not robust.         elif "patched" == frame.frame.f_code.co_name:             frame_of_patched_obj = frame...

[View in documentation](testing_utils.py_docs.md)

### `f_lasti`

Occurrences: 1

Context: ...kType(tb_next, frame_info.frame, frame_info.frame.f_lasti, frame_info.frame.f_lineno)         tb_next = tb ...

[View in documentation](testing_utils.py_docs.md)

### `f_lineno`

Occurrences: 1

Context: ...frame, frame_info.frame.f_lasti, frame_info.frame.f_lineno)         tb_next = tb     test_traceback = tb    ...

[View in documentation](testing_utils.py_docs.md)

### `f_locals`

Occurrences: 7

Context: ...= test_name             and "self" in frame.frame.f_locals             and hasattr(frame.frame.f_locals["sel...

[View in documentation](testing_utils.py_docs.md)

### `failures_line`

Occurrences: 2

Context: ...long",             "failures_short",             "failures_line",             "passes",             "stats",     ...

[View in documentation](testing_utils.py_docs.md)

### `failures_long`

Occurrences: 2

Context: ...  "durations",             "errors",             "failures_long",             "failures_short",             "fail...

[View in documentation](testing_utils.py_docs.md)

### `failures_short`

Occurrences: 2

Context: ...rrors",             "failures_long",             "failures_short",             "failures_line",             "passe...

[View in documentation](testing_utils.py_docs.md)

### `fast_hadamard_transform`

Occurrences: 1

Context: ...is_hadamard_available(), "test requires flute and fast_hadamard_transform"     )(test_case)   def require_fp_quant(test_cas...

[View in documentation](testing_utils.py_docs.md)

### `fbgemm_gpu`

Occurrences: 1

Context: ..._fbgemm_gpu(test_case):     """     Decorator for fbgemm_gpu dependency     """     return unittest.skipUnless...

[View in documentation](testing_utils.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...(obj)}")   def check_json_file_has_correct_format(file_path):     with open(file_path) as f:         lines = ...

[View in documentation](testing_utils.py_docs.md)

### `find_expectation`

Occurrences: 2

Context: ...ded, we use None.         """         return self.find_expectation(get_device_properties())      def unpacked(self) ...

[View in documentation](testing_utils.py_docs.md)

### `flash_attn_available`

Occurrences: 2

Context: ...hen Flash Attention isn't installed.      """     flash_attn_available = is_flash_attn_2_available()     kernels_availab...

[View in documentation](testing_utils.py_docs.md)

### `force_fullgraph`

Occurrences: 4

Context: ...by default, this patch is necessary.     """      force_fullgraph = os.environ.get("TORCH_COMPILE_FORCE_FULLGRAPH",...

[View in documentation](testing_utils.py_docs.md)

### `format_tesnor`

Occurrences: 1

Context: ...   It also works with `torch.Tensor` via calling `format_tesnor`.     """      if cache is None:         cache = ...

[View in documentation](testing_utils.py_docs.md)

### `fp_quant`

Occurrences: 2

Context: ...   """     Decorator marking a test that requires fp_quant and qutlass     """     return unittest.skipUnles...

[View in documentation](testing_utils.py_docs.md)

### `frame_info`

Occurrences: 4

Context: ..._frames.append(frame)      tb_next = None     for frame_info in reversed(captured_frames):         tb = types....

[View in documentation](testing_utils.py_docs.md)

### `frame_of_patched_obj`

Occurrences: 3

Context: ...od being patched in order to get the context.     frame_of_patched_obj = None      captured_frames = []     to_capture =...

[View in documentation](testing_utils.py_docs.md)

### `from_parent`

Occurrences: 1

Context: ...ctests and cuda                 yield DoctestItem.from_parent(self, name=test.name, runner=runner, dtest=test) ...

[View in documentation](testing_utils.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ith LoggingLevel(logging.INFO):         AutoModel.from_pretrained("openai-community/gpt2")  # calls logger.info() s...

[View in documentation](testing_utils.py_docs.md)

### `full_test_name`

Occurrences: 5

Context: ... line number, stack, traceback, etc.     """      full_test_name = os.environ.get("PYTEST_CURRENT_TEST", "").split...

[View in documentation](testing_utils.py_docs.md)

### `functools`

Occurrences: 7

Context: ...port contextlib import copy import doctest import functools import gc import importlib import inspect import ...

[View in documentation](testing_utils.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...error))   @require_torch def cleanup(device: str, gc_collect=False):     if gc_collect:         gc.collect()  ...

[View in documentation](testing_utils.py_docs.md)

### `gen_mask`

Occurrences: 2

Context: ...u.get_device_capability()["architecture"]         gen_mask = 0x000000FF00000000         gen = (arch & gen_ma...

[View in documentation](testing_utils.py_docs.md)

### `get_argument_name`

Occurrences: 4

Context: ...     the keyword arugment names.     """      def get_argument_name(node):         """Extract the name/expression fro...

[View in documentation](testing_utils.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 5

Context: ...  def test_whatever(self):         tmp_dir = self.get_auto_remove_tmp_dir()     ```      `tmp_dir` will contain the path to...

[View in documentation](testing_utils.py_docs.md)

### `get_context`

Occurrences: 1

Context: ...start_methohd = "spawn"     ctx = multiprocessing.get_context(start_methohd)      input_queue = ctx.Queue(1)   ...

[View in documentation](testing_utils.py_docs.md)

### `get_deepest_frame_line`

Occurrences: 1

Context: ...ling_vit.py",                     "line": 237,  # get_deepest_frame_line(exc_tb)  # Your helper function                 }...

[View in documentation](testing_utils.py_docs.md)

### `get_device_capability`

Occurrences: 2

Context: ...  import torch          major, minor = torch.cuda.get_device_capability()         if IS_ROCM_SYSTEM:             return (...

[View in documentation](testing_utils.py_docs.md)

### `get_device_properties`

Occurrences: 5

Context: ...   return unittest.skipUnless(         torch.cuda.get_device_properties(0).total_memory / 1024**3 > memory,         f"tes...

[View in documentation](testing_utils.py_docs.md)

### `get_env`

Occurrences: 3

Context: ...n     def test_whatever(self):         env = self.get_env()     ```"""      def setUp(self):         # get_...

[View in documentation](testing_utils.py_docs.md)

### `get_event_loop`

Occurrences: 1

Context: ...lse, echo=True) -> _RunOutput:     loop = asyncio.get_event_loop()     result = loop.run_until_complete(         _...

[View in documentation](testing_utils.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...s(UserDict[PackedDeviceProperties, Any]):     def get_expectation(self) -> Any:         """         Find best match...

[View in documentation](testing_utils.py_docs.md)

### `get_gpu_count`

Occurrences: 1

Context: ... "test requires mistral-common")(test_case)   def get_gpu_count():     """     Return the number of available gpu...

[View in documentation](testing_utils.py_docs.md)

### `get_ident`

Occurrences: 2

Context: ...aultdict(int)         self._thread_id = threading.get_ident()         self._extra_info = []          def patc...

[View in documentation](testing_utils.py_docs.md)

### `get_kernel`

Occurrences: 2

Context: ..._available()     try:         from kernels import get_kernel          get_kernel("kernels-community/flash-attn...

[View in documentation](testing_utils.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...XPU_SYSTEM = False  logger = transformers_logging.get_logger(__name__)   def parse_flag_from_env(key, default=...

[View in documentation](testing_utils.py_docs.md)

### `get_optionflags`

Occurrences: 2

Context: ...mocked,         _patch_unwrap_mock_aware,         get_optionflags,     )     from _pytest.outcomes import skip     ...

[View in documentation](testing_utils.py_docs.md)

### `get_steps_per_epoch`

Occurrences: 1

Context: ...nd_path)     else:         return tests_dir   def get_steps_per_epoch(trainer: Trainer) -> int:     training_args = tra...

[View in documentation](testing_utils.py_docs.md)

### `get_terminal_writer`

Occurrences: 1

Context: ...      config = tr.config     orig_writer = config.get_terminal_writer()     orig_tbstyle = config.option.tbstyle     or...

[View in documentation](testing_utils.py_docs.md)

### `get_tests_dir`

Occurrences: 1

Context: ...a.device_count()     else:         return 0   def get_tests_dir(append_path=None):     """     Args:         appe...

[View in documentation](testing_utils.py_docs.md)

### `get_token`

Occurrences: 1

Context: ...       with patch("huggingface_hub.utils._headers.get_token", return_value=token):                     return...

[View in documentation](testing_utils.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 2

Context: ...er, 0, re.MULTILINE)     return int(worker)   def get_torch_dist_unique_port():     """     Returns a port number that can be ...

[View in documentation](testing_utils.py_docs.md)

### `get_train_dataloader`

Occurrences: 1

Context: ...rgs = trainer.args     train_dataloader = trainer.get_train_dataloader()      initial_training_values = trainer.set_init...

[View in documentation](testing_utils.py_docs.md)

### `get_verbosity`

Occurrences: 1

Context: ...```     """     orig_level = transformers_logging.get_verbosity()     try:         transformers_logging.set_verbo...

[View in documentation](testing_utils.py_docs.md)

### `grad_fn`

Occurrences: 1

Context: ...[0:-1]) == {1}:         # Use `detach` to remove `grad_fn=<...>`, and use `to("cpu")` to remove `device='.....

[View in documentation](testing_utils.py_docs.md)

### `hardware_type`

Occurrences: 1

Context: ...value for         the specific hardware with key (hardware_type, (major, minor)).         """         return all(...

[View in documentation](testing_utils.py_docs.md)

### `has_double_quote`

Occurrences: 3

Context: ...bc"`.     """     has_single_quote = "'" in s     has_double_quote = '"' in s      if has_single_quote and has_doubl...

[View in documentation](testing_utils.py_docs.md)

### `has_single_quote`

Occurrences: 3

Context: ...ould give `'abc'` instead of `"abc"`.     """     has_single_quote = "'" in s     has_double_quote = '"' in s      i...

[View in documentation](testing_utils.py_docs.md)

### `https`

Occurrences: 20

Context: ..."__DUMMY_TRANSFORMERS_USER__" ENDPOINT_STAGING = "https://hub-ci.huggingface.co"  # Not critical, only us...

[View in documentation](testing_utils.py_docs.md)

### `httpx`

Occurrences: 8

Context: ...port mock from unittest.mock import patch  import httpx import urllib3 from huggingface_hub import create...

[View in documentation](testing_utils.py_docs.md)

### `hub_retry`

Occurrences: 1

Context: ...t is flaky")(wrapper)      return decorator   def hub_retry(max_attempts: int = 5, wait_before_retry: Optiona...

[View in documentation](testing_utils.py_docs.md)

### `hub_spec`

Occurrences: 3

Context: ...  def compare_pipeline_output_to_hub_spec(output, hub_spec):     missing_keys = []     unexpected_keys = [] ...

[View in documentation](testing_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 5

Context: ...ck import patch  import httpx import urllib3 from huggingface_hub import create_repo, delete_repo from packaging im...

[View in documentation](testing_utils.py_docs.md)

### `ignore_errors`

Occurrences: 2

Context: ....exists():                 shutil.rmtree(tmp_dir, ignore_errors=True)              path.mkdir(parents=True, exist...

[View in documentation](testing_utils.py_docs.md)

### `import_module`

Occurrences: 3

Context: ..._BACKEND"]         try:             _ = importlib.import_module(backend)         except ModuleNotFoundError as e:...

[View in documentation](testing_utils.py_docs.md)

### `import_name`

Occurrences: 2

Context: ....append(device_spec_dir)         try:             import_name = device_spec_path[: device_spec_path.index(".py"...

[View in documentation](testing_utils.py_docs.md)

### `import_path`

Occurrences: 2

Context: ...comes import skip     from _pytest.pathlib import import_path     from pytest import DoctestItem else:     Modu...

[View in documentation](testing_utils.py_docs.md)

### `importlib`

Occurrences: 5

Context: ... import doctest import functools import gc import importlib import inspect import logging import multiprocess...

[View in documentation](testing_utils.py_docs.md)

### `indent_level`

Occurrences: 7

Context: ...as captured: {e.stderr}")   def _format_tensor(t, indent_level=0, sci_mode=None):     """Format torch's tensor i...

[View in documentation](testing_utils.py_docs.md)

### `initial_training_values`

Occurrences: 2

Context: ..._dataloader = trainer.get_train_dataloader()      initial_training_values = trainer.set_initial_training_values(         ar...

[View in documentation](testing_utils.py_docs.md)

### `input_queue`

Occurrences: 3

Context: ...= multiprocessing.get_context(start_methohd)      input_queue = ctx.Queue(1)     output_queue = ctx.JoinableQue...

[View in documentation](testing_utils.py_docs.md)

### `inspect`

Occurrences: 7

Context: ...mport functools import gc import importlib import inspect import logging import multiprocessing import os i...

[View in documentation](testing_utils.py_docs.md)

### `invocation_params`

Occurrences: 1

Context: ...            command = list(kwargs["pytestconfig"].invocation_params.args)                     for idx, x in enumerate...

[View in documentation](testing_utils.py_docs.md)

### `is_accelerate_available`

Occurrences: 5

Context: ...    GGUF_MIN_VERSION,     TRITON_MIN_VERSION,     is_accelerate_available,     is_apex_available,     is_apollo_torch_avail...

[View in documentation](testing_utils.py_docs.md)

### `is_agent_test`

Occurrences: 2

Context: ...n pytest.mark.is_pipeline_test()(test_case)   def is_agent_test(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `is_apex_available`

Occurrences: 2

Context: ...TON_MIN_VERSION,     is_accelerate_available,     is_apex_available,     is_apollo_torch_available,     is_aqlm_avail...

[View in documentation](testing_utils.py_docs.md)

### `is_apollo_torch_available`

Occurrences: 2

Context: ..._accelerate_available,     is_apex_available,     is_apollo_torch_available,     is_aqlm_available,     is_auto_awq_available...

[View in documentation](testing_utils.py_docs.md)

### `is_aqlm_available`

Occurrences: 2

Context: ...pex_available,     is_apollo_torch_available,     is_aqlm_available,     is_auto_awq_available,     is_auto_gptq_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_auto_awq_available`

Occurrences: 2

Context: ...pollo_torch_available,     is_aqlm_available,     is_auto_awq_available,     is_auto_gptq_available,     is_auto_round_av...

[View in documentation](testing_utils.py_docs.md)

### `is_auto_gptq_available`

Occurrences: 2

Context: ...is_aqlm_available,     is_auto_awq_available,     is_auto_gptq_available,     is_auto_round_available,     is_av_available...

[View in documentation](testing_utils.py_docs.md)

### `is_auto_round_available`

Occurrences: 2

Context: ...to_awq_available,     is_auto_gptq_available,     is_auto_round_available,     is_av_available,     is_bitsandbytes_availab...

[View in documentation](testing_utils.py_docs.md)

### `is_av_available`

Occurrences: 2

Context: ..._gptq_available,     is_auto_round_available,     is_av_available,     is_bitsandbytes_available,     is_bs4_availa...

[View in documentation](testing_utils.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...     if torch_device == "cuda" and not torch.cuda.is_available():             raise ValueError(                 ...

[View in documentation](testing_utils.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...is_auto_round_available,     is_av_available,     is_bitsandbytes_available,     is_bs4_available,     is_compressed_tensors_...

[View in documentation](testing_utils.py_docs.md)

### `is_clearml_available`

Occurrences: 2

Context: ...sformers_logging  from .integrations import (     is_clearml_available,     is_optuna_available,     is_ray_available,  ...

[View in documentation](testing_utils.py_docs.md)

### `is_compressed_tensors_available`

Occurrences: 2

Context: ...bitsandbytes_available,     is_bs4_available,     is_compressed_tensors_available,     is_cv2_available,     is_cython_available,  ...

[View in documentation](testing_utils.py_docs.md)

### `is_cuda_found`

Occurrences: 3

Context: ...t(codeblock_pattern, string, flags=re.DOTALL)     is_cuda_found = False     for i, codeblock in enumerate(codeblo...

[View in documentation](testing_utils.py_docs.md)

### `is_cython_available`

Occurrences: 2

Context: ...ssed_tensors_available,     is_cv2_available,     is_cython_available,     is_decord_available,     is_detectron2_avail...

[View in documentation](testing_utils.py_docs.md)

### `is_decord_available`

Occurrences: 2

Context: ...   is_cv2_available,     is_cython_available,     is_decord_available,     is_detectron2_available,     is_eetq_availab...

[View in documentation](testing_utils.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ..._available, ) from .integrations.deepspeed import is_deepspeed_available from .utils import (     ACCELERATE_MIN_VERSION, ...

[View in documentation](testing_utils.py_docs.md)

### `is_default`

Occurrences: 3

Context: ... in self.data.items()]      @staticmethod     def is_default(expectation_key: PackedDeviceProperties) -> bool:...

[View in documentation](testing_utils.py_docs.md)

### `is_dir`

Occurrences: 2

Context: ...path.parents[up]             if (tmp_dir / "src").is_dir() and (tmp_dir / "tests").is_dir():              ...

[View in documentation](testing_utils.py_docs.md)

### `is_eetq_available`

Occurrences: 2

Context: ...ecord_available,     is_detectron2_available,     is_eetq_available,     is_essentia_available,     is_faiss_availabl...

[View in documentation](testing_utils.py_docs.md)

### `is_essentia_available`

Occurrences: 2

Context: ..._detectron2_available,     is_eetq_available,     is_essentia_available,     is_faiss_available,     is_fbgemm_gpu_availa...

[View in documentation](testing_utils.py_docs.md)

### `is_faiss_available`

Occurrences: 2

Context: ...is_eetq_available,     is_essentia_available,     is_faiss_available,     is_fbgemm_gpu_available,     is_flash_attn_2...

[View in documentation](testing_utils.py_docs.md)

### `is_fbgemm_gpu_available`

Occurrences: 2

Context: ...s_essentia_available,     is_faiss_available,     is_fbgemm_gpu_available,     is_flash_attn_2_available,     is_flash_attn...

[View in documentation](testing_utils.py_docs.md)

### `is_file`

Occurrences: 1

Context: ...VICE_SPEC"]         if not Path(device_spec_path).is_file():             raise ValueError(                 ...

[View in documentation](testing_utils.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...         return sum(self._counter.values())   def is_flaky(max_attempts: int = 5, wait_before_retry: Optiona...

[View in documentation](testing_utils.py_docs.md)

### `is_flute_available`

Occurrences: 2

Context: ...n_2_available,     is_flash_attn_3_available,     is_flute_available,     is_fp_quant_available,     is_fsdp_available...

[View in documentation](testing_utils.py_docs.md)

### `is_fp8_available`

Occurrences: 2

Context: ...ialState     from accelerate.utils.imports import is_fp8_available   if is_pytest_available():     from _pytest.doct...

[View in documentation](testing_utils.py_docs.md)

### `is_fp_quant_available`

Occurrences: 2

Context: ...ash_attn_3_available,     is_flute_available,     is_fp_quant_available,     is_fsdp_available,     is_ftfy_available,   ...

[View in documentation](testing_utils.py_docs.md)

### `is_fsdp_available`

Occurrences: 2

Context: ...s_flute_available,     is_fp_quant_available,     is_fsdp_available,     is_ftfy_available,     is_g2p_en_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_ftfy_available`

Occurrences: 2

Context: ...is_fp_quant_available,     is_fsdp_available,     is_ftfy_available,     is_g2p_en_available,     is_galore_torch_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_galore_torch_available`

Occurrences: 2

Context: ...  is_ftfy_available,     is_g2p_en_available,     is_galore_torch_available,     is_gguf_available,     is_gptqmodel_availabl...

[View in documentation](testing_utils.py_docs.md)

### `is_gguf_available`

Occurrences: 2

Context: ..._en_available,     is_galore_torch_available,     is_gguf_available,     is_gptqmodel_available,     is_grokadamw_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_gptqmodel_available`

Occurrences: 2

Context: ...alore_torch_available,     is_gguf_available,     is_gptqmodel_available,     is_grokadamw_available,     is_hadamard_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_grokadamw_available`

Occurrences: 2

Context: ...s_gguf_available,     is_gptqmodel_available,     is_grokadamw_available,     is_hadamard_available,     is_hqq_available,...

[View in documentation](testing_utils.py_docs.md)

### `is_hadamard_available`

Occurrences: 2

Context: ...qmodel_available,     is_grokadamw_available,     is_hadamard_available,     is_hqq_available,     is_huggingface_hub_gre...

[View in documentation](testing_utils.py_docs.md)

### `is_hqq_available`

Occurrences: 2

Context: ...okadamw_available,     is_hadamard_available,     is_hqq_available,     is_huggingface_hub_greater_or_equal,     is_...

[View in documentation](testing_utils.py_docs.md)

### `is_huggingface_hub_greater_or_equal`

Occurrences: 2

Context: ... is_hadamard_available,     is_hqq_available,     is_huggingface_hub_greater_or_equal,     is_ipex_available,     is_jinja_available,  ...

[View in documentation](testing_utils.py_docs.md)

### `is_ipex_available`

Occurrences: 2

Context: ...ble,     is_huggingface_hub_greater_or_equal,     is_ipex_available,     is_jinja_available,     is_jmespath_availabl...

[View in documentation](testing_utils.py_docs.md)

### `is_jinja_available`

Occurrences: 2

Context: ..._hub_greater_or_equal,     is_ipex_available,     is_jinja_available,     is_jmespath_available,     is_jumanpp_availa...

[View in documentation](testing_utils.py_docs.md)

### `is_jmespath_available`

Occurrences: 2

Context: ...   is_ipex_available,     is_jinja_available,     is_jmespath_available,     is_jumanpp_available,     is_kernels_availab...

[View in documentation](testing_utils.py_docs.md)

### `is_jumanpp_available`

Occurrences: 2

Context: ...s_jinja_available,     is_jmespath_available,     is_jumanpp_available,     is_kernels_available,     is_levenshtein_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_kernels_available`

Occurrences: 3

Context: ...jmespath_available,     is_jumanpp_available,     is_kernels_available,     is_levenshtein_available,     is_librosa_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_levenshtein_available`

Occurrences: 2

Context: ..._jumanpp_available,     is_kernels_available,     is_levenshtein_available,     is_librosa_available,     is_liger_kernel_av...

[View in documentation](testing_utils.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...nels_available,     is_levenshtein_available,     is_librosa_available,     is_liger_kernel_available,     is_lomo_avail...

[View in documentation](testing_utils.py_docs.md)

### `is_liger_kernel_available`

Occurrences: 2

Context: ...enshtein_available,     is_librosa_available,     is_liger_kernel_available,     is_lomo_available,     is_mistral_common_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_lomo_available`

Occurrences: 2

Context: ...osa_available,     is_liger_kernel_available,     is_lomo_available,     is_mistral_common_available,     is_natten_a...

[View in documentation](testing_utils.py_docs.md)

### `is_mistral_common_available`

Occurrences: 2

Context: ...iger_kernel_available,     is_lomo_available,     is_mistral_common_available,     is_natten_available,     is_nltk_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_natten_available`

Occurrences: 2

Context: ...o_available,     is_mistral_common_available,     is_natten_available,     is_nltk_available,     is_onnx_available,   ...

[View in documentation](testing_utils.py_docs.md)

### `is_nltk_available`

Occurrences: 2

Context: ...al_common_available,     is_natten_available,     is_nltk_available,     is_onnx_available,     is_openai_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_onnx_available`

Occurrences: 2

Context: ...  is_natten_available,     is_nltk_available,     is_onnx_available,     is_openai_available,     is_optimum_availabl...

[View in documentation](testing_utils.py_docs.md)

### `is_openai_available`

Occurrences: 2

Context: ...    is_nltk_available,     is_onnx_available,     is_openai_available,     is_optimum_available,     is_optimum_quanto_...

[View in documentation](testing_utils.py_docs.md)

### `is_optimum_available`

Occurrences: 2

Context: ...  is_onnx_available,     is_openai_available,     is_optimum_available,     is_optimum_quanto_available,     is_pandas_a...

[View in documentation](testing_utils.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 2

Context: ...s_openai_available,     is_optimum_available,     is_optimum_quanto_available,     is_pandas_available,     is_peft_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_optuna_available`

Occurrences: 2

Context: ...tegrations import (     is_clearml_available,     is_optuna_available,     is_ray_available,     is_swanlab_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_pandas_available`

Occurrences: 2

Context: ...m_available,     is_optimum_quanto_available,     is_pandas_available,     is_peft_available,     is_phonemizer_availab...

[View in documentation](testing_utils.py_docs.md)

### `is_peft_available`

Occurrences: 2

Context: ...um_quanto_available,     is_pandas_available,     is_peft_available,     is_phonemizer_available,     is_pretty_midi_...

[View in documentation](testing_utils.py_docs.md)

### `is_phonemizer_available`

Occurrences: 2

Context: ...  is_pandas_available,     is_peft_available,     is_phonemizer_available,     is_pretty_midi_available,     is_psutil_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rn pytest.mark.is_staging_test()(test_case)   def is_pipeline_test(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `is_pretty_midi_available`

Occurrences: 2

Context: ..._peft_available,     is_phonemizer_available,     is_pretty_midi_available,     is_psutil_available,     is_pyctcdecode_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_psutil_available`

Occurrences: 2

Context: ...izer_available,     is_pretty_midi_available,     is_psutil_available,     is_pyctcdecode_available,     is_pytesseract...

[View in documentation](testing_utils.py_docs.md)

### `is_pyctcdecode_available`

Occurrences: 2

Context: ...etty_midi_available,     is_psutil_available,     is_pyctcdecode_available,     is_pytesseract_available,     is_pytest_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...util_available,     is_pyctcdecode_available,     is_pytesseract_available,     is_pytest_available,     is_pytorch_quantiza...

[View in documentation](testing_utils.py_docs.md)

### `is_pytest_available`

Occurrences: 2

Context: ...code_available,     is_pytesseract_available,     is_pytest_available,     is_pytorch_quantization_available,     is_qu...

[View in documentation](testing_utils.py_docs.md)

### `is_pytorch_quantization_available`

Occurrences: 2

Context: ...tesseract_available,     is_pytest_available,     is_pytorch_quantization_available,     is_quark_available,     is_qutlass_available...

[View in documentation](testing_utils.py_docs.md)

### `is_quark_available`

Occurrences: 2

Context: ...lable,     is_pytorch_quantization_available,     is_quark_available,     is_qutlass_available,     is_rjieba_availabl...

[View in documentation](testing_utils.py_docs.md)

### `is_qutlass_available`

Occurrences: 2

Context: ...antization_available,     is_quark_available,     is_qutlass_available,     is_rjieba_available,     is_sacremoses_avail...

[View in documentation](testing_utils.py_docs.md)

### `is_ray_available`

Occurrences: 2

Context: ...s_clearml_available,     is_optuna_available,     is_ray_available,     is_swanlab_available,     is_tensorboard_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_rjieba_available`

Occurrences: 2

Context: ...is_quark_available,     is_qutlass_available,     is_rjieba_available,     is_sacremoses_available,     is_schedulefree...

[View in documentation](testing_utils.py_docs.md)

### `is_sacremoses_available`

Occurrences: 2

Context: ...s_qutlass_available,     is_rjieba_available,     is_sacremoses_available,     is_schedulefree_available,     is_scipy_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_scalar`

Occurrences: 3

Context: ...essing below simpler (not to hande both case)     is_scalar = False     if t.ndim == 0:         t = torch.ten...

[View in documentation](testing_utils.py_docs.md)

### `is_schedulefree_available`

Occurrences: 2

Context: ...jieba_available,     is_sacremoses_available,     is_schedulefree_available,     is_scipy_available,     is_sentencepiece_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...ses_available,     is_schedulefree_available,     is_scipy_available,     is_sentencepiece_available,     is_seqio_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...hedulefree_available,     is_scipy_available,     is_sentencepiece_available,     is_seqio_available,     is_spacy_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_seqio_available`

Occurrences: 2

Context: ...py_available,     is_sentencepiece_available,     is_seqio_available,     is_spacy_available,     is_speech_available,...

[View in documentation](testing_utils.py_docs.md)

### `is_spacy_available`

Occurrences: 2

Context: ...tencepiece_available,     is_seqio_available,     is_spacy_available,     is_speech_available,     is_spqr_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ...  is_seqio_available,     is_spacy_available,     is_speech_available,     is_spqr_available,     is_sudachi_available,...

[View in documentation](testing_utils.py_docs.md)

### `is_spqr_available`

Occurrences: 2

Context: ... is_spacy_available,     is_speech_available,     is_spqr_available,     is_sudachi_available,     is_sudachi_project...

[View in documentation](testing_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ..._from_env("RUN_AGENT_TESTS", default=False)   def is_staging_test(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `is_sudachi_available`

Occurrences: 2

Context: ...  is_speech_available,     is_spqr_available,     is_sudachi_available,     is_sudachi_projection_available,     is_tikt...

[View in documentation](testing_utils.py_docs.md)

### `is_sudachi_projection_available`

Occurrences: 2

Context: ... is_spqr_available,     is_sudachi_available,     is_sudachi_projection_available,     is_tiktoken_available,     is_timm_available...

[View in documentation](testing_utils.py_docs.md)

### `is_swanlab_available`

Occurrences: 2

Context: ...   is_optuna_available,     is_ray_available,     is_swanlab_available,     is_tensorboard_available,     is_trackio_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_tensorboard_available`

Occurrences: 2

Context: ...  is_ray_available,     is_swanlab_available,     is_tensorboard_available,     is_trackio_available,     is_wandb_available...

[View in documentation](testing_utils.py_docs.md)

### `is_tiktoken_available`

Occurrences: 2

Context: ...ailable,     is_sudachi_projection_available,     is_tiktoken_available,     is_timm_available,     is_tokenizers_availab...

[View in documentation](testing_utils.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...jection_available,     is_tiktoken_available,     is_timm_available,     is_tokenizers_available,     is_torch_availa...

[View in documentation](testing_utils.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...is_tiktoken_available,     is_timm_available,     is_tokenizers_available,     is_torch_available,     is_torch_bf16_availa...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_available`

Occurrences: 16

Context: ..._timm_available,     is_tokenizers_available,     is_torch_available,     is_torch_bf16_available_on_device,     is_to...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...evice,     is_torch_fp16_available_on_device,     is_torch_greater_or_equal,     is_torch_hpu_available,     is_torch_mlu_ava...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 5

Context: ...ble_on_device,     is_torch_greater_or_equal,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_neuronc...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 4

Context: ...greater_or_equal,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_neuroncore_available,     is_torch_...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_neuroncore_available`

Occurrences: 2

Context: ...ch_hpu_available,     is_torch_mlu_available,     is_torch_neuroncore_available,     is_torch_npu_available,     is_torch_optimi_...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_npu_available`

Occurrences: 6

Context: ...available,     is_torch_neuroncore_available,     is_torch_npu_available,     is_torch_optimi_available,     is_torch_tens...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_optimi_available`

Occurrences: 2

Context: ...oncore_available,     is_torch_npu_available,     is_torch_optimi_available,     is_torch_tensorrt_fx_available,     is_torch...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_tensorrt_fx_available`

Occurrences: 2

Context: ...npu_available,     is_torch_optimi_available,     is_torch_tensorrt_fx_available,     is_torch_tf32_available,     is_torch_xla_av...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 3

Context: ...rt_fx_available,     is_torch_tf32_available,     is_torch_xla_available,     is_torch_xpu_available,     is_torchao_avail...

[View in documentation](testing_utils.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 7

Context: ...h_tf32_available,     is_torch_xla_available,     is_torch_xpu_available,     is_torchao_available,     is_torchaudio_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_torchao_available`

Occurrences: 3

Context: ...ch_xla_available,     is_torch_xpu_available,     is_torchao_available,     is_torchaudio_available,     is_torchcodec_a...

[View in documentation](testing_utils.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...orch_xpu_available,     is_torchao_available,     is_torchaudio_available,     is_torchcodec_available,     is_torchvision_...

[View in documentation](testing_utils.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ...rchao_available,     is_torchaudio_available,     is_torchcodec_available,     is_torchvision_available,     is_triton_avai...

[View in documentation](testing_utils.py_docs.md)

### `is_torchrun`

Occurrences: 2

Context: ...   def torchrun(script: str, nproc_per_node: int, is_torchrun: bool = True, env: Optional[dict] = None):     ""...

[View in documentation](testing_utils.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...audio_available,     is_torchcodec_available,     is_torchvision_available,     is_triton_available,     is_vision_available...

[View in documentation](testing_utils.py_docs.md)

### `is_trackio_available`

Occurrences: 2

Context: ...nlab_available,     is_tensorboard_available,     is_trackio_available,     is_wandb_available, ) from .integrations.dee...

[View in documentation](testing_utils.py_docs.md)

### `is_triton_available`

Occurrences: 2

Context: ...odec_available,     is_torchvision_available,     is_triton_available,     is_vision_available,     is_vptq_available, ...

[View in documentation](testing_utils.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rchvision_available,     is_triton_available,     is_vision_available,     is_vptq_available,     strtobool, )   if is_...

[View in documentation](testing_utils.py_docs.md)

### `is_vptq_available`

Occurrences: 2

Context: ...is_triton_available,     is_vision_available,     is_vptq_available,     strtobool, )   if is_accelerate_available():...

[View in documentation](testing_utils.py_docs.md)

### `is_wandb_available`

Occurrences: 2

Context: ...sorboard_available,     is_trackio_available,     is_wandb_available, ) from .integrations.deepspeed import is_deepspe...

[View in documentation](testing_utils.py_docs.md)

### `kernels`

Occurrences: 5

Context: ...le = is_kernels_available()     try:         from kernels import get_kernel          get_kernel("kernels-co...

[View in documentation](testing_utils.py_docs.md)

### `kernels_available`

Occurrences: 3

Context: ..._attn_available = is_flash_attn_2_available()     kernels_available = is_kernels_available()     try:         from ke...

[View in documentation](testing_utils.py_docs.md)

### `keyword_args`

Occurrences: 3

Context: ...          "positional_args": [],                 "keyword_args": {},                 "starargs": None,  # *args ...

[View in documentation](testing_utils.py_docs.md)

### `last_element`

Occurrences: 4

Context: ...(k, v) in enumerate(obj.items()):                 last_element = idx == len(obj) - 1                 ok = _forma...

[View in documentation](testing_utils.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...target_attrs = [         "rms_norm_eps",         "layer_norm_eps",         "norm_eps",         "norm_epsilon",    ...

[View in documentation](testing_utils.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 1

Context: ...     "norm_eps",         "norm_epsilon",         "layer_norm_epsilon",         "batch_norm_eps",     ]     for target_...

[View in documentation](testing_utils.py_docs.md)

### `left_indent`

Occurrences: 2

Context: ...         for line in lines[1:-1]:                 left_indent = len(lines[1]) - len(lines[1].lstrip())         ...

[View in documentation](testing_utils.py_docs.md)

### `level`

Occurrences: 4

Context: ...\n"   @contextlib.contextmanager def LoggingLevel(level):     """     This is a context manager to tempor...

[View in documentation](testing_utils.py_docs.md)

### `liger_kernel`

Occurrences: 2

Context: ...   """     Decorator marking a test that requires liger_kernel     """     return unittest.skipUnless(is_liger_k...

[View in documentation](testing_utils.py_docs.md)

### `line_number`

Occurrences: 2

Context: ...    break      if test_frame is not None:         line_number = test_frame.lineno      # The frame of `patched`...

[View in documentation](testing_utils.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...t: +IGNORE_RESULT` markers on the fly anywhere a `load_dataset` call is made as a print would otherwise fail the...

[View in documentation](testing_utils.py_docs.md)

### `logging`

Occurrences: 11

Context: ... import gc import importlib import inspect import logging import multiprocessing import os import re import...

[View in documentation](testing_utils.py_docs.md)

### `major_minor`

Occurrences: 5

Context: ...  return get_device_properties()     device_type, major_minor = properties     if major_minor is None:         ...

[View in documentation](testing_utils.py_docs.md)

### `manual_seed`

Occurrences: 8

Context: ...ACKEND_MANUAL_SEED = {         "cuda": torch.cuda.manual_seed,         "cpu": torch.manual_seed,         "defau...

[View in documentation](testing_utils.py_docs.md)

### `master_port`

Occurrences: 2

Context: ...hat can be fed to `torch.distributed.launch`'s `--master_port` argument.      Under `pytest-xdist` it adds a de...

[View in documentation](testing_utils.py_docs.md)

### `match_str`

Occurrences: 2

Context: ...     out_pr = apply_print_resets(out).lower()     match_str = out_pr.find(what.lower())     assert match_str ...

[View in documentation](testing_utils.py_docs.md)

### `matching_keys`

Occurrences: 3

Context: ... = {field.name for field in fields(hub_spec)}     matching_keys = sorted([key for key in output if key in all_fie...

[View in documentation](testing_utils.py_docs.md)

### `max_attempts`

Occurrences: 8

Context: ...return sum(self._counter.values())   def is_flaky(max_attempts: int = 5, wait_before_retry: Optional[float] = No...

[View in documentation](testing_utils.py_docs.md)

### `max_memory_allocated`

Occurrences: 2

Context: ...X_MEMORY_ALLOCATED = {         "cuda": torch.cuda.max_memory_allocated,         "cpu": 0,         "default": 0,     }   ...

[View in documentation](testing_utils.py_docs.md)

### `max_rss`

Occurrences: 3

Context: ...el.from_pretrained("google-t5/t5-large")'         max_rss = self.python_one_liner_max_rss(one_liner_str)   ...

[View in documentation](testing_utils.py_docs.md)

### `memory_allocated`

Occurrences: 2

Context: ...D_MEMORY_ALLOCATED = {         "cuda": torch.cuda.memory_allocated,         "cpu": 0,         "default": 0,     }   ...

[View in documentation](testing_utils.py_docs.md)

### `method_name`

Occurrences: 2

Context: ...nature.parameters.items()]      # called as `self.method_name()` or `xxx.method_name()`.     if len(args) == le...

[View in documentation](testing_utils.py_docs.md)

### `methods`

Occurrences: 13

Context: ... Used in CausalLMModelTester (and related classes/methods) to infer the common model classes from the base ...

[View in documentation](testing_utils.py_docs.md)

### `min_version`

Occurrences: 12

Context: ...")(test_case)   def require_accelerate(test_case, min_version: str = ACCELERATE_MIN_VERSION):     """     Decor...

[View in documentation](testing_utils.py_docs.md)

### `missing_keys`

Occurrences: 5

Context: ...ipeline_output_to_hub_spec(output, hub_spec):     missing_keys = []     unexpected_keys = []     all_field_names...

[View in documentation](testing_utils.py_docs.md)

### `missing_ok`

Occurrences: 2

Context: ...(repo_id=self.repo_url.repo_id, token=self.token, missing_ok=True)   @contextlib.contextmanager # adapted from...

[View in documentation](testing_utils.py_docs.md)

### `mock`

Occurrences: 6

Context: ... import Any, Optional, Union from unittest import mock from unittest.mock import patch  import httpx imp...

[View in documentation](testing_utils.py_docs.md)

### `mockenv`

Occurrences: 3

Context: ...in k:                     del os.environ[k]   def mockenv(**kwargs):     """     this is a convenience wrap...

[View in documentation](testing_utils.py_docs.md)

### `mockenv_context`

Occurrences: 1

Context: ...a/34333710/9201239 @contextlib.contextmanager def mockenv_context(*remove, **update):     """     Temporarily updat...

[View in documentation](testing_utils.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...er" # Used to test Auto{Config, Model, Tokenizer} model_type detection.  # Used to test the hub USER = "__DUMM...

[View in documentation](testing_utils.py_docs.md)

### `modified_string`

Occurrences: 3

Context: ...      is_cuda_found = True             break      modified_string = ""     if not is_cuda_found:         modified_s...

[View in documentation](testing_utils.py_docs.md)

### `module`

Occurrences: 14

Context: ...ackend}'! This should be the name of an installed module. The original error (look up to see its"         ...

[View in documentation](testing_utils.py_docs.md)

### `module_or_class`

Occurrences: 4

Context: ...k(captured_traceback)   def _patch_with_call_info(module_or_class, attr_name, _parse_call_info_func, target_args): ...

[View in documentation](testing_utils.py_docs.md)

### `more`

Occurrences: 17

Context: ...rator marking a test that requires a CPU RAM with more than `memory` GiB of memory."""     if not is_psu...

[View in documentation](testing_utils.py_docs.md)

### `multi_accelerator`

Occurrences: 3

Context: ... without multiple accelerators. To run *only* the multi_accelerator tests, assuming all test names contain     multi_...

[View in documentation](testing_utils.py_docs.md)

### `multi_gpu`

Occurrences: 3

Context: ...ut     multiple CUDA GPUs.      To run *only* the multi_gpu tests, assuming all test names contain multi_gpu:...

[View in documentation](testing_utils.py_docs.md)

### `multi_hpu`

Occurrences: 3

Context: ...without     multiple HPUs.      To run *only* the multi_hpu tests, assuming all test names contain multi_hpu:...

[View in documentation](testing_utils.py_docs.md)

### `multi_npu`

Occurrences: 3

Context: ...without     multiple NPUs.      To run *only* the multi_npu tests, assuming all test names contain multi_npu:...

[View in documentation](testing_utils.py_docs.md)

### `multi_xpu`

Occurrences: 3

Context: ...without     multiple XPUs.      To run *only* the multi_xpu tests, assuming all test names contain multi_xpu:...

[View in documentation](testing_utils.py_docs.md)

### `multiprocessing`

Occurrences: 2

Context: ...rt importlib import inspect import logging import multiprocessing import os import re import shlex import shutil im...

[View in documentation](testing_utils.py_docs.md)

### `nested_simplify`

Occurrences: 8

Context: ...st_worker_id()     return port + uniq_delta   def nested_simplify(obj, decimals=3):     """     Simplifies an objec...

[View in documentation](testing_utils.py_docs.md)

### `no_new_line_in_elements`

Occurrences: 6

Context: ...        # if all elements are in one-line         no_new_line_in_elements = all("\n" not in x for x in element_strings)    ...

[View in documentation](testing_utils.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...rms_norm_eps",         "layer_norm_eps",         "norm_eps",         "norm_epsilon",         "layer_norm_eps...

[View in documentation](testing_utils.py_docs.md)

### `norm_epsilon`

Occurrences: 1

Context: ...   "layer_norm_eps",         "norm_eps",         "norm_epsilon",         "layer_norm_epsilon",         "batch_no...

[View in documentation](testing_utils.py_docs.md)

### `not_fit_into_one_line`

Occurrences: 6

Context: ...         if orig_buf_len > 1:                     not_fit_into_one_line = None                      # all elements in `ob...

[View in documentation](testing_utils.py_docs.md)

### `not_last_element`

Occurrences: 3

Context: ...         x_expanded = "\n" in buf[-1]             not_last_element = idx != len(elements_without_indent) - 1        ...

[View in documentation](testing_utils.py_docs.md)

### `nproc_per_node`

Occurrences: 3

Context: ...rget_args=("a", "b"))   def torchrun(script: str, nproc_per_node: int, is_torchrun: bool = True, env: Optional[dic...

[View in documentation](testing_utils.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...y rounding float numbers, and downcasting tensors/numpy arrays to get simple equality test     within tes...

[View in documentation](testing_utils.py_docs.md)

### `one_line_form`

Occurrences: 5

Context: ...True`.         if could_use_one_line:             one_line_form = ", ".join([x.lstrip() for x in element_strings]...

[View in documentation](testing_utils.py_docs.md)

### `one_liner_str`

Occurrences: 5

Context: ...n tmp_dir      def python_one_liner_max_rss(self, one_liner_str):         """         Runs the passed python one ...

[View in documentation](testing_utils.py_docs.md)

### `orig_buf_len`

Occurrences: 2

Context: ...          if should_finalize_buf:                 orig_buf_len = len(buf)                  if orig_buf_len > 1: ...

[View in documentation](testing_utils.py_docs.md)

### `orig_level`

Occurrences: 2

Context: ...s logger.info() several times     ```     """     orig_level = transformers_logging.get_verbosity()     try:  ...

[View in documentation](testing_utils.py_docs.md)

### `orig_method`

Occurrences: 10

Context: ...if force_fullgraph:         import torch          orig_method = torch.compile          def patched(*args, **kwa...

[View in documentation](testing_utils.py_docs.md)

### `orig_reportchars`

Occurrences: 2

Context: ...er()     orig_tbstyle = config.option.tbstyle     orig_reportchars = tr.reportchars      dir = f"reports/{id}"     P...

[View in documentation](testing_utils.py_docs.md)

### `orig_tbstyle`

Occurrences: 2

Context: ...   orig_writer = config.get_terminal_writer()     orig_tbstyle = config.option.tbstyle     orig_reportchars = tr...

[View in documentation](testing_utils.py_docs.md)

### `orig_writer`

Occurrences: 2

Context: ...         id = "tests"      config = tr.config     orig_writer = config.get_terminal_writer()     orig_tbstyle =...

[View in documentation](testing_utils.py_docs.md)

### `origin_method_being_patched`

Occurrences: 2

Context: ...        tb_next = tb     test_traceback = tb      origin_method_being_patched = frame_of_patched_obj.frame.f_locals["orig_metho...

[View in documentation](testing_utils.py_docs.md)

### `original_state`

Occurrences: 2

Context: ...         if is_torch_xpu_available():             original_state = torch.are_deterministic_algorithms_enabled()   ...

[View in documentation](testing_utils.py_docs.md)

### `other_device_type`

Occurrences: 3

Context: ...   device_type, major, minor = properties         other_device_type, other_major, other_minor = other          score ...

[View in documentation](testing_utils.py_docs.md)

### `other_major`

Occurrences: 2

Context: ...or, minor = properties         other_device_type, other_major, other_minor = other          score = 0         #...

[View in documentation](testing_utils.py_docs.md)

### `other_minor`

Occurrences: 2

Context: ...roperties         other_device_type, other_major, other_minor = other          score = 0         # Matching dev...

[View in documentation](testing_utils.py_docs.md)

### `out_buf`

Occurrences: 7

Context: ...replay = replay          if out:             self.out_buf = StringIO()             self.out = "error: Captu...

[View in documentation](testing_utils.py_docs.md)

### `out_old`

Occurrences: 2

Context: ...(self):         if self.out_buf:             self.out_old = sys.stdout             sys.stdout = self.out_bu...

[View in documentation](testing_utils.py_docs.md)

### `out_pr`

Occurrences: 3

Context: ...MULTILINE)   def assert_screenout(out, what):     out_pr = apply_print_resets(out).lower()     match_str =...

[View in documentation](testing_utils.py_docs.md)

### `output_key`

Occurrences: 3

Context: ...equired or optional field in the Hub spec     for output_key in output:         if output_key not in all_field...

[View in documentation](testing_utils.py_docs.md)

### `output_queue`

Occurrences: 4

Context: ...tart_methohd)      input_queue = ctx.Queue(1)     output_queue = ctx.JoinableQueue(1)      # We can't send `unit...

[View in documentation](testing_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...gingface_hub import create_repo, delete_repo from packaging import version  from transformers import Trainer ...

[View in documentation](testing_utils.py_docs.md)

### `param_name`

Occurrences: 3

Context: ...ature(func)     signature_names = [param.name for param_name, param in signature.parameters.items()]      # ca...

[View in documentation](testing_utils.py_docs.md)

### `param_position_mapping`

Occurrences: 2

Context: ...call_argument_expressions["positional_args"]      param_position_mapping = {param_name: idx for idx, param_name in enumera...

[View in documentation](testing_utils.py_docs.md)

### `parse`

Occurrences: 9

Context: ...chao_version = is_torchao_available() and version.parse(             version.parse(importlib.metadata.ver...

[View in documentation](testing_utils.py_docs.md)

### `parse_flag_from_env`

Occurrences: 7

Context: ...= transformers_logging.get_logger(__name__)   def parse_flag_from_env(key, default=False):     try:         value = os....

[View in documentation](testing_utils.py_docs.md)

### `parse_int_from_env`

Occurrences: 1

Context: ...key} must be yes or no.")     return _value   def parse_int_from_env(key, default=None):     try:         value = os.e...

[View in documentation](testing_utils.py_docs.md)

### `patch`

Occurrences: 5

Context: ...om unittest import mock from unittest.mock import patch  import httpx import urllib3 from huggingface_hub...

[View in documentation](testing_utils.py_docs.md)

### `patch_testing_methods_to_collect_info`

Occurrences: 1

Context: ... \n\n     info = info[:-2]      return info   def patch_testing_methods_to_collect_info():     """     Patch some methods (`torch.testing...

[View in documentation](testing_utils.py_docs.md)

### `patch_torch_compile_force_graph`

Occurrences: 1

Context: ...repr__(self):         return f"{self.data}"   def patch_torch_compile_force_graph():     """     Patch `torch.compile` to always us...

[View in documentation](testing_utils.py_docs.md)

### `patched`

Occurrences: 23

Context: ...         orig_method = torch.compile          def patched(*args, **kwargs):             # In `torch_compile...

[View in documentation](testing_utils.py_docs.md)

### `patched_with_thread_info`

Occurrences: 2

Context: ...dent()         self._extra_info = []          def patched_with_thread_info(func):             def wrap(*args, **kwargs):    ...

[View in documentation](testing_utils.py_docs.md)

### `path_to_files_to_test`

Occurrences: 1

Context: ...ll `SKIP_CUDA_DOCTEST=1 pytest --doctest-modules <path_to_files_to_test> """   def preprocess_string(string, skip_cuda_te...

[View in documentation](testing_utils.py_docs.md)

### `pathlib`

Occurrences: 4

Context: ... import cache, wraps from io import StringIO from pathlib import Path from typing import Any, Optional, Uni...

[View in documentation](testing_utils.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...der,         total_train_batch_size=training_args.per_device_train_batch_size,     )     steps_per_epoch = initial_training_val...

[View in documentation](testing_utils.py_docs.md)

### `positional_args`

Occurrences: 6

Context: ...all_node:             result = {                 "positional_args": [],                 "keyword_args": {},        ...

[View in documentation](testing_utils.py_docs.md)

### `preprocess_string`

Occurrences: 3

Context: ...ests without having to overwrite any files.  The `preprocess_string` function adds `# doctest: +IGNORE_RESULT` marker...

[View in documentation](testing_utils.py_docs.md)

### `pretty_midi`

Occurrences: 2

Context: ...   """     Decorator marking a test that requires pretty_midi     """     return unittest.skipUnless(is_pretty_...

[View in documentation](testing_utils.py_docs.md)

### `prev_type`

Occurrences: 7

Context: ...--> need to be added after a new line             prev_type = None             current_type = type(obj[idx]) ...

[View in documentation](testing_utils.py_docs.md)

### `psutil`

Occurrences: 2

Context: ...available():         return test_case      import psutil      return unittest.skipUnless(         psutil.v...

[View in documentation](testing_utils.py_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ...po(token=self._token) as temp_repo:         model.push_to_hub(tmp_repo.repo_id, token=self._token)     ```     ...

[View in documentation](testing_utils.py_docs.md)

### `pytest`

Occurrences: 53

Context: ... from _pytest.pathlib import import_path     from pytest import DoctestItem else:     Module = object     ...

[View in documentation](testing_utils.py_docs.md)

### `pytest_addoption`

Occurrences: 1

Context: ... function is to be called from `conftest.py` via `pytest_addoption` wrapper that has to be defined there.      It al...

[View in documentation](testing_utils.py_docs.md)

### `pytest_addoption_shared`

Occurrences: 1

Context: ...called only once pytest_opt_registered = {}   def pytest_addoption_shared(parser):     """     This function is to be calle...

[View in documentation](testing_utils.py_docs.md)

### `pytest_opt_registered`

Occurrences: 3

Context: ...les/conftest.py - make sure it's called only once pytest_opt_registered = {}   def pytest_addoption_shared(parser):     "...

[View in documentation](testing_utils.py_docs.md)

### `pytest_terminal_summary`

Occurrences: 1

Context: ... function is to be called from `conftest.py` via `pytest_terminal_summary` wrapper that has to be defined     there.      A...

[View in documentation](testing_utils.py_docs.md)

### `pytest_terminal_summary_main`

Occurrences: 1

Context: ...)         pytest_opt_registered[option] = 1   def pytest_terminal_summary_main(tr, id):     """     Generate multiple reports at...

[View in documentation](testing_utils.py_docs.md)

### `pytest_xdist_worker_id`

Occurrences: 2

Context: ...}' produced no output.")      return result   def pytest_xdist_worker_id():     """     Returns an int value of worker's n...

[View in documentation](testing_utils.py_docs.md)

### `python_one_liner_max_rss`

Occurrences: 2

Context: ....append(tmp_dir)          return tmp_dir      def python_one_liner_max_rss(self, one_liner_str):         """         Runs th...

[View in documentation](testing_utils.py_docs.md)

### `question_answering_class`

Occurrences: 1

Context: ...nfig",     "causal_lm_class": "ForCausalLM",     "question_answering_class": "ForQuestionAnswering",     "sequence_classific...

[View in documentation](testing_utils.py_docs.md)

### `quoted_string`

Occurrences: 4

Context: ...    elif obj.__class__.__name__ == "str":         quoted_string = _quote_string(obj)         # we don't want the ...

[View in documentation](testing_utils.py_docs.md)

### `redirect_stdout`

Occurrences: 1

Context: ...pytest -s captured output (capsys # or contextlib.redirect_stdout) contains any temporary printed strings, followed...

[View in documentation](testing_utils.py_docs.md)

### `regular_failures_info`

Occurrences: 5

Context: ...g with the usual     # pytest failure report.     regular_failures_info = []      errors = None     if hasattr(self._outc...

[View in documentation](testing_utils.py_docs.md)

### `remove_after`

Occurrences: 2

Context: ...nment variables and values to remove on exit.     remove_after = frozenset(k for k in update if k not in env)   ...

[View in documentation](testing_utils.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ... as temp_repo:         model.push_to_hub(tmp_repo.repo_id, token=self._token)     ```     """      def __in...

[View in documentation](testing_utils.py_docs.md)

### `repo_root`

Occurrences: 1

Context: ...= []          # figure out the resolved paths for repo_root, tests, examples, etc.         self._test_file_pa...

[View in documentation](testing_utils.py_docs.md)

### `repo_root_dir`

Occurrences: 2

Context: ... directory of the `examples` test suite        - `repo_root_dir` - the directory of the repository        - `src_...

[View in documentation](testing_utils.py_docs.md)

### `repo_root_dir_str`

Occurrences: 3

Context: ...ts_dir_str`        - `examples_dir_str`        - `repo_root_dir_str`        - `src_dir_str`      Feature 2: Flexible ...

[View in documentation](testing_utils.py_docs.md)

### `repo_url`

Occurrences: 3

Context: ...po_id = f"{namespace}/{repo_id}"             self.repo_url = create_repo(repo_id, token=self.token)      def...

[View in documentation](testing_utils.py_docs.md)

### `report_files`

Occurrences: 10

Context: ... Path(dir).mkdir(parents=True, exist_ok=True)     report_files = {         k: f"{dir}/{k}.txt"         for k in ...

[View in documentation](testing_utils.py_docs.md)

### `require_accelerate`

Occurrences: 1

Context: ...ailable(), "test requires NLTK")(test_case)   def require_accelerate(test_case, min_version: str = ACCELERATE_MIN_VERS...

[View in documentation](testing_utils.py_docs.md)

### `require_apex`

Occurrences: 1

Context: ...le(), "test requires deepspeed")(test_case)   def require_apex(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_apollo_torch`

Occurrences: 1

Context: ...lable(), "test requires GaLore")(test_case)   def require_apollo_torch(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_aqlm`

Occurrences: 1

Context: ...ailable(), "test requires apex")(test_case)   def require_aqlm(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_auto_awq`

Occurrences: 1

Context: ...vailable(), "test requires hqq")(test_case)   def require_auto_awq(test_case):     """     Decorator for auto_awq de...

[View in documentation](testing_utils.py_docs.md)

### `require_auto_round`

Occurrences: 1

Context: ...able(), "test requires autoawq")(test_case)   def require_auto_round(test_case):     """     Decorator for auto_round ...

[View in documentation](testing_utils.py_docs.md)

### `require_av`

Occurrences: 1

Context: ...available, "test requires eetq")(test_case)   def require_av(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_bitsandbytes`

Occurrences: 1

Context: ...lable(), "test requires decord")(test_case)   def require_bitsandbytes(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_bs4`

Occurrences: 1

Context: ...rs, "test of custom tokenizers")(test_case)   def require_bs4(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_clearml`

Occurrences: 1

Context: ...ilable(), "test requires wandb")(test_case)   def require_clearml(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_compressed_tensors`

Occurrences: 1

Context: ... "test requires optimum-quanto")(test_case)   def require_compressed_tensors(test_case):     """     Decorator for compressed_...

[View in documentation](testing_utils.py_docs.md)

### `require_cv2`

Occurrences: 1

Context: ...), "test requires schedulefree")(test_case)   def require_cv2(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_cython`

Occurrences: 1

Context: ...able(), "test requires jumanpp")(test_case)   def require_cython(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_decord`

Occurrences: 1

Context: ...available(), "test requires av")(test_case)   def require_decord(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_deepspeed`

Occurrences: 1

Context: ...able(), "test requires clearml")(test_case)   def require_deepspeed(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_detectron2`

Occurrences: 1

Context: ..., cuda>=11 and torch>=1.7"     )(test_case)   def require_detectron2(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 1

Context: ... device with bf16 support"     )(test_case)   def require_deterministic_for_xpu(test_case):     @wraps(test_case)     def wrapper...

[View in documentation](testing_utils.py_docs.md)

### `require_eetq`

Occurrences: 1

Context: ...ailable(), "test requires spqr")(test_case)   def require_eetq(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_essentia`

Occurrences: 1

Context: ...), "test requires liger_kernel")(test_case)   def require_essentia(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_faiss`

Occurrences: 1

Context: ...), "test requires `detectron2`")(test_case)   def require_faiss(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_fbgemm_gpu`

Occurrences: 1

Context: ...st requires compressed_tensors")(test_case)   def require_fbgemm_gpu(test_case):     """     Decorator for fbgemm_gpu ...

[View in documentation](testing_utils.py_docs.md)

### `require_flash_attn`

Occurrences: 1

Context: ...         )(test_case)      return decorator   def require_flash_attn(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_flash_attn_3`

Occurrences: 1

Context: ...t requires the kernels library")(test_case)   def require_flash_attn_3(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_flute_hadamard`

Occurrences: 1

Context: ...ilable(), "test requires quark")(test_case)   def require_flute_hadamard(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_fp8`

Occurrences: 1

Context: ... device with fp16 support"     )(test_case)   def require_fp8(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_fp_quant`

Occurrences: 1

Context: ...d fast_hadamard_transform"     )(test_case)   def require_fp_quant(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_fsdp`

Occurrences: 1

Context: ...>= {min_version}")(         test_case     )   def require_fsdp(test_case, min_version: str = "1.12.0"):     """ ...

[View in documentation](testing_utils.py_docs.md)

### `require_ftfy`

Occurrences: 1

Context: ...lable(), "test requires vision")(test_case)   def require_ftfy(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_g2p_en`

Occurrences: 1

Context: ...>= {min_version}")(         test_case     )   def require_g2p_en(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_galore_torch`

Occurrences: 1

Context: ... "test requires BeautifulSoup4")(test_case)   def require_galore_torch(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_gguf`

Occurrences: 1

Context: ...  test_case         )      return decorator   def require_gguf(test_case, min_version: str = GGUF_MIN_VERSION): ...

[View in documentation](testing_utils.py_docs.md)

### `require_gptq`

Occurrences: 1

Context: ...d_available(), "test requires tensorboard")   def require_gptq(test_case):     """     Decorator for auto_gptq d...

[View in documentation](testing_utils.py_docs.md)

### `require_grokadamw`

Occurrences: 1

Context: ...ailable(), "test requires LOMO")(test_case)   def require_grokadamw(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_hqq`

Occurrences: 1

Context: ...es gptqmodel or auto-gptq"     )(test_case)   def require_hqq(test_case):     """     Decorator for hqq depende...

[View in documentation](testing_utils.py_docs.md)

### `require_huggingface_hub_greater_or_equal`

Occurrences: 1

Context: ...  test_case         )      return decorator   def require_huggingface_hub_greater_or_equal(version: str):     """     Decorator marking a te...

[View in documentation](testing_utils.py_docs.md)

### `require_intel_extension_for_pytorch`

Occurrences: 1

Context: ...e(), "test requires Torchcodec")(test_case)   def require_intel_extension_for_pytorch(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_jinja`

Occurrences: 1

Context: ...lable(), "test requires rjieba")(test_case)   def require_jinja(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_jmespath`

Occurrences: 1

Context: ...ilable(), "test requires jinja")(test_case)   def require_jmespath(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_jumanpp`

Occurrences: 1

Context: ...ports projection")(         test_case     )   def require_jumanpp(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_kernels`

Occurrences: 1

Context: ..."test requires Flash Attention")(test_case)   def require_kernels(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_large_cpu_ram`

Occurrences: 1

Context: ...e == "mps", "test requires MPS")(test_case)   def require_large_cpu_ram(test_case, memory: float = 80):     """Decorator ...

[View in documentation](testing_utils.py_docs.md)

### `require_levenshtein`

Occurrences: 1

Context: ...lable(), "test requires OpenCV")(test_case)   def require_levenshtein(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_librosa`

Occurrences: 1

Context: ...(), "test requires pyctcdecode")(test_case)   def require_librosa(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_liger_kernel`

Occurrences: 1

Context: ...able(), "test requires librosa")(test_case)   def require_liger_kernel(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_lomo`

Occurrences: 1

Context: ...), "test requires torch-optimi")(test_case)   def require_lomo(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_mistral_common`

Occurrences: 1

Context: ...lable(), "test requires openai")(test_case)   def require_mistral_common(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_natten`

Occurrences: 1

Context: ...ailable(), "test requires Timm")(test_case)   def require_natten(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_nltk`

Occurrences: 1

Context: ...(), "test requires Levenshtein")(test_case)   def require_nltk(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_non_hpu`

Occurrences: 1

Context: ..., "test requires multiple NPUs")(test_case)   def require_non_hpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_non_xpu`

Occurrences: 1

Context: ...e(), "test requires XPU device")(test_case)   def require_non_xpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_onnx`

Occurrences: 1

Context: ...ble(), "test requires jmespath")(test_case)   def require_onnx(test_case):     return unittest.skipUnless(is_onn...

[View in documentation](testing_utils.py_docs.md)

### `require_openai`

Occurrences: 1

Context: ...e(), "test requires torchaudio")(test_case)   def require_openai(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_optimum`

Occurrences: 1

Context: ...), "test requires bitsandbytes")(test_case)   def require_optimum(test_case):     """     Decorator for optimum dep...

[View in documentation](testing_utils.py_docs.md)

### `require_optimum_quanto`

Occurrences: 1

Context: ...le(), "test requires autoround")(test_case)   def require_optimum_quanto(test_case):     """     Decorator for quanto depe...

[View in documentation](testing_utils.py_docs.md)

### `require_optuna`

Occurrences: 1

Context: ...able(), "test requires `faiss`")(test_case)   def require_optuna(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_pandas`

Occurrences: 1

Context: ...e(), "test requires tokenizers")(test_case)   def require_pandas(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_peft`

Occurrences: 1

Context: ..._read_token__ = True         return wrapper   def require_peft(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_phonemizer`

Occurrences: 1

Context: ...able(), "test requires qutlass")(test_case)   def require_phonemizer(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_pretty_midi`

Occurrences: 1

Context: ...ble(), "test requires essentia")(test_case)   def require_pretty_midi(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_pyctcdecode`

Occurrences: 1

Context: ...e(), "test requires phonemizer")(test_case)   def require_pyctcdecode(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_pytesseract`

Occurrences: 1

Context: ...lable(), "test requires pandas")(test_case)   def require_pytesseract(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_pytorch_quantization`

Occurrences: 1

Context: ...(), "test requires PyTesseract")(test_case)   def require_pytorch_quantization(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_quark`

Occurrences: 1

Context: ...e(), "test requires fbgemm-gpu")(test_case)   def require_quark(test_case):     """     Decorator for quark depen...

[View in documentation](testing_utils.py_docs.md)

### `require_qutlass`

Occurrences: 1

Context: ...ble(), "test requires fp_quant")(test_case)   def require_qutlass(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_ray`

Occurrences: 1

Context: ...lable(), "test requires optuna")(test_case)   def require_ray(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...est requires Flash Attention 3")(test_case)   def require_read_token(test_case):     """     A decorator that loads th...

[View in documentation](testing_utils.py_docs.md)

### `require_rjieba`

Occurrences: 1

Context: ...lable(), "test requires g2p_en")(test_case)   def require_rjieba(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_sacremoses`

Occurrences: 1

Context: ..., "test requires SentencePiece")(test_case)   def require_sacremoses(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_schedulefree`

Occurrences: 1

Context: ...le(), "test requires GrokAdamW")(test_case)   def require_schedulefree(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_scipy`

Occurrences: 1

Context: ...ilable(), "test requires Seqio")(test_case)   def require_scipy(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_sentencepiece`

Occurrences: 1

Context: ...e(), "test requires torchaudio")(test_case)   def require_sentencepiece(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_seqio`

Occurrences: 1

Context: ...e(), "test requires Sacremoses")(test_case)   def require_seqio(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_spacy`

Occurrences: 1

Context: ...ailable(), "test requires ftfy")(test_case)   def require_spacy(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_speech`

Occurrences: 1

Context: ...ble(), "test requires TikToken")(test_case)   def require_speech(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_spqr`

Occurrences: 1

Context: ...ailable(), "test requires vptq")(test_case)   def require_spqr(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_sudachi`

Occurrences: 1

Context: ..., "test requires /usr/bin/time")(test_case)   def require_sudachi(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_sudachi_projection`

Occurrences: 1

Context: ...able(), "test requires sudachi")(test_case)   def require_sudachi_projection(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_swanlab`

Occurrences: 1

Context: ...ble(), "test requires Ray/tune")(test_case)   def require_swanlab(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_tensorboard`

Occurrences: 1

Context: ...able(), "test requires optimum")(test_case)   def require_tensorboard(test_case):     """     Decorator for `tensorboar...

[View in documentation](testing_utils.py_docs.md)

### `require_tiktoken`

Occurrences: 1

Context: ...lable(), "test requires cython")(test_case)   def require_tiktoken(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_timm`

Occurrences: 1

Context: ...ailable(), "test requires ONNX")(test_case)   def require_timm(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_tokenizers`

Occurrences: 1

Context: ...ilable(), "test requires Scipy")(test_case)   def require_tokenizers(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...lable(), "test requires natten")(test_case)   def require_torch(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_accelerator`

Occurrences: 1

Context: ...n {memory} GiB of memory",     )(test_case)   def require_torch_accelerator(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_bf16`

Occurrences: 1

Context: ...ires fp8 support")(         test_case     )   def require_torch_bf16(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_fp16`

Occurrences: 1

Context: ...ires accelerator")(         test_case     )   def require_torch_fp16(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_gpu`

Occurrences: 1

Context: ...est requires Torch-TensorRT FX")(test_case)   def require_torch_gpu(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_greater_or_equal`

Occurrences: 1

Context: ...able(), "test requires PyTorch")(test_case)   def require_torch_greater_or_equal(version: str):     """     Decorator marking a te...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 1

Context: ...n {memory} GiB of memory",     )(test_case)   def require_torch_large_accelerator(test_case, memory: float = 20):     """Decorator ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_large_gpu`

Occurrences: 1

Context: ...y} GiB of CPU RAM memory",     )(test_case)   def require_torch_large_gpu(test_case, memory: float = 20):     """Decorator ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_mps`

Occurrences: 1

Context: ...== "cuda", "test requires CUDA")(test_case)   def require_torch_mps(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 1

Context: ...st requires multiple CUDA GPUs")(test_case)   def require_torch_multi_accelerator(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 1

Context: ...ilable(), "test requires spacy")(test_case)   def require_torch_multi_gpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_multi_hpu`

Occurrences: 1

Context: ..., "test requires multiple XPUs")(test_case)   def require_torch_multi_hpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_multi_npu`

Occurrences: 1

Context: ...(), "test requires PyTorch NPU")(test_case)   def require_torch_multi_npu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_multi_xpu`

Occurrences: 1

Context: ...xpu", "test requires a non-XPU")(test_case)   def require_torch_multi_xpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_neuroncore`

Occurrences: 1

Context: ...ble(), "test requires TorchXLA")(test_case)   def require_torch_neuroncore(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_non_multi_accelerator`

Occurrences: 1

Context: ...< 2, "test requires 0 or 1 GPU")(test_case)   def require_torch_non_multi_accelerator(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_non_multi_gpu`

Occurrences: 1

Context: ...ple accelerators")(         test_case     )   def require_torch_non_multi_gpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_npu`

Occurrences: 1

Context: ...Torch NeuronCore")(         test_case     )   def require_torch_npu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_optimi`

Occurrences: 1

Context: ...lable(), "test requires APOLLO")(test_case)   def require_torch_optimi(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_tensorrt_fx`

Occurrences: 1

Context: ...         )(test_case)      return decorator   def require_torch_tensorrt_fx(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_tf32`

Occurrences: 1

Context: ...t_case(*args, **kwargs)      return wrapper   def require_torch_tf32(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_up_to_2_accelerators`

Occurrences: 1

Context: ...test requires 0 or 1 or 2 GPUs")(test_case)   def require_torch_up_to_2_accelerators(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_up_to_2_gpus`

Occurrences: 1

Context: ...st requires 0 or 1 accelerator")(test_case)   def require_torch_up_to_2_gpus(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_xla`

Occurrences: 1

Context: ...r 2 accelerators")(         test_case     )   def require_torch_xla(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torch_xpu`

Occurrences: 1

Context: ...hpu", "test requires a non-HPU")(test_case)   def require_torch_xpu(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torchao`

Occurrences: 1

Context: ...evice = "cpu" else:     torch_device = None   def require_torchao(test_case):     """Decorator marking a test that ...

[View in documentation](testing_utils.py_docs.md)

### `require_torchao_version_greater_or_equal`

Occurrences: 1

Context: ...able(), "test requires torchao")(test_case)   def require_torchao_version_greater_or_equal(torchao_version):     def decorator(test_case):  ...

[View in documentation](testing_utils.py_docs.md)

### `require_torchaudio`

Occurrences: 1

Context: ...el-extension-for-pytorch",     )(test_case)   def require_torchaudio(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torchcodec`

Occurrences: 1

Context: ...(), "test requires Torchvision")(test_case)   def require_torchcodec(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_torchvision`

Occurrences: 1

Context: ...ailable(), "test requires PEFT")(test_case)   def require_torchvision(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_trackio`

Occurrences: 1

Context: ...able(), "test requires swanlab")(test_case)   def require_trackio(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_triton`

Occurrences: 1

Context: ... version >= {min_version}"     )(test_case)   def require_triton(min_version: str = TRITON_MIN_VERSION):     """  ...

[View in documentation](testing_utils.py_docs.md)

### `require_usr_bin_time`

Occurrences: 1

Context: ...):     return shutil.which(cmd) is not None   def require_usr_bin_time(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_vision`

Occurrences: 1

Context: ...tization Toolkit")(         test_case     )   def require_vision(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_vptq`

Occurrences: 1

Context: ...ailable(), "test requires aqlm")(test_case)   def require_vptq(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `require_wandb`

Occurrences: 1

Context: ...able(), "test requires trackio")(test_case)   def require_wandb(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `reset_max_memory_allocated`

Occurrences: 1

Context: ...X_MEMORY_ALLOCATED = {         "cuda": torch.cuda.reset_max_memory_allocated,         "cpu": None,         "default": None,   ...

[View in documentation](testing_utils.py_docs.md)

### `reset_peak_memory_stats`

Occurrences: 3

Context: ..._PEAK_MEMORY_STATS = {         "cuda": torch.cuda.reset_peak_memory_stats,         "cpu": None,         "default": None,   ...

[View in documentation](testing_utils.py_docs.md)

### `result_key`

Occurrences: 2

Context: ...       most recent versions.         """         (result_key, result) = max(             self.unpacked(),     ...

[View in documentation](testing_utils.py_docs.md)

### `retry_count`

Occurrences: 8

Context: ...        def wrapper(*args, **kwargs):             retry_count = 1              while retry_count < max_attempts...

[View in documentation](testing_utils.py_docs.md)

### `return_stdout`

Occurrences: 2

Context: ...):     pass   def run_command(command: list[str], return_stdout=False):     """     Runs `command` with `subproce...

[View in documentation](testing_utils.py_docs.md)

### `return_value`

Occurrences: 1

Context: ...patch("huggingface_hub.utils._headers.get_token", return_value=token):                     return test_case(*arg...

[View in documentation](testing_utils.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...flaky_test(config):     target_attrs = [         "rms_norm_eps",         "layer_norm_eps",         "norm_eps",  ...

[View in documentation](testing_utils.py_docs.md)

### `run_command`

Occurrences: 1

Context: ...ubprocessCallException(Exception):     pass   def run_command(command: list[str], return_stdout=False):     """...

[View in documentation](testing_utils.py_docs.md)

### `run_first`

Occurrences: 1

Context: ...       return wrapper      return decorator   def run_first(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `run_slow`

Occurrences: 1

Context: ...True, USE_TF=False) def test_something():         run_slow = os.getenv("RUN_SLOW", False) use_tf = os.getenv...

[View in documentation](testing_utils.py_docs.md)

### `run_test_in_subprocess`

Occurrences: 1

Context: ...     return pytest.mark.order(1)(test_case)   def run_test_in_subprocess(test_case, target_func, inputs=None, timeout=None...

[View in documentation](testing_utils.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 1

Context: ...      test_case.fail(f"{results['error']}")   def run_test_using_subprocess(func):     """     To decorate a test to run in a...

[View in documentation](testing_utils.py_docs.md)

### `run_until_complete`

Occurrences: 1

Context: ...loop = asyncio.get_event_loop()     result = loop.run_until_complete(         _stream_subprocess(cmd, env=env, stdin=s...

[View in documentation](testing_utils.py_docs.md)

### `schedule_free`

Occurrences: 1

Context: ...nstalled.     https://github.com/facebookresearch/schedule_free     """     return unittest.skipUnless(is_schedul...

[View in documentation](testing_utils.py_docs.md)

### `sci_mode`

Occurrences: 8

Context: ...stderr}")   def _format_tensor(t, indent_level=0, sci_mode=None):     """Format torch's tensor in a pretty w...

[View in documentation](testing_utils.py_docs.md)

### `score`

Occurrences: 13

Context: ... p in expectation_key)      @staticmethod     def score(properties: DeviceProperties, other: DeviceProper...

[View in documentation](testing_utils.py_docs.md)

### `sequence_classification_class`

Occurrences: 1

Context: ...on_answering_class": "ForQuestionAnswering",     "sequence_classification_class": "ForSequenceClassification",     "token_classif...

[View in documentation](testing_utils.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...         env = self.get_env()     ```"""      def setUp(self):         # get_auto_remove_tmp_dir feature:...

[View in documentation](testing_utils.py_docs.md)

### `set_config_for_less_flaky_test`

Occurrences: 1

Context: ...ecting to find {what} in output: f{out_pr}"   def set_config_for_less_flaky_test(config):     target_attrs = [         "rms_norm_e...

[View in documentation](testing_utils.py_docs.md)

### `set_initial_training_values`

Occurrences: 1

Context: ...taloader()      initial_training_values = trainer.set_initial_training_values(         args=training_args,         dataloader=t...

[View in documentation](testing_utils.py_docs.md)

### `set_model_for_less_flaky_test`

Occurrences: 1

Context: ...tr(getattr(config, attr), target_attr, 1.0)   def set_model_for_less_flaky_test(model):     # Another way to make sure norm layer...

[View in documentation](testing_utils.py_docs.md)

### `set_printoptions`

Occurrences: 2

Context: ...rmat regarding scientific notation.         torch.set_printoptions(sci_mode=sci_mode)          t_str = " " * 4 * ind...

[View in documentation](testing_utils.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...verbosity()     try:         transformers_logging.set_verbosity(level)         yield     finally:         transfo...

[View in documentation](testing_utils.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...      >>> msg = "Testing 1, 2, 3"     >>> logging.set_verbosity_info()     >>> logger = logging.get_logger("transforme...

[View in documentation](testing_utils.py_docs.md)

### `shard_checkpoint`

Occurrences: 2

Context: ...       except ImportError as exc:             if "shard_checkpoint" in str(exc):                 # EETQ 1.0.0 is cur...

[View in documentation](testing_utils.py_docs.md)

### `shlex`

Occurrences: 2

Context: ...import multiprocessing import os import re import shlex import shutil import subprocess import sys import...

[View in documentation](testing_utils.py_docs.md)

### `short_test_summary`

Occurrences: 2

Context: ...XEf"  # emulate -rA (used in summary_passes() and short_test_summary())      # Skip the `passes` report, as it starts ...

[View in documentation](testing_utils.py_docs.md)

### `should_finalize_buf`

Occurrences: 8

Context: ... be combined together (into one line)             should_finalize_buf = x_expanded              # the recursive call re...

[View in documentation](testing_utils.py_docs.md)

### `should_finalize_x`

Occurrences: 4

Context: ...be separated from subsequent elements             should_finalize_x = x_expanded or len(f"{' ' * (4 * (indent + 1))}"...

[View in documentation](testing_utils.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...rocessing import os import re import shlex import shutil import subprocess import sys import tempfile impo...

[View in documentation](testing_utils.py_docs.md)

### `side_effect`

Occurrences: 1

Context: ...             urllib3.connectionpool.log, "debug", side_effect=patched_with_thread_info(urllib3.connectionpool.l...

[View in documentation](testing_utils.py_docs.md)

### `side_effect_values`

Occurrences: 3

Context: ...per_epoch   def evaluate_side_effect_factory(     side_effect_values: list[dict[str, float]], ) -> Generator[dict[str,...

[View in documentation](testing_utils.py_docs.md)

### `signature_names`

Occurrences: 2

Context: ...  """     signature = inspect.signature(func)     signature_names = [param.name for param_name, param in signature....

[View in documentation](testing_utils.py_docs.md)

### `skip`

Occurrences: 20

Context: ...tionflags,     )     from _pytest.outcomes import skip     from _pytest.pathlib import import_path     f...

[View in documentation](testing_utils.py_docs.md)

### `skip_cuda_tests`

Occurrences: 5

Context: ...iles_to_test> """   def preprocess_string(string, skip_cuda_tests):     """Prepare a docstring or a `.md` file to b...

[View in documentation](testing_utils.py_docs.md)

### `skip_if_not_implemented`

Occurrences: 3

Context: ....skip(reason="test is too slow")(test_case)   def skip_if_not_implemented(test_func):     @functools.wraps(test_func)     d...

[View in documentation](testing_utils.py_docs.md)

### `slow`

Occurrences: 5

Context: ...turn pytest.mark.is_agent_test()(test_case)   def slow(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `solves`

Occurrences: 1

Context: ...directories with different depths. This     class solves this problem by sorting out all the basic paths a...

[View in documentation](testing_utils.py_docs.md)

### `source_lines`

Occurrences: 4

Context: ...     """              def _find_lineno(self, obj, source_lines):                 """Doctest code does not take i...

[View in documentation](testing_utils.py_docs.md)

### `spec_fn`

Occurrences: 2

Context: ...y to import the function directly                 spec_fn = getattr(device_spec_module, attribute_name)    ...

[View in documentation](testing_utils.py_docs.md)

### `src_dir`

Occurrences: 2

Context: ..._dir` - the directory of the repository        - `src_dir` - the directory of `src` (i.e. where the `transf...

[View in documentation](testing_utils.py_docs.md)

### `src_dir_str`

Occurrences: 3

Context: ...s_dir_str`        - `repo_root_dir_str`        - `src_dir_str`      Feature 2: Flexible auto-removable temporar...

[View in documentation](testing_utils.py_docs.md)

### `stack_from_inspect`

Occurrences: 3

Context: ...# from the most recent frame to the top frame     stack_from_inspect = inspect.stack()     # but visit from the top fr...

[View in documentation](testing_utils.py_docs.md)

### `start_methohd`

Occurrences: 2

Context: ...int(os.environ.get("PYTEST_TIMEOUT", "600"))      start_methohd = "spawn"     ctx = multiprocessing.get_context(s...

[View in documentation](testing_utils.py_docs.md)

### `steps_per_epoch`

Occurrences: 2

Context: ...ining_args.per_device_train_batch_size,     )     steps_per_epoch = initial_training_values[1]      return steps_pe...

[View in documentation](testing_utils.py_docs.md)

### `subprocess`

Occurrences: 23

Context: ...rt os import re import shlex import shutil import subprocess import sys import tempfile import threading impor...

[View in documentation](testing_utils.py_docs.md)

### `subsequent`

Occurrences: 2

Context: ...ethod, so `_patched_tearDown` won't be run by the subsequent tests if they     # have only test failures that ...

[View in documentation](testing_utils.py_docs.md)

### `sudachi_projection`

Occurrences: 1

Context: ...   """     Decorator marking a test that requires sudachi_projection     """     return unittest.skipUnless(is_sudachi...

[View in documentation](testing_utils.py_docs.md)

### `summary_errors`

Occurrences: 1

Context: ...tw = create_terminal_writer(config, f)         tr.summary_errors()      with open(report_files["warnings"], "w") a...

[View in documentation](testing_utils.py_docs.md)

### `summary_failures`

Occurrences: 2

Context: ...tw = create_terminal_writer(config, f)         tr.summary_failures()      # config.option.tbstyle = "short" # short ...

[View in documentation](testing_utils.py_docs.md)

### `summary_failures_short`

Occurrences: 2

Context: ...n:02.2f}s {rep.when:<8} {rep.nodeid}\n")      def summary_failures_short(tr):         # expecting that the reports were --...

[View in documentation](testing_utils.py_docs.md)

### `summary_passes`

Occurrences: 2

Context: ....reportchars = "wPpsxXEf"  # emulate -rA (used in summary_passes() and short_test_summary())      # Skip the `pass...

[View in documentation](testing_utils.py_docs.md)

### `summary_short`

Occurrences: 2

Context: ...      "passes",             "stats",             "summary_short",             "warnings",         ]     }      # ...

[View in documentation](testing_utils.py_docs.md)

### `summary_stats`

Occurrences: 1

Context: ...tw = create_terminal_writer(config, f)         tr.summary_stats()      # restore:     tr._tw = orig_writer     tr...

[View in documentation](testing_utils.py_docs.md)

### `summary_warnings`

Occurrences: 2

Context: ...tw = create_terminal_writer(config, f)         tr.summary_warnings()  # normal warnings         tr.summary_warnings(...

[View in documentation](testing_utils.py_docs.md)

### `t_str`

Occurrences: 23

Context: ... representation instead the tensor itself         t_str = str(t)          # remove `tensor( ... )` so kee...

[View in documentation](testing_utils.py_docs.md)

### `target_args`

Occurrences: 16

Context: ...odule_or_class, attr_name, _parse_call_info_func, target_args):     """     Patch a callerable `attr_name` of a...

[View in documentation](testing_utils.py_docs.md)

### `target_attr`

Occurrences: 4

Context: ...epsilon",         "batch_norm_eps",     ]     for target_attr in target_attrs:         setattr(config, target_a...

[View in documentation](testing_utils.py_docs.md)

### `target_attrs`

Occurrences: 5

Context: ...  def set_config_for_less_flaky_test(config):     target_attrs = [         "rms_norm_eps",         "layer_norm_e...

[View in documentation](testing_utils.py_docs.md)

### `target_func`

Occurrences: 5

Context: ...est_case)   def run_test_in_subprocess(test_case, target_func, inputs=None, timeout=None):     """     To run a...

[View in documentation](testing_utils.py_docs.md)

### `target_names`

Occurrences: 2

Context: .... (Some models don't set it from its config.)     target_names = (         "LayerNorm",         "GroupNorm",    ...

[View in documentation](testing_utils.py_docs.md)

### `task_done`

Occurrences: 1

Context: ...t_queue.get(timeout=timeout)         output_queue.task_done()     except Exception as e:         process.term...

[View in documentation](testing_utils.py_docs.md)

### `tb_next`

Occurrences: 3

Context: ...e:             captured_frames.append(frame)      tb_next = None     for frame_info in reversed(captured_fr...

[View in documentation](testing_utils.py_docs.md)

### `tearDown`

Occurrences: 9

Context: ...r: ", "")) * 1024         return max_rss      def tearDown(self):         # get_auto_remove_tmp_dir feature:...

[View in documentation](testing_utils.py_docs.md)

### `teardown_tmp_dirs`

Occurrences: 4

Context: ...  # get_auto_remove_tmp_dir feature:         self.teardown_tmp_dirs = []          # figure out the resolved paths for...

[View in documentation](testing_utils.py_docs.md)

### `temp_repo`

Occurrences: 2

Context: ...      with TemporaryHubRepo(token=self._token) as temp_repo:             ...      Upon exiting the context, t...

[View in documentation](testing_utils.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...import shutil import subprocess import sys import tempfile import threading import time import traceback imp...

[View in documentation](testing_utils.py_docs.md)

### `test_case`

Occurrences: 284

Context: ...GENT_TESTS", default=False)   def is_staging_test(test_case):     """     Decorator marking a test as a stagi...

[View in documentation](testing_utils.py_docs.md)

### `test_class`

Occurrences: 2

Context: ...T_CURRENT_TEST", "").split(" ")[0]     test_file, test_class, test_name = full_test_name.split("::")      # fr...

[View in documentation](testing_utils.py_docs.md)

### `test_code_context`

Occurrences: 4

Context: ... s = fp.read()         source = Source(s)         test_code_context = "\n".join(source.getstatement(test_lineno - 1)....

[View in documentation](testing_utils.py_docs.md)

### `test_file`

Occurrences: 5

Context: ....get("PYTEST_CURRENT_TEST", "").split(" ")[0]     test_file, test_class, test_name = full_test_name.split("::...

[View in documentation](testing_utils.py_docs.md)

### `test_file_dir`

Occurrences: 2

Context: ...he current test file path (=`__file__`)        - `test_file_dir` - the directory containing the current test file...

[View in documentation](testing_utils.py_docs.md)

### `test_file_dir_str`

Occurrences: 3

Context: ...objects:         - `test_file_path_str`        - `test_file_dir_str`        - `tests_dir_str`        - `examples_dir_...

[View in documentation](testing_utils.py_docs.md)

### `test_file_path`

Occurrences: 2

Context: ...pathlib` objects (all fully resolved):         - `test_file_path` - the current test file path (=`__file__`)      ...

[View in documentation](testing_utils.py_docs.md)

### `test_file_path_str`

Occurrences: 2

Context: ...trings, rather than `pathlib` objects:         - `test_file_path_str`        - `test_file_dir_str`        - `tests_dir...

[View in documentation](testing_utils.py_docs.md)

### `test_frame`

Occurrences: 6

Context: ...e, _actual_test_class = test_file, test_class     test_frame, test_obj, test_method = None, None, None     for...

[View in documentation](testing_utils.py_docs.md)

### `test_func`

Occurrences: 3

Context: ...o slow")(test_case)   def skip_if_not_implemented(test_func):     @functools.wraps(test_func)     def wrapper...

[View in documentation](testing_utils.py_docs.md)

### `test_func_ref`

Occurrences: 8

Context: ...ors,             etc.)     """      def decorator(test_func_ref):         @functools.wraps(test_func_ref)        ...

[View in documentation](testing_utils.py_docs.md)

### `test_info`

Occurrences: 10

Context: ...ource.getstatement(caller_lineno - 1).lines)      test_info = f"test:\n\n{full_test_name}\n\n{'-' * 80}\n\nte...

[View in documentation](testing_utils.py_docs.md)

### `test_instance`

Occurrences: 1

Context: ...s:         for error_entry in errors:             test_instance, (exc_type, exc_obj, exc_tb) = error_entry       ...

[View in documentation](testing_utils.py_docs.md)

### `test_lineno`

Occurrences: 5

Context: ...ame)     caller_lineno = caller_frame.lineno      test_lineno = line_number      # Get the code context in the ...

[View in documentation](testing_utils.py_docs.md)

### `test_method`

Occurrences: 17

Context: ...= test_file, test_class     test_frame, test_obj, test_method = None, None, None     for frame in reversed(stac...

[View in documentation](testing_utils.py_docs.md)

### `test_modeling_vit`

Occurrences: 1

Context: ...: exc_type.__name__,                     "file": "test_modeling_vit.py",                     "line": 237,  # get_deep...

[View in documentation](testing_utils.py_docs.md)

### `test_name`

Occurrences: 7

Context: ...ST", "").split(" ")[0]     test_file, test_class, test_name = full_test_name.split("::")      # from the most...

[View in documentation](testing_utils.py_docs.md)

### `test_obj`

Occurrences: 9

Context: ...est_class = test_file, test_class     test_frame, test_obj, test_method = None, None, None     for frame in ...

[View in documentation](testing_utils.py_docs.md)

### `test_something`

Occurrences: 1

Context: ...::      @mockenv(RUN_SLOW=True, USE_TF=False) def test_something():         run_slow = os.getenv("RUN_SLOW", False...

[View in documentation](testing_utils.py_docs.md)

### `test_traceback`

Occurrences: 5

Context: ...ame_info.frame.f_lineno)         tb_next = tb     test_traceback = tb      origin_method_being_patched = frame_of_...

[View in documentation](testing_utils.py_docs.md)

### `test_whatever`

Occurrences: 3

Context: ...te a unique temporary dir:      ```python     def test_whatever(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](testing_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import logging     >>> from transformers.testing_utils import CaptureLogger      >>> msg = "Testing 1, 2...

[View in documentation](testing_utils.py_docs.md)

### `tests`

Occurrences: 110

Context: ...ator marking a test as a staging test.      Those tests will run using the staging environment of hugging...

[View in documentation](testing_utils.py_docs.md)

### `tests_dir`

Occurrences: 8

Context: ...__     caller__file__ = inspect.stack()[1][1]     tests_dir = os.path.abspath(os.path.dirname(caller__file__)...

[View in documentation](testing_utils.py_docs.md)

### `tests_dir_str`

Occurrences: 3

Context: ..._path_str`        - `test_file_dir_str`        - `tests_dir_str`        - `examples_dir_str`        - `repo_root_...

[View in documentation](testing_utils.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...values to check eager/sdpa matches)     attrs = ["text_config", "vision_config", "text_encoder", "audio_encoder...

[View in documentation](testing_utils.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...es)     attrs = ["text_config", "vision_config", "text_encoder", "audio_encoder", "decoder"]     for attr in att...

[View in documentation](testing_utils.py_docs.md)

### `that`

Occurrences: 157

Context: ...(test_case):     """     Decorator marking a test that requires BeautifulSoup4. These tests are skipped ...

[View in documentation](testing_utils.py_docs.md)

### `thread_id`

Occurrences: 2

Context: ...l_args_list) == len(self._extra_info)         for thread_id, call in zip(self._extra_info, self.mock.call_arg...

[View in documentation](testing_utils.py_docs.md)

### `threading`

Occurrences: 3

Context: ...port subprocess import sys import tempfile import threading import time import traceback import types import ...

[View in documentation](testing_utils.py_docs.md)

### `time`

Occurrences: 14

Context: ...mport sys import tempfile import threading import time import traceback import types import unittest fro...

[View in documentation](testing_utils.py_docs.md)

### `tmp_dir`

Occurrences: 29

Context: ...ken         with tempfile.TemporaryDirectory() as tmp_dir:             repo_id = Path(tmp_dir).name        ...

[View in documentation](testing_utils.py_docs.md)

### `tmp_repo`

Occurrences: 1

Context: ...f._token) as temp_repo:         model.push_to_hub(tmp_repo.repo_id, token=self._token)     ```     """      ...

[View in documentation](testing_utils.py_docs.md)

### `to_2tuple`

Occurrences: 1

Context: ...            assert lines[-1].strip() == "}"   def to_2tuple(x):     if isinstance(x, collections.abc.Iterable...

[View in documentation](testing_utils.py_docs.md)

### `to_capture`

Occurrences: 4

Context: ..._patched_obj = None      captured_frames = []     to_capture = False     # From the most outer (i.e. python's ...

[View in documentation](testing_utils.py_docs.md)

### `token_classification_class`

Occurrences: 1

Context: ...ication_class": "ForSequenceClassification",     "token_classification_class": "ForTokenClassification", }   if is_torch_avail...

[View in documentation](testing_utils.py_docs.md)

### `tokenization_bart`

Occurrences: 1

Context: ...er = logging.get_logger("transformers.models.bart.tokenization_bart")     >>> with CaptureLogger(logger) as cl:     ....

[View in documentation](testing_utils.py_docs.md)

### `tooslow`

Occurrences: 2

Context: ..._run_slow_tests, "test is slow")(test_case)   def tooslow(test_case):     """     Decorator marking a test ...

[View in documentation](testing_utils.py_docs.md)

### `torch`

Occurrences: 93

Context: ...ication", }   if is_torch_available():     import torch      IS_ROCM_SYSTEM = torch.version.hip is not No...

[View in documentation](testing_utils.py_docs.md)

### `torch_accelerator_module`

Occurrences: 2

Context: ...ore than {memory} GiB of memory")(test_case)      torch_accelerator_module = getattr(torch, torch_device)      return unitte...

[View in documentation](testing_utils.py_docs.md)

### `torch_compile`

Occurrences: 1

Context: ...  def patched(*args, **kwargs):             # In `torch_compile`, all arguments except `model` is keyword only ar...

[View in documentation](testing_utils.py_docs.md)

### `torch_device`

Occurrences: 40

Context: ...  return unittest.skipUnless(backend_device_count(torch_device) > 1, "test requires multiple accelerators")(    ...

[View in documentation](testing_utils.py_docs.md)

### `torchao_version`

Occurrences: 3

Context: ...e)   def require_torchao_version_greater_or_equal(torchao_version):     def decorator(test_case):         correct_t...

[View in documentation](testing_utils.py_docs.md)

### `torchrun`

Occurrences: 3

Context: ..., _parse_call_info, target_args=("a", "b"))   def torchrun(script: str, nproc_per_node: int, is_torchrun: bo...

[View in documentation](testing_utils.py_docs.md)

### `total_calls`

Occurrences: 2

Context: ...   assert counter["HEAD"] == 1     assert counter.total_calls == 1     ```     """      def __enter__(self):   ...

[View in documentation](testing_utils.py_docs.md)

### `total_memory`

Occurrences: 2

Context: ...less(         torch.cuda.get_device_properties(0).total_memory / 1024**3 > memory,         f"test requires a GPU...

[View in documentation](testing_utils.py_docs.md)

### `total_train_batch_size`

Occurrences: 1

Context: ...rgs,         dataloader=train_dataloader,         total_train_batch_size=training_args.per_device_train_batch_size,     ) ...

[View in documentation](testing_utils.py_docs.md)

### `traceback`

Occurrences: 8

Context: ...port tempfile import threading import time import traceback import types import unittest from collections imp...

[View in documentation](testing_utils.py_docs.md)

### `train_dataloader`

Occurrences: 2

Context: ...ner) -> int:     training_args = trainer.args     train_dataloader = trainer.get_train_dataloader()      initial_tra...

[View in documentation](testing_utils.py_docs.md)

### `training_args`

Occurrences: 3

Context: ...get_steps_per_epoch(trainer: Trainer) -> int:     training_args = trainer.args     train_dataloader = trainer.get...

[View in documentation](testing_utils.py_docs.md)

### `transformers`

Occurrences: 9

Context: ..., delete_repo from packaging import version  from transformers import Trainer from transformers import logging a...

[View in documentation](testing_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...>>> from transformers import logging     >>> from transformers.testing_utils import CaptureLogger      >>> msg = "Testing 1, 2...

[View in documentation](testing_utils.py_docs.md)

### `transformers_logging`

Occurrences: 5

Context: ...mport Trainer from transformers import logging as transformers_logging  from .integrations import (     is_clearml_avail...

[View in documentation](testing_utils.py_docs.md)

### `type_changed`

Occurrences: 2

Context: ...type(list(obj.values())[idx - 1])                 type_changed = current_type != prev_type                 if ty...

[View in documentation](testing_utils.py_docs.md)

### `types`

Occurrences: 9

Context: ...ort threading import time import traceback import types import unittest from collections import UserDict,...

[View in documentation](testing_utils.py_docs.md)

### `typing`

Occurrences: 2

Context: ... io import StringIO from pathlib import Path from typing import Any, Optional, Union from unittest import ...

[View in documentation](testing_utils.py_docs.md)

### `unexpected_keys`

Occurrences: 5

Context: ...spec(output, hub_spec):     missing_keys = []     unexpected_keys = []     all_field_names = {field.name for field ...

[View in documentation](testing_utils.py_docs.md)

### `uniq_delta`

Occurrences: 2

Context: ...me     port at once.     """     port = 29500     uniq_delta = pytest_xdist_worker_id()     return port + uniq...

[View in documentation](testing_utils.py_docs.md)

### `unittest`

Occurrences: 156

Context: ... import time import traceback import types import unittest from collections import UserDict, defaultdict fro...

[View in documentation](testing_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...y, Optional, Union from unittest import mock from unittest.mock import patch  import httpx import urllib3 from hu...

[View in documentation](testing_utils.py_docs.md)

### `unpack_device_properties`

Occurrences: 2

Context: ...:         return (torch_device, None, None)   def unpack_device_properties(     properties: Optional[PackedDeviceProperties]...

[View in documentation](testing_utils.py_docs.md)

### `unpacked`

Occurrences: 2

Context: ...ind_expectation(get_device_properties())      def unpacked(self) -> list[tuple[DeviceProperties, Any]]:     ...

[View in documentation](testing_utils.py_docs.md)

### `update_after`

Occurrences: 2

Context: ...ment variables and values to restore on exit.     update_after = {k: env[k] for k in stomped}     # Environment ...

[View in documentation](testing_utils.py_docs.md)

### `update_mapping_from_spec`

Occurrences: 4

Context: ...          torch_device = device_name          def update_mapping_from_spec(device_fn_dict: dict[str, Callable], attribute_na...

[View in documentation](testing_utils.py_docs.md)

### `urllib3`

Occurrences: 4

Context: ...m unittest.mock import patch  import httpx import urllib3 from huggingface_hub import create_repo, delete_r...

[View in documentation](testing_utils.py_docs.md)

### `use_deterministic_algorithms`

Occurrences: 2

Context: ..._enabled()             try:                 torch.use_deterministic_algorithms(True)                 return test_case(*args, **k...

[View in documentation](testing_utils.py_docs.md)

### `use_one_line_repr`

Occurrences: 2

Context: ...returning one-line representation             def use_one_line_repr(obj):                 # interable types          ...

[View in documentation](testing_utils.py_docs.md)

### `use_tf`

Occurrences: 1

Context: ...:         run_slow = os.getenv("RUN_SLOW", False) use_tf = os.getenv("USE_TF", False)      """     return ...

[View in documentation](testing_utils.py_docs.md)

### `variance_epsilon`

Occurrences: 1

Context: ...2d",     )     target_attrs = ["eps", "epsilon", "variance_epsilon"]     if is_torch_available() and isinstance(mode...

[View in documentation](testing_utils.py_docs.md)

### `version`

Occurrences: 36

Context: ...rt create_repo, delete_repo from packaging import version  from transformers import Trainer from transforme...

[View in documentation](testing_utils.py_docs.md)

### `virtual_memory`

Occurrences: 1

Context: ...l      return unittest.skipUnless(         psutil.virtual_memory().total / 1024**3 > memory,         f"test requir...

[View in documentation](testing_utils.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ... eager/sdpa matches)     attrs = ["text_config", "vision_config", "text_encoder", "audio_encoder", "decoder"]    ...

[View in documentation](testing_utils.py_docs.md)

### `wait_before_retry`

Occurrences: 8

Context: ...r.values())   def is_flaky(max_attempts: int = 5, wait_before_retry: Optional[float] = None, description: Optional[st...

[View in documentation](testing_utils.py_docs.md)

### `with_traceback`

Occurrences: 2

Context: ....captured_failures      raise captured_exceptions.with_traceback(captured_traceback)   def _patch_with_call_info(m...

[View in documentation](testing_utils.py_docs.md)

### `workers`

Occurrences: 2

Context: ...code}\n\n"             f"The combined stderr from workers follows:\n{stderr}"         )      # check that t...

[View in documentation](testing_utils.py_docs.md)

### `wrap`

Occurrences: 2

Context: ...f patched_with_thread_info(func):             def wrap(*args, **kwargs):                 self._extra_inf...

[View in documentation](testing_utils.py_docs.md)

### `wrapper`

Occurrences: 16

Context: ...st_func):     @functools.wraps(test_func)     def wrapper(*args, **kwargs):         try:             return...

[View in documentation](testing_utils.py_docs.md)

### `write_sep`

Occurrences: 2

Context: ...    if not reports:             return         tr.write_sep("=", "FAILURES SHORT STACK")         for rep in r...

[View in documentation](testing_utils.py_docs.md)

### `x_expanded`

Occurrences: 3

Context: ...t_indent):             buf.append(x)              x_expanded = "\n" in buf[-1]             not_last_element = ...

[View in documentation](testing_utils.py_docs.md)

