# Keywords: xla_spawn.py

**File**: `examples/pytorch/xla_spawn.py`
**Keywords extracted**: 20

---

## Keyword Index

### `ArgumentParser`

Occurrences: 3

Context: ...ortlib import sys from argparse import REMAINDER, ArgumentParser from pathlib import Path  import torch_xla.distri...

[View in documentation](xla_spawn.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](xla_spawn.py_docs.md)

### `Path`

Occurrences: 2

Context: ...ort REMAINDER, ArgumentParser from pathlib import Path  import torch_xla.distributed.xla_multiprocessing...

[View in documentation](xla_spawn.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rgumentParser(         description=(             "PyTorch TPU distributed training launch helper utility th...

[View in documentation](xla_spawn.py_docs.md)

### `REMAINDER`

Occurrences: 2

Context: ... import importlib import sys from argparse import REMAINDER, ArgumentParser from pathlib import Path  import ...

[View in documentation](xla_spawn.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...tional arguments for the launch helper     parser.add_argument("--num_cores", type=int, default=1, help="Number ...

[View in documentation](xla_spawn.py_docs.md)

### `argparse`

Occurrences: 1

Context: ...ng script)  """  import importlib import sys from argparse import REMAINDER, ArgumentParser from pathlib imp...

[View in documentation](xla_spawn.py_docs.md)

### `import_module`

Occurrences: 1

Context: ... mod_name = script_fpath.stem     mod = importlib.import_module(mod_name)      # Patch sys.argv     sys.argv = [a...

[View in documentation](xla_spawn.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...  arguments of your training script)  """  import importlib import sys from argparse import REMAINDER, Argume...

[View in documentation](xla_spawn.py_docs.md)

### `mod_name`

Occurrences: 2

Context: ...th.append(str(script_fpath.parent.resolve()))     mod_name = script_fpath.stem     mod = importlib.import_mo...

[View in documentation](xla_spawn.py_docs.md)

### `num_cores`

Occurrences: 3

Context: ...buted/launch.py  ::     >>> python xla_spawn.py --num_cores=NUM_CORES_YOU_HAVE                YOUR_TRAINING_S...

[View in documentation](xla_spawn.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ..._xla.distributed.xla_multiprocessing as xmp   def parse_args():     """     Helper function parsing the comman...

[View in documentation](xla_spawn.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...om argparse import REMAINDER, ArgumentParser from pathlib import Path  import torch_xla.distributed.xla_mul...

[View in documentation](xla_spawn.py_docs.md)

### `script_fpath`

Occurrences: 3

Context: ...()      # Import training_script as a module.     script_fpath = Path(args.training_script)     sys.path.append(...

[View in documentation](xla_spawn.py_docs.md)

### `torch_xla`

Occurrences: 1

Context: ..., ArgumentParser from pathlib import Path  import torch_xla.distributed.xla_multiprocessing as xmp   def pars...

[View in documentation](xla_spawn.py_docs.md)

### `torch_xla.distributed.xla_multiprocessing`

Occurrences: 1

Context: ..., ArgumentParser from pathlib import Path  import torch_xla.distributed.xla_multiprocessing as xmp   def parse_args():     """     Helper fun...

[View in documentation](xla_spawn.py_docs.md)

### `training_script`

Occurrences: 4

Context: ...   # positional     parser.add_argument(         "training_script",         type=str,         help=(             "T...

[View in documentation](xla_spawn.py_docs.md)

### `training_script_args`

Occurrences: 2

Context: ...rom the training program     parser.add_argument("training_script_args", nargs=REMAINDER)      return parser.parse_args(...

[View in documentation](xla_spawn.py_docs.md)

### `xla_multiprocessing`

Occurrences: 1

Context: ...pathlib import Path  import torch_xla.distributed.xla_multiprocessing as xmp   def parse_args():     """     Helper fun...

[View in documentation](xla_spawn.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...er/torch/distributed/launch.py  ::     >>> python xla_spawn.py --num_cores=NUM_CORES_YOU_HAVE                ...

[View in documentation](xla_spawn.py_docs.md)

