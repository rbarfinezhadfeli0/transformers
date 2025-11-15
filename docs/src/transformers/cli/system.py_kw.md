# Keywords: system.py

**File**: `src/transformers/cli/system.py`
**Keywords extracted**: 46

---

## Keyword Index

### `Annotated`

Occurrences: 2

Context: ...t io import os import platform from typing import Annotated, Optional  import huggingface_hub import typer  f...

[View in documentation](system.py_docs.md)

### `DeepSpeed`

Occurrences: 1

Context: ...ate config": f"{accelerate_config_str}",         "DeepSpeed version": f"{deepspeed_version}",         "PyTorc...

[View in documentation](system.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...   print("\nCopy-and-paste the text below in your GitHub issue and FILL OUT the two last points.\n")     p...

[View in documentation](system.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](system.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...pSpeed version": f"{deepspeed_version}",         "PyTorch version (accelerator?)": f"{pt_version} ({pt_acce...

[View in documentation](system.py_docs.md)

### `__version__`

Occurrences: 8

Context: ...port huggingface_hub import typer  from .. import __version__ from ..integrations.deepspeed import is_deepspeed...

[View in documentation](system.py_docs.md)

### `_format_dict`

Occurrences: 2

Context: ...e and FILL OUT the two last points.\n")     print(_format_dict(info))      return info   def version() -> None: ...

[View in documentation](system.py_docs.md)

### `accelerate`

Occurrences: 4

Context: ...  Optional[str],         typer.Argument(help="The accelerate config file to use for the default values in the ...

[View in documentation](system.py_docs.md)

### `accelerate.commands.config`

Occurrences: 1

Context: ...ailable():         import accelerate         from accelerate.commands.config import default_config_file, load_config_from_file...

[View in documentation](system.py_docs.md)

### `accelerate_config`

Occurrences: 5

Context: ...n__      accelerate_version = "not installed"     accelerate_config = accelerate_config_str = "not found"      if is_...

[View in documentation](system.py_docs.md)

### `accelerate_config_file`

Occurrences: 3

Context: ...ble,     is_torch_xpu_available, )   def env(     accelerate_config_file: Annotated[         Optional[str],         typer....

[View in documentation](system.py_docs.md)

### `accelerate_config_str`

Occurrences: 3

Context: ...version = "not installed"     accelerate_config = accelerate_config_str = "not found"      if is_accelerate_available(): ...

[View in documentation](system.py_docs.md)

### `accelerate_version`

Occurrences: 3

Context: ...afetensors_version = safetensors.__version__      accelerate_version = "not installed"     accelerate_config = acceler...

[View in documentation](system.py_docs.md)

### `contextlib`

Occurrences: 2

Context: ...sformers env     transformers version """  import contextlib import io import os import platform from typing i...

[View in documentation](system.py_docs.md)

### `deepspeed`

Occurrences: 4

Context: ...r  from .. import __version__ from ..integrations.deepspeed import is_deepspeed_available from ..utils import...

[View in documentation](system.py_docs.md)

### `deepspeed_version`

Occurrences: 3

Context: ...vailable:             pt_accelerator = "HPU"      deepspeed_version = "not installed"     if is_deepspeed_available()...

[View in documentation](system.py_docs.md)

### `default_config_file`

Occurrences: 2

Context: ...te         from accelerate.commands.config import default_config_file, load_config_from_file          accelerate_versio...

[View in documentation](system.py_docs.md)

### `get_device_name`

Occurrences: 4

Context: ...ll in>"             info["GPU type"] = torch.cuda.get_device_name()         elif pt_xpu_available:             info...

[View in documentation](system.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...rm from typing import Annotated, Optional  import huggingface_hub import typer  from .. import __version__ from ..i...

[View in documentation](system.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ... is_deepspeed_available from ..utils import (     is_accelerate_available,     is_torch_available,     is_torch_hpu_availab...

[View in documentation](system.py_docs.md)

### `is_available`

Occurrences: 1

Context: ..._version__         pt_cuda_available = torch.cuda.is_available()         pt_xpu_available = is_torch_xpu_availab...

[View in documentation](system.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ... __version__ from ..integrations.deepspeed import is_deepspeed_available from ..utils import (     is_accelerate_available...

[View in documentation](system.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: .....utils import (     is_accelerate_available,     is_torch_available,     is_torch_hpu_available,     is_torch_npu_ava...

[View in documentation](system.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 2

Context: ...accelerate_available,     is_torch_available,     is_torch_hpu_available,     is_torch_npu_available,     is_torch_xpu_ava...

[View in documentation](system.py_docs.md)

### `is_torch_npu_available`

Occurrences: 2

Context: ..._torch_available,     is_torch_hpu_available,     is_torch_npu_available,     is_torch_xpu_available, )   def env(     acc...

[View in documentation](system.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...ch_hpu_available,     is_torch_npu_available,     is_torch_xpu_available, )   def env(     accelerate_config_file: Annotat...

[View in documentation](system.py_docs.md)

### `load_config_from_file`

Occurrences: 2

Context: ...erate.commands.config import default_config_file, load_config_from_file          accelerate_version = accelerate.__versio...

[View in documentation](system.py_docs.md)

### `platform`

Occurrences: 4

Context: ..."""  import contextlib import io import os import platform from typing import Annotated, Optional  import hu...

[View in documentation](system.py_docs.md)

### `pt_accelerator`

Occurrences: 6

Context: ... "not installed"     pt_cuda_available = "NA"     pt_accelerator = "NA"     if is_torch_available():         impor...

[View in documentation](system.py_docs.md)

### `pt_cuda_available`

Occurrences: 4

Context: ..."         )      pt_version = "not installed"     pt_cuda_available = "NA"     pt_accelerator = "NA"     if is_torch_...

[View in documentation](system.py_docs.md)

### `pt_hpu_available`

Occurrences: 3

Context: ..._npu_available = is_torch_npu_available()         pt_hpu_available = is_torch_hpu_available()          if pt_cuda_av...

[View in documentation](system.py_docs.md)

### `pt_npu_available`

Occurrences: 3

Context: ..._xpu_available = is_torch_xpu_available()         pt_npu_available = is_torch_npu_available()         pt_hpu_availab...

[View in documentation](system.py_docs.md)

### `pt_version`

Occurrences: 3

Context: ...     else f"\t{accelerate_config}"         )      pt_version = "not installed"     pt_cuda_available = "NA"   ...

[View in documentation](system.py_docs.md)

### `pt_xpu_available`

Occurrences: 3

Context: ...uda_available = torch.cuda.is_available()         pt_xpu_available = is_torch_xpu_available()         pt_npu_availab...

[View in documentation](system.py_docs.md)

### `python_version`

Occurrences: 1

Context: ...rm.platform(),         "Python version": platform.python_version(),         "Huggingface_hub version": huggingface...

[View in documentation](system.py_docs.md)

### `redirect_stdout`

Occurrences: 1

Context: ... deepspeed import output.         with contextlib.redirect_stdout(io.StringIO()):             import deepspeed     ...

[View in documentation](system.py_docs.md)

### `safetensors`

Occurrences: 2

Context: ... information about the environment."""     import safetensors      safetensors_version = safetensors.__version_...

[View in documentation](system.py_docs.md)

### `safetensors_version`

Occurrences: 2

Context: ...t the environment."""     import safetensors      safetensors_version = safetensors.__version__      accelerate_version...

[View in documentation](system.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...g = load_config_from_file(accelerate_config_file).to_dict()          accelerate_config_str = (             ...

[View in documentation](system.py_docs.md)

### `torch`

Occurrences: 8

Context: ... "NA"     if is_torch_available():         import torch          pt_version = torch.__version__         p...

[View in documentation](system.py_docs.md)

### `typer`

Occurrences: 2

Context: ...nnotated, Optional  import huggingface_hub import typer  from .. import __version__ from ..integrations.d...

[View in documentation](system.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ntextlib import io import os import platform from typing import Annotated, Optional  import huggingface_hu...

[View in documentation](system.py_docs.md)

### `version`

Occurrences: 13

Context: ...ds to print information about the environment and version.  Usage:     transformers env     transformers ve...

[View in documentation](system.py_docs.md)

