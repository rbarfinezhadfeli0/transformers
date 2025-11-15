# Keywords: hub_kernels.py

**File**: `src/transformers/integrations/hub_kernels.py`
**Keywords extracted**: 66

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ENTION_FUNCTIONS     from ..modeling_utils import ALL_ATTENTION_FUNCTIONS      actual_attn_name = attn_implementation.split...

[View in documentation](hub_kernels.py_docs.md)

### `ALL_MASK_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ed cache.     """     from ..masking_utils import ALL_MASK_ATTENTION_FUNCTIONS     from ..modeling_utils import ALL_ATTENTION_FU...

[View in documentation](hub_kernels.py_docs.md)

### `Callable`

Occurrences: 2

Context: .... import os import re from collections.abc import Callable from functools import partial from types import M...

[View in documentation](hub_kernels.py_docs.md)

### `ENV_VARS_TRUE_VALUES`

Occurrences: 2

Context: ...t lazy_import_flash_attention from ..utils import ENV_VARS_TRUE_VALUES, logging from ..utils.import_utils import is_kern...

[View in documentation](hub_kernels.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...     mapping[kernel_name] = kernel         except FileNotFoundError:             mapping[kernel_name] = None      els...

[View in documentation](hub_kernels.py_docs.md)

### `GeluTanh`

Occurrences: 2

Context: ...              )             }         },         "GeluTanh": {             "cuda": {                 Mode.IN...

[View in documentation](hub_kernels.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](hub_kernels.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...vailable(MIN_VERSION="0.10.2"):             raise ImportError(                 "kernels uses an incompatible ve...

[View in documentation](hub_kernels.py_docs.md)

### `LayerRepository`

Occurrences: 21

Context: ...    from kernels import (         Device,         LayerRepository,         Mode,         get_kernel,         regist...

[View in documentation](hub_kernels.py_docs.md)

### `ModuleType`

Occurrences: 4

Context: ...e from functools import partial from types import ModuleType from typing import Optional, Union  from ..modeli...

[View in documentation](hub_kernels.py_docs.md)

### `MultiScaleDeformableAttention`

Occurrences: 2

Context: ...nion[Device, str], LayerRepository]] = {         "MultiScaleDeformableAttention": {             "cuda": LayerRepository(         ...

[View in documentation](hub_kernels.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...l from types import ModuleType from typing import Optional, Union  from ..modeling_flash_attention_utils imp...

[View in documentation](hub_kernels.py_docs.md)

### `RuntimeError`

Occurrences: 3

Context: ..._init__(self, *args, **kwargs):             raise RuntimeError("LayerRepository requires `kernels` to be install...

[View in documentation](hub_kernels.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion=rev)     except Exception as e:         raise ValueError(f"An error occurred while trying to load from '{r...

[View in documentation](hub_kernels.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...decorator      class LayerRepository:         def __init__(self, *args, **kwargs):             raise Runtime...

[View in documentation](hub_kernels.py_docs.md)

### `actual_attn_name`

Occurrences: 5

Context: ...odeling_utils import ALL_ATTENTION_FUNCTIONS      actual_attn_name = attn_implementation.split("|")[1] if "|" in att...

[View in documentation](hub_kernels.py_docs.md)

### `attention_wrapper`

Occurrences: 4

Context: ...nd_register_attn_kernel(attn_implementation: str, attention_wrapper: Optional[Callable] = None) -> None:     """     ...

[View in documentation](hub_kernels.py_docs.md)

### `attn_implementation`

Occurrences: 12

Context: ...t[str, Optional[ModuleType]] = {}   def is_kernel(attn_implementation: Optional[str]) -> bool:     """Check whether `at...

[View in documentation](hub_kernels.py_docs.md)

### `attn_wrapper`

Occurrences: 1

Context: ... repo like "kernels-community/flash-mla".         attn_wrapper: a callable for the wrapper around the attention ...

[View in documentation](hub_kernels.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...tions under the License. import os import re from collections.abc import Callable from functools import partial fro...

[View in documentation](hub_kernels.py_docs.md)

### `decorator`

Occurrences: 2

Context: ...el_forward_from_hub(*args, **kwargs):         def decorator(cls):             return cls          return deco...

[View in documentation](hub_kernels.py_docs.md)

### `flash_attention`

Occurrences: 1

Context: ...ls.import_utils import is_kernels_available from .flash_attention import flash_attention_forward   logger = logging...

[View in documentation](hub_kernels.py_docs.md)

### `flash_attention_forward`

Occurrences: 2

Context: ...is_kernels_available from .flash_attention import flash_attention_forward   logger = logging.get_logger(__name__)  try:    ...

[View in documentation](hub_kernels.py_docs.md)

### `flash_attn_var_len`

Occurrences: 1

Context: ...ormers` we             have a wrapper around the `flash_attn_var_len` call, and the same goes for `sdpa` and `eager`. ...

[View in documentation](hub_kernels.py_docs.md)

### `flash_attn_varlen_func`

Occurrences: 1

Context: ...correctly wrap the kernel     if hasattr(kernel, "flash_attn_varlen_func"):         if attention_wrapper is None:         ...

[View in documentation](hub_kernels.py_docs.md)

### `force_import`

Occurrences: 1

Context: ...rnel)         lazy_import_flash_attention(kernel, force_import=True)     elif kernel_name is not None:         k...

[View in documentation](hub_kernels.py_docs.md)

### `func_name`

Occurrences: 2

Context: ...rnel_name = kernel_name.replace("-", "_")         func_name = f"is_{new_kernel_name}_available"          try:...

[View in documentation](hub_kernels.py_docs.md)

### `functools`

Occurrences: 1

Context: ...port re from collections.abc import Callable from functools import partial from types import ModuleType from ...

[View in documentation](hub_kernels.py_docs.md)

### `get_kernel`

Occurrences: 4

Context: ...e,         LayerRepository,         Mode,         get_kernel,         register_kernel_mapping,         replace...

[View in documentation](hub_kernels.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import flash_attention_forward   logger = logging.get_logger(__name__)  try:     from kernels import (        ...

[View in documentation](hub_kernels.py_docs.md)

### `has_key`

Occurrences: 3

Context: ...        )             }         },     }      def has_key(d, key):         return key in d or any(isinstanc...

[View in documentation](hub_kernels.py_docs.md)

### `import_module`

Occurrences: 2

Context: ..."          try:             utils_mod = importlib.import_module("..utils.import_utils", __package__)             ...

[View in documentation](hub_kernels.py_docs.md)

### `import_utils`

Occurrences: 2

Context: ...import ENV_VARS_TRUE_VALUES, logging from ..utils.import_utils import is_kernels_available from .flash_attention...

[View in documentation](hub_kernels.py_docs.md)

### `importlib`

Occurrences: 3

Context: ...ernel_name}_available from ..utils         import importlib          new_kernel_name = kernel_name.replace("-...

[View in documentation](hub_kernels.py_docs.md)

### `is_kernel`

Occurrences: 2

Context: ...PPING: dict[str, Optional[ModuleType]] = {}   def is_kernel(attn_implementation: Optional[str]) -> bool:     ...

[View in documentation](hub_kernels.py_docs.md)

### `is_kernel_available`

Occurrences: 4

Context: ...("..utils.import_utils", __package__)             is_kernel_available = getattr(utils_mod, func_name, None)         exc...

[View in documentation](hub_kernels.py_docs.md)

### `is_kernels_available`

Occurrences: 2

Context: ..._VALUES, logging from ..utils.import_utils import is_kernels_available from .flash_attention import flash_attention_forw...

[View in documentation](hub_kernels.py_docs.md)

### `kernel_function`

Occurrences: 3

Context: ...tention_wrapper = flash_attention_forward         kernel_function = partial(attention_wrapper, implementation=kerne...

[View in documentation](hub_kernels.py_docs.md)

### `kernel_name`

Occurrences: 26

Context: ...U kernels`."         )      # Extract repo_id and kernel_name from the string     if ":" in actual_attn_name:  ...

[View in documentation](hub_kernels.py_docs.md)

### `kernels`

Occurrences: 31

Context: ...ger = logging.get_logger(__name__)  try:     from kernels import (         Device,         LayerRepository,...

[View in documentation](hub_kernels.py_docs.md)

### `layer_name`

Occurrences: 18

Context: ..._TRUE_VALUES      def use_kernel_forward_from_hub(layer_name: str):         if _kernels_enabled:             f...

[View in documentation](hub_kernels.py_docs.md)

### `lazy_import_flash_attention`

Occurrences: 2

Context: ...ion  from ..modeling_flash_attention_utils import lazy_import_flash_attention from ..utils import ENV_VARS_TRUE_VALUES, logging...

[View in documentation](hub_kernels.py_docs.md)

### `lazy_load_kernel`

Occurrences: 2

Context: ...K_ATTENTION_FUNCTIONS["flash_attention_2"])   def lazy_load_kernel(kernel_name: str, mapping: dict[str, Optional[Mod...

[View in documentation](hub_kernels.py_docs.md)

### `liger_kernels`

Occurrences: 3

Context: ...y(                     repo_id="kernels-community/liger_kernels",                     layer_name="LigerRMSNorm", ...

[View in documentation](hub_kernels.py_docs.md)

### `load_and_register_attn_kernel`

Occurrences: 1

Context: ...?$", attn_implementation) is not None     )   def load_and_register_attn_kernel(attn_implementation: str, attention_wrapper: Opti...

[View in documentation](hub_kernels.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ..., which calls the paged cache.     """     from ..masking_utils import ALL_MASK_ATTENTION_FUNCTIONS     from ..mo...

[View in documentation](hub_kernels.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...leType from typing import Optional, Union  from ..modeling_flash_attention_utils import lazy_import_flash_attention from ..utils i...

[View in documentation](hub_kernels.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ls import ALL_MASK_ATTENTION_FUNCTIONS     from ..modeling_utils import ALL_ATTENTION_FUNCTIONS      actual_attn_n...

[View in documentation](hub_kernels.py_docs.md)

### `new_kernel_name`

Occurrences: 2

Context: ...le from ..utils         import importlib          new_kernel_name = kernel_name.replace("-", "_")         func_name...

[View in documentation](hub_kernels.py_docs.md)

### `parent`

Occurrences: 1

Context: ...  # Try to import the module "{kernel_name}" from parent package level             try:                 mo...

[View in documentation](hub_kernels.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ections.abc import Callable from functools import partial from types import ModuleType from typing import O...

[View in documentation](hub_kernels.py_docs.md)

### `register_kernel_mapping`

Occurrences: 5

Context: ...sitory,         Mode,         get_kernel,         register_kernel_mapping,         replace_kernel_forward_from_hub,     )  ...

[View in documentation](hub_kernels.py_docs.md)

### `register_kernel_mapping_transformers`

Occurrences: 2

Context: ...and has_key(v, key) for v in d.values())      def register_kernel_mapping_transformers(mapping=None):         if mapping is None:       ...

[View in documentation](hub_kernels.py_docs.md)

### `replace_kernel_forward_from_hub`

Occurrences: 4

Context: ..._kernel,         register_kernel_mapping,         replace_kernel_forward_from_hub,     )      _TRANSFORMERS_USE_HUB_KERNELS = os.en...

[View in documentation](hub_kernels.py_docs.md)

### `repo_id`

Occurrences: 31

Context: ...         "cuda": LayerRepository(                 repo_id="kernels-community/deformable-detr",             ...

[View in documentation](hub_kernels.py_docs.md)

### `types`

Occurrences: 1

Context: ...mport Callable from functools import partial from types import ModuleType from typing import Optional, Un...

[View in documentation](hub_kernels.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import partial from types import ModuleType from typing import Optional, Union  from ..modeling_flash_att...

[View in documentation](hub_kernels.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 4

Context: ..._USE_HUB_KERNELS in ENV_VARS_TRUE_VALUES      def use_kernel_forward_from_hub(layer_name: str):         if _kernels_enabled:   ...

[View in documentation](hub_kernels.py_docs.md)

### `utils_mod`

Occurrences: 2

Context: ...kernel_name}_available"          try:             utils_mod = importlib.import_module("..utils.import_utils",...

[View in documentation](hub_kernels.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ..._hub(layer_name)         else:             logger.warning_once(                 f"kernels hub usage is disabled ...

[View in documentation](hub_kernels.py_docs.md)

