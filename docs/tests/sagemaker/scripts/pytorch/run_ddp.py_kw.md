# Keywords: run_ddp.py

**File**: `tests/sagemaker/scripts/pytorch/run_ddp.py`
**Keywords extracted**: 16

---

## Keyword Index

### `ArgumentParser`

Occurrences: 2

Context: ... import os import subprocess from argparse import ArgumentParser   logger = logging.getLogger(__name__)   def pars...

[View in documentation](run_ddp.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...f arg.startswith(("-", "--")):             parser.add_argument(arg.split("=")[0])      return parser.parse_args(...

[View in documentation](run_ddp.py_docs.md)

### `argparse`

Occurrences: 1

Context: ...n import logging import os import subprocess from argparse import ArgumentParser   logger = logging.getLogge...

[View in documentation](run_ddp.py_docs.md)

### `current_host`

Occurrences: 2

Context: ...viron["SM_HOSTS"])     num_nodes = len(hosts)     current_host = os.environ["SM_CURRENT_HOST"]     rank = hosts....

[View in documentation](run_ddp.py_docs.md)

### `json`

Occurrences: 2

Context: ...import json import logging import os import subprocess from a...

[View in documentation](run_ddp.py_docs.md)

### `logging`

Occurrences: 2

Context: ...import json import logging import os import subprocess from argparse import ...

[View in documentation](run_ddp.py_docs.md)

### `master_addr`

Occurrences: 1

Context: ... --nproc_per_node={num_gpus}  \                 --master_addr={hosts[0]}  \                 --master_port={port...

[View in documentation](run_ddp.py_docs.md)

### `master_port`

Occurrences: 1

Context: ...    --master_addr={hosts[0]}  \                 --master_port={port} \                 ./run_glue.py \         ...

[View in documentation](run_ddp.py_docs.md)

### `node_rank`

Occurrences: 1

Context: ...        --nnodes={num_nodes}  \                 --node_rank={rank}  \                 --nproc_per_node={num_g...

[View in documentation](run_ddp.py_docs.md)

### `nproc_per_node`

Occurrences: 2

Context: ...          --node_rank={rank}  \                 --nproc_per_node={num_gpus}  \                 --master_addr={host...

[View in documentation](run_ddp.py_docs.md)

### `num_gpus`

Occurrences: 3

Context: ...in():     args = parse_args()     port = 8888     num_gpus = int(os.environ["SM_NUM_GPUS"])     hosts = json...

[View in documentation](run_ddp.py_docs.md)

### `num_nodes`

Occurrences: 3

Context: ...   hosts = json.loads(os.environ["SM_HOSTS"])     num_nodes = len(hosts)     current_host = os.environ["SM_CU...

[View in documentation](run_ddp.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...rser   logger = logging.getLogger(__name__)   def parse_args():     parser = ArgumentParser()     parsed, unkn...

[View in documentation](run_ddp.py_docs.md)

### `parse_known_args`

Occurrences: 1

Context: ...r = ArgumentParser()     parsed, unknown = parser.parse_known_args()     for arg in unknown:         if arg.startswi...

[View in documentation](run_ddp.py_docs.md)

### `run_glue`

Occurrences: 2

Context: ...         --master_port={port} \                 ./run_glue.py \                 {"".join([f" --{parameter} {...

[View in documentation](run_ddp.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...import json import logging import os import subprocess from argparse import ArgumentParser   logger = lo...

[View in documentation](run_ddp.py_docs.md)

