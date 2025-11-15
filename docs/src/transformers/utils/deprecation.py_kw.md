# Keywords: deprecation.py

**File**: `src/transformers/utils/deprecation.py`
**Keywords extracted**: 39

---

## Keyword Index

### `Action`

Occurrences: 13

Context: ...ailable():     import torch  # noqa: F401   class Action(ExplicitEnum):     NONE = "none"     NOTIFY = "no...

[View in documentation](deprecation.py_docs.md)

### `DeprecationWarning`

Occurrences: 1

Context: ...not is_torchdynamo_compiling():                 # DeprecationWarning is ignored by default, so we use FutureWarning in...

[View in documentation](deprecation.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...version  from .. import __version__ from . import ExplicitEnum, is_torch_available, is_torchdynamo_compiling   #...

[View in documentation](deprecation.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ...precationWarning is ignored by default, so we use FutureWarning instead                 warnings.warn(message, Fu...

[View in documentation](deprecation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](deprecation.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...faults to `False`):             Whether to raise `ValueError` if current `transformers` version is greater or ...

[View in documentation](deprecation.py_docs.md)

### `__version__`

Occurrences: 3

Context: ...t wraps  import packaging.version  from .. import __version__ from . import ExplicitEnum, is_torch_available, i...

[View in documentation](deprecation.py_docs.md)

### `additional_message`

Occurrences: 4

Context: ...False,     raise_if_both_names: bool = False,     additional_message: str | None = None, ):     """     Function or me...

[View in documentation](deprecation.py_docs.md)

### `current_version`

Occurrences: 2

Context: ...ed_version = packaging.version.parse(version)     current_version = packaging.version.parse(__version__)     is_gre...

[View in documentation](deprecation.py_docs.md)

### `deprecate_kwarg`

Occurrences: 3

Context: ...LWAYS = "notify_always"     RAISE = "raise"   def deprecate_kwarg(     old_name: str,     version: str,     new_nam...

[View in documentation](deprecation.py_docs.md)

### `deprecated_version`

Occurrences: 2

Context: ...w a deprecation warning         ```      """      deprecated_version = packaging.version.parse(version)     current_ve...

[View in documentation](deprecation.py_docs.md)

### `do_reduce_labels`

Occurrences: 4

Context: ...      @deprecate_kwarg("reduce_labels", new_name="do_reduce_labels", version="6.0.0")         def my_function(do_red...

[View in documentation](deprecation.py_docs.md)

### `func_name`

Occurrences: 8

Context: ...ame (just for better warning message)             func_name = func.__name__             if is_instance_method...

[View in documentation](deprecation.py_docs.md)

### `function_named_args`

Occurrences: 3

Context: ...age         sig = inspect.signature(func)         function_named_args = set(sig.parameters.keys())         is_instance_...

[View in documentation](deprecation.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the License. import inspect import warnings from functools import wraps  import packaging.version  from .. i...

[View in documentation](deprecation.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sions and # limitations under the License. import inspect import warnings from functools import wraps  impo...

[View in documentation](deprecation.py_docs.md)

### `is_class_method`

Occurrences: 2

Context: ...ce_method = "self" in function_named_args         is_class_method = "cls" in function_named_args          @wraps(fu...

[View in documentation](deprecation.py_docs.md)

### `is_greater_or_equal_version`

Occurrences: 3

Context: ...ersion = packaging.version.parse(__version__)     is_greater_or_equal_version = current_version >= deprecated_version      if i...

[View in documentation](deprecation.py_docs.md)

### `is_instance_method`

Occurrences: 2

Context: ...n_named_args = set(sig.parameters.keys())         is_instance_method = "self" in function_named_args         is_class_...

[View in documentation](deprecation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..... import __version__ from . import ExplicitEnum, is_torch_available, is_torchdynamo_compiling   # This is needed in c...

[View in documentation](deprecation.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._ from . import ExplicitEnum, is_torch_available, is_torchdynamo_compiling   # This is needed in case we deprecate a kwarg o...

[View in documentation](deprecation.py_docs.md)

### `max_size`

Occurrences: 4

Context: ...ent:          ```python         @deprecate_kwarg("max_size", version="6.0.0")         def my_function(max_si...

[View in documentation](deprecation.py_docs.md)

### `minimum_action`

Occurrences: 11

Context: ... = f"{args[0].__name__}.{func_name}"              minimum_action = Action.NONE             message = None         ...

[View in documentation](deprecation.py_docs.md)

### `my_function`

Occurrences: 4

Context: ...="do_reduce_labels", version="6.0.0")         def my_function(do_reduce_labels):             print(do_reduce_la...

[View in documentation](deprecation.py_docs.md)

### `new_name`

Occurrences: 11

Context: ...e_kwarg(     old_name: str,     version: str,     new_name: str | None = None,     warn_if_greater_or_equal_...

[View in documentation](deprecation.py_docs.md)

### `notify_always`

Occurrences: 1

Context: ..."none"     NOTIFY = "notify"     NOTIFY_ALWAYS = "notify_always"     RAISE = "raise"   def deprecate_kwarg(     o...

[View in documentation](deprecation.py_docs.md)

### `old_name`

Occurrences: 12

Context: ...s"     RAISE = "raise"   def deprecate_kwarg(     old_name: str,     version: str,     new_name: str | None ...

[View in documentation](deprecation.py_docs.md)

### `packaging.version`

Occurrences: 3

Context: ...port warnings from functools import wraps  import packaging.version  from .. import __version__ from . import Explici...

[View in documentation](deprecation.py_docs.md)

### `raise_if_both_names`

Occurrences: 4

Context: ...se_if_greater_or_equal_version: bool = False,     raise_if_both_names: bool = False,     additional_message: str | None...

[View in documentation](deprecation.py_docs.md)

### `raise_if_greater_or_equal_version`

Occurrences: 4

Context: ...rn_if_greater_or_equal_version: bool = False,     raise_if_greater_or_equal_version: bool = False,     raise_if_both_names: bool = Fa...

[View in documentation](deprecation.py_docs.md)

### `reduce_labels`

Occurrences: 2

Context: ...ent:          ```python         @deprecate_kwarg("reduce_labels", new_name="do_reduce_labels", version="6.0.0")  ...

[View in documentation](deprecation.py_docs.md)

### `torch`

Occurrences: 2

Context: ...eing compiled if is_torch_available():     import torch  # noqa: F401   class Action(ExplicitEnum):     N...

[View in documentation](deprecation.py_docs.md)

### `version`

Occurrences: 24

Context: ...ngs from functools import wraps  import packaging.version  from .. import __version__ from . import Explici...

[View in documentation](deprecation.py_docs.md)

### `version_message`

Occurrences: 4

Context: ...sion      if is_greater_or_equal_version:         version_message = f"and removed starting from version {version}" ...

[View in documentation](deprecation.py_docs.md)

### `warn_if_greater_or_equal_version`

Occurrences: 4

Context: ...ersion: str,     new_name: str | None = None,     warn_if_greater_or_equal_version: bool = False,     raise_if_greater_or_equal_vers...

[View in documentation](deprecation.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...itations under the License. import inspect import warnings from functools import wraps  import packaging.ver...

[View in documentation](deprecation.py_docs.md)

### `wrapped_func`

Occurrences: 2

Context: ...tion_named_args          @wraps(func)         def wrapped_func(*args, **kwargs):             # Get class + funct...

[View in documentation](deprecation.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...nd will be removed in version {version}"      def wrapper(func):         # Required for better warning mess...

[View in documentation](deprecation.py_docs.md)

### `wraps`

Occurrences: 2

Context: ...ort inspect import warnings from functools import wraps  import packaging.version  from .. import __versi...

[View in documentation](deprecation.py_docs.md)

