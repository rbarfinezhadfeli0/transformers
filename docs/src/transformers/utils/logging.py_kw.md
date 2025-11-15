# Keywords: logging.py

**File**: `src/transformers/utils/logging.py`
**Keywords extracted**: 59

---

## Keyword Index

### `EmptyTqdm`

Occurrences: 2

Context: ...s)   logging.Logger.info_once = info_once   class EmptyTqdm:     """Dummy tqdm which doesn't do anything.""" ...

[View in documentation](logging.py_docs.md)

### `HuggingFace`

Occurrences: 7

Context: ...> None:     """Disable the default handler of the HuggingFace Transformers's root logger."""      _configure_li...

[View in documentation](logging.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...        return         _default_handler = logging.StreamHandler()  # Set sys.stderr as stream.         # set defa...

[View in documentation](logging.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...eback):         return   class _tqdm_cls:     def __call__(self, *args, **kwargs):         if _tqdm_active: ...

[View in documentation](logging.py_docs.md)

### `__enter__`

Occurrences: 1

Context: ...         return          return empty_fn      def __enter__(self):         return self      def __exit__(self...

[View in documentation](logging.py_docs.md)

### `__exit__`

Occurrences: 1

Context: ...def __enter__(self):         return self      def __exit__(self, type_, value, traceback):         return   ...

[View in documentation](logging.py_docs.md)

### `__getattr__`

Occurrences: 1

Context: ...lf):         return iter(self._iterator)      def __getattr__(self, _):         """Return empty function."""   ...

[View in documentation](logging.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Dummy tqdm which doesn't do anything."""      def __init__(self, *args, **kwargs):  # pylint: disable=unused...

[View in documentation](logging.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...lf._iterator = args[0] if args else None      def __iter__(self):         return iter(self._iterator)      d...

[View in documentation](logging.py_docs.md)

### `_configure_library_root_logger`

Occurrences: 10

Context: ...turn logging.getLogger(_get_library_name())   def _configure_library_root_logger() -> None:     global _default_handler      with ...

[View in documentation](logging.py_docs.md)

### `_get_default_logging_level`

Occurrences: 2

Context: ...t hf_hub_utils.are_progress_bars_disabled()   def _get_default_logging_level():     """     If TRANSFORMERS_VERBOSITY env var ...

[View in documentation](logging.py_docs.md)

### `_get_library_name`

Occurrences: 3

Context: ...            )     return _default_log_level   def _get_library_name() -> str:     return __name__.split(".")[0]   def...

[View in documentation](logging.py_docs.md)

### `_get_library_root_logger`

Occurrences: 15

Context: ...) -> str:     return __name__.split(".")[0]   def _get_library_root_logger() -> logging.Logger:     return logging.getLogger...

[View in documentation](logging.py_docs.md)

### `_reset_library_root_logger`

Occurrences: 1

Context: ...      library_root_logger.propagate = is_ci   def _reset_library_root_logger() -> None:     global _default_handler      with ...

[View in documentation](logging.py_docs.md)

### `_tqdm_cls`

Occurrences: 2

Context: ... type_, value, traceback):         return   class _tqdm_cls:     def __call__(self, *args, **kwargs):        ...

[View in documentation](logging.py_docs.md)

### `add_handler`

Occurrences: 1

Context: ..._root_logger().addHandler(_default_handler)   def add_handler(handler: logging.Handler) -> None:     """adds a ...

[View in documentation](logging.py_docs.md)

### `are_progress_bars_disabled`

Occurrences: 1

Context: ... logging.WARNING  _tqdm_active = not hf_hub_utils.are_progress_bars_disabled()   def _get_default_logging_level():     """    ...

[View in documentation](logging.py_docs.md)

### `auto`

Occurrences: 1

Context: ...ngface_hub.utils as hf_hub_utils from tqdm import auto as tqdm_lib   _lock = threading.Lock() _default_h...

[View in documentation](logging.py_docs.md)

### `captureWarnings`

Occurrences: 3

Context: ... WARN,  # NOQA     WARNING, ) from logging import captureWarnings as _captureWarnings  import huggingface_hub.utils...

[View in documentation](logging.py_docs.md)

### `disable_default_handler`

Occurrences: 1

Context: ...` level."""     return set_verbosity(ERROR)   def disable_default_handler() -> None:     """Disable the default handler of ...

[View in documentation](logging.py_docs.md)

### `disable_progress_bar`

Occurrences: 1

Context: ...rue     hf_hub_utils.enable_progress_bars()   def disable_progress_bar():     """Disable tqdm progress bar."""     globa...

[View in documentation](logging.py_docs.md)

### `disable_progress_bars`

Occurrences: 1

Context: ..._active     _tqdm_active = False     hf_hub_utils.disable_progress_bars() ...

[View in documentation](logging.py_docs.md)

### `disable_propagation`

Occurrences: 1

Context: ...ibrary_root_logger().removeHandler(handler)   def disable_propagation() -> None:     """     Disable propagation of the...

[View in documentation](logging.py_docs.md)

### `empty_fn`

Occurrences: 2

Context: ...        """Return empty function."""          def empty_fn(*args, **kwargs):  # pylint: disable=unused-argum...

[View in documentation](logging.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...ot_logger().removeHandler(_default_handler)   def enable_default_handler() -> None:     """Enable the default handler of t...

[View in documentation](logging.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._get_library_root_logger().propagate = True   def enable_explicit_format() -> None:     """     Enable explicit formatting...

[View in documentation](logging.py_docs.md)

### `enable_progress_bar`

Occurrences: 1

Context: ...e enabled."""     return bool(_tqdm_active)   def enable_progress_bar():     """Enable tqdm progress bar."""     global...

[View in documentation](logging.py_docs.md)

### `enable_progress_bars`

Occurrences: 1

Context: ...m_active     _tqdm_active = True     hf_hub_utils.enable_progress_bars()   def disable_progress_bar():     """Disable tq...

[View in documentation](logging.py_docs.md)

### `enable_propagation`

Occurrences: 1

Context: ...get_library_root_logger().propagate = False   def enable_propagation() -> None:     """     Enable propagation of the ...

[View in documentation](logging.py_docs.md)

### `env_level_str`

Occurrences: 5

Context: ...t - fall back to `_default_log_level`     """     env_level_str = os.getenv("TRANSFORMERS_VERBOSITY", None)     i...

[View in documentation](logging.py_docs.md)

### `functools`

Occurrences: 3

Context: ...der the License. """Logging utilities."""  import functools import logging import os import sys import thread...

[View in documentation](logging.py_docs.md)

### `get_lock`

Occurrences: 2

Context: ... tqdm_lib.tqdm.set_lock(*args, **kwargs)      def get_lock(self):         if _tqdm_active:             retur...

[View in documentation](logging.py_docs.md)

### `get_log_levels_dict`

Occurrences: 1

Context: ...ing.NOTSET)         _default_handler = None   def get_log_levels_dict():     return log_levels   def captureWarnings(ca...

[View in documentation](logging.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...o the library's root logger.     """     logger = get_logger("py.warnings")      if not logger.handlers:      ...

[View in documentation](logging.py_docs.md)

### `get_verbosity`

Occurrences: 1

Context: ...logger()     return logging.getLogger(name)   def get_verbosity() -> int:     """     Return the current level fo...

[View in documentation](logging.py_docs.md)

### `hf_hub_utils`

Occurrences: 4

Context: ..._captureWarnings  import huggingface_hub.utils as hf_hub_utils from tqdm import auto as tqdm_lib   _lock = threa...

[View in documentation](logging.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport captureWarnings as _captureWarnings  import huggingface_hub.utils as hf_hub_utils from tqdm import auto as tq...

[View in documentation](logging.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...mport captureWarnings as _captureWarnings  import huggingface_hub.utils as hf_hub_utils from tqdm import auto as tqdm_lib...

[View in documentation](logging.py_docs.md)

### `info_once`

Occurrences: 3

Context: ...e = warning_once   @functools.lru_cache(None) def info_once(self, *args, **kwargs):     """     This method i...

[View in documentation](logging.py_docs.md)

### `is_ci`

Occurrences: 2

Context: ..._default_handler.setFormatter(formatter)          is_ci = os.getenv("CI") is not None and os.getenv("CI")...

[View in documentation](logging.py_docs.md)

### `is_progress_bar_enabled`

Occurrences: 1

Context: ...dm_lib.tqdm.get_lock()   tqdm = _tqdm_cls()   def is_progress_bar_enabled() -> bool:     """Return a boolean indicating whe...

[View in documentation](logging.py_docs.md)

### `library_root_logger`

Occurrences: 7

Context: ...configuration to the library root logger.         library_root_logger = _get_library_root_logger()         library_root...

[View in documentation](logging.py_docs.md)

### `log_levels`

Occurrences: 5

Context: ... _default_handler: logging.Handler | None = None  log_levels = {     "detail": logging.DEBUG,  # will also pri...

[View in documentation](logging.py_docs.md)

### `logging`

Occurrences: 46

Context: ..."""Logging utilities."""  import functools import logging import os import sys import threading from loggin...

[View in documentation](logging.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...gger.warning_advice = warning_advice   @functools.lru_cache(None) def warning_once(self, *args, **kwargs):   ...

[View in documentation](logging.py_docs.md)

### `no_advisory_warnings`

Occurrences: 2

Context: ... this     warning will not be printed     """     no_advisory_warnings = os.getenv("TRANSFORMERS_NO_ADVISORY_WARNINGS") ...

[View in documentation](logging.py_docs.md)

### `remove_handler`

Occurrences: 1

Context: ...t_library_root_logger().addHandler(handler)   def remove_handler(handler: logging.Handler) -> None:     """removes...

[View in documentation](logging.py_docs.md)

### `reset_format`

Occurrences: 1

Context: ...s")         handler.setFormatter(formatter)   def reset_format() -> None:     """     Resets the formatting for ...

[View in documentation](logging.py_docs.md)

### `set_lock`

Occurrences: 2

Context: ...       return EmptyTqdm(*args, **kwargs)      def set_lock(self, *args, **kwargs):         self._lock = None...

[View in documentation](logging.py_docs.md)

### `set_verbosity`

Occurrences: 5

Context: ...t_library_root_logger().getEffectiveLevel()   def set_verbosity(verbosity: int) -> None:     """     Set the verb...

[View in documentation](logging.py_docs.md)

### `set_verbosity_debug`

Occurrences: 1

Context: ...level."""     return set_verbosity(WARNING)   def set_verbosity_debug():     """Set the verbosity to the `DEBUG` level....

[View in documentation](logging.py_docs.md)

### `set_verbosity_error`

Occurrences: 1

Context: ...` level."""     return set_verbosity(DEBUG)   def set_verbosity_error():     """Set the verbosity to the `ERROR` level....

[View in documentation](logging.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...t_library_root_logger().setLevel(verbosity)   def set_verbosity_info():     """Set the verbosity to the `INFO` level."...

[View in documentation](logging.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...O` level."""     return set_verbosity(INFO)   def set_verbosity_warning():     """Set the verbosity to the `WARNING` leve...

[View in documentation](logging.py_docs.md)

### `threading`

Occurrences: 2

Context: ...ctools import logging import os import sys import threading from logging import (     CRITICAL,  # NOQA     D...

[View in documentation](logging.py_docs.md)

### `tqdm`

Occurrences: 9

Context: ...import huggingface_hub.utils as hf_hub_utils from tqdm import auto as tqdm_lib   _lock = threading.Lock(...

[View in documentation](logging.py_docs.md)

### `tqdm_lib`

Occurrences: 4

Context: ...ub.utils as hf_hub_utils from tqdm import auto as tqdm_lib   _lock = threading.Lock() _default_handler: logg...

[View in documentation](logging.py_docs.md)

### `warning_advice`

Occurrences: 3

Context: ...andlers:         handler.setFormatter(None)   def warning_advice(self, *args, **kwargs):     """     This method i...

[View in documentation](logging.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...= warning_advice   @functools.lru_cache(None) def warning_once(self, *args, **kwargs):     """     This method i...

[View in documentation](logging.py_docs.md)

