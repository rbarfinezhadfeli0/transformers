# Keywords: download.py

**File**: `src/transformers/cli/download.py`
**Keywords extracted**: 13

---

## Keyword Index

### `Annotated`

Occurrences: 5

Context: ...limitations under the License. from typing import Annotated, Optional  import typer   def download(     model...

[View in documentation](download.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...er from the Hub."""     from ..models.auto import AutoModel, AutoTokenizer      AutoModel.from_pretrained(   ...

[View in documentation](download.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... Hub."""     from ..models.auto import AutoModel, AutoTokenizer      AutoModel.from_pretrained(         model_id,...

[View in documentation](download.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](download.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: ...r.Argument(help="The model ID to download")],     cache_dir: Annotated[Optional[str], typer.Option(help="Dire...

[View in documentation](download.py_docs.md)

### `download`

Occurrences: 2

Context: ...ng import Annotated, Optional  import typer   def download(     model_id: Annotated[str, typer.Argument(help...

[View in documentation](download.py_docs.md)

### `force_download`

Occurrences: 5

Context: ...lp="Directory where to save files.")] = None,     force_download: Annotated[         bool, typer.Option(help="If s...

[View in documentation](download.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...to import AutoModel, AutoTokenizer      AutoModel.from_pretrained(         model_id, cache_dir=cache_dir, force_dow...

[View in documentation](download.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...tated, Optional  import typer   def download(     model_id: Annotated[str, typer.Argument(help="The model ID...

[View in documentation](download.py_docs.md)

### `trust_remote_code`

Occurrences: 5

Context: ... are already cached locally.")     ] = False,     trust_remote_code: Annotated[         bool,         typer.Option(  ...

[View in documentation](download.py_docs.md)

### `typer`

Occurrences: 5

Context: ...e. from typing import Annotated, Optional  import typer   def download(     model_id: Annotated[str, type...

[View in documentation](download.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Annotated, Optional  import typer   def do...

[View in documentation](download.py_docs.md)

