# Keywords: __init__.py

**File**: `src/transformers/models/deprecated/realm/__init__.py`
**Keywords extracted**: 19

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](__init__.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING  from ....utils import _LazyModule from ....utils...

[View in documentation](__init__.py_docs.md)

### `_LazyModule`

Occurrences: 2

Context: ...yping import TYPE_CHECKING  from ....utils import _LazyModule from ....utils.import_utils import define_import_...

[View in documentation](__init__.py_docs.md)

### `configuration_realm`

Occurrences: 1

Context: ...ne_import_structure   if TYPE_CHECKING:     from .configuration_realm import *     from .modeling_realm import *     fr...

[View in documentation](__init__.py_docs.md)

### `define_import_structure`

Occurrences: 2

Context: ...rt _LazyModule from ....utils.import_utils import define_import_structure   if TYPE_CHECKING:     from .configuration_realm...

[View in documentation](__init__.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... from ....utils import _LazyModule from ....utils.import_utils import define_import_structure   if TYPE_CHECKING...

[View in documentation](__init__.py_docs.md)

### `modeling_realm`

Occurrences: 1

Context: ...     from .configuration_realm import *     from .modeling_realm import *     from .retrieval_realm import *     f...

[View in documentation](__init__.py_docs.md)

### `module_spec`

Occurrences: 1

Context: ...(__name__, _file, define_import_structure(_file), module_spec=__spec__) ...

[View in documentation](__init__.py_docs.md)

### `retrieval_realm`

Occurrences: 1

Context: ...ort *     from .modeling_realm import *     from .retrieval_realm import *     from .tokenization_realm import *   ...

[View in documentation](__init__.py_docs.md)

### `tokenization_realm`

Occurrences: 1

Context: ...rt *     from .retrieval_realm import *     from .tokenization_realm import *     from .tokenization_realm_fast import...

[View in documentation](__init__.py_docs.md)

### `tokenization_realm_fast`

Occurrences: 1

Context: ...*     from .tokenization_realm import *     from .tokenization_realm_fast import * else:     import sys      _file = global...

[View in documentation](__init__.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING  from ....utils import _Lazy...

[View in documentation](__init__.py_docs.md)

