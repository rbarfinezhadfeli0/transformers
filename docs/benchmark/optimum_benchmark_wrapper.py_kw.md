# Keywords: optimum_benchmark_wrapper.py

**File**: `benchmark/optimum_benchmark_wrapper.py`
**Keywords extracted**: 9

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument("--config-dir", type=s...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument("--config-dir", type=str, required=True, help="Th...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import subprocess   def main(config_dir, config_n...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `config_dir`

Occurrences: 3

Context: ...import argparse import subprocess   def main(config_dir, config_name, args):     subprocess.run(         ...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...argparse import subprocess   def main(config_dir, config_name, args):     subprocess.run(         ["optimum-ben...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `hydra_logging`

Occurrences: 1

Context: ...]         + ["hydra/job_logging=disabled", "hydra/hydra_logging=disabled"]         + args     )   if __name__ == ...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `job_logging`

Occurrences: 1

Context: ...config-name", f"{config_name}"]         + ["hydra/job_logging=disabled", "hydra/hydra_logging=disabled"]       ...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `parse_known_args`

Occurrences: 1

Context: ...lp="The config name.")     args, unknown = parser.parse_known_args()      main(args.config_dir, args.config_name, un...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...import argparse import subprocess   def main(config_dir, config_name, args):     su...

[View in documentation](optimum_benchmark_wrapper.py_docs.md)

