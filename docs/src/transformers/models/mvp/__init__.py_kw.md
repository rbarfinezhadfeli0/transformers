# Keywords: __init__.py

**File**: `src/transformers/models/mvp/__init__.py`
**Keywords extracted**: 17

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](__init__.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING  from ...utils import _LazyModule from ...utils.i...

[View in documentation](__init__.py_docs.md)

### `_LazyModule`

Occurrences: 2

Context: ...typing import TYPE_CHECKING  from ...utils import _LazyModule from ...utils.import_utils import define_import_s...

[View in documentation](__init__.py_docs.md)

### `configuration_mvp`

Occurrences: 1

Context: ...ne_import_structure   if TYPE_CHECKING:     from .configuration_mvp import *     from .modeling_mvp import *     from...

[View in documentation](__init__.py_docs.md)

### `define_import_structure`

Occurrences: 2

Context: ...ort _LazyModule from ...utils.import_utils import define_import_structure   if TYPE_CHECKING:     from .configuration_mvp i...

[View in documentation](__init__.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...G  from ...utils import _LazyModule from ...utils.import_utils import define_import_structure   if TYPE_CHECKING...

[View in documentation](__init__.py_docs.md)

### `modeling_mvp`

Occurrences: 1

Context: ...G:     from .configuration_mvp import *     from .modeling_mvp import *     from .tokenization_mvp import *     ...

[View in documentation](__init__.py_docs.md)

### `module_spec`

Occurrences: 1

Context: ...(__name__, _file, define_import_structure(_file), module_spec=__spec__) ...

[View in documentation](__init__.py_docs.md)

### `tokenization_mvp`

Occurrences: 1

Context: ...mport *     from .modeling_mvp import *     from .tokenization_mvp import *     from .tokenization_mvp_fast import *...

[View in documentation](__init__.py_docs.md)

### `tokenization_mvp_fast`

Occurrences: 1

Context: ...t *     from .tokenization_mvp import *     from .tokenization_mvp_fast import * else:     import sys      _file = global...

[View in documentation](__init__.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING  from ...utils import _LazyM...

[View in documentation](__init__.py_docs.md)

