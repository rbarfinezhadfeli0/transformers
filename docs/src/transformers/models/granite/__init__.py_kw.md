# Keywords: __init__.py

**File**: `src/transformers/models/granite/__init__.py`
**Keywords extracted**: 13

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 EleutherAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](__init__.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING  from ...utils import _LazyModule from ...utils.i...

[View in documentation](__init__.py_docs.md)

### `_LazyModule`

Occurrences: 2

Context: ...typing import TYPE_CHECKING  from ...utils import _LazyModule from ...utils.import_utils import define_import_s...

[View in documentation](__init__.py_docs.md)

### `configuration_granite`

Occurrences: 1

Context: ...ne_import_structure   if TYPE_CHECKING:     from .configuration_granite import *     from .modeling_granite import * else...

[View in documentation](__init__.py_docs.md)

### `define_import_structure`

Occurrences: 2

Context: ...ort _LazyModule from ...utils.import_utils import define_import_structure   if TYPE_CHECKING:     from .configuration_grani...

[View in documentation](__init__.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...G  from ...utils import _LazyModule from ...utils.import_utils import define_import_structure   if TYPE_CHECKING...

[View in documentation](__init__.py_docs.md)

### `modeling_granite`

Occurrences: 1

Context: ...   from .configuration_granite import *     from .modeling_granite import * else:     import sys      _file = global...

[View in documentation](__init__.py_docs.md)

### `module_spec`

Occurrences: 1

Context: ...(__name__, _file, define_import_structure(_file), module_spec=__spec__) ...

[View in documentation](__init__.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING  from ...utils import _LazyM...

[View in documentation](__init__.py_docs.md)

