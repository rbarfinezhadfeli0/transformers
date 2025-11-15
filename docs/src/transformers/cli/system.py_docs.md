# Documentation for src/transformers/cli/system.py

## File Metadata

**Path:** `src/transformers/cli/system.py`
**Size:** 138 lines
**Purpose:** System information and version reporting commands

## High-Level Overview

The `system.py` module provides two CLI commands for debugging and issue reporting:

1. **`env`**: Prints comprehensive environment information (Python version, installed packages, hardware)
2. **`version`**: Prints the Transformers library version

These commands are essential for troubleshooting and creating bug reports.

## Detailed Walkthrough

### Command: `env()` (Lines 41-128)

Collects and displays:

- **Transformers version**: Current library version
- **Platform**: OS and architecture
- **Python version**: Interpreter version
- **Dependencies**: huggingface_hub, safetensors, accelerate, DeepSpeed, PyTorch
- **Hardware**: GPU/XPU/NPU/HPU detection and model
- **Accelerate config**: If available

**Output Format:**
```
- `transformers` version: 5.0.0
- Platform: Linux-5.4.0-x86_64
- Python version: 3.10.12
- PyTorch version (accelerator?): 2.1.0 (CUDA)
- GPU type: NVIDIA A100-SXM4-40GB
...
```

### Command: `version()` (Lines 131-133)

```python
def version() -> None:
    """Print CLI version."""
    print(__version__)
```

Simply prints the version string from `transformers/__init__.py`.

## Inline Code Examples

### Example 1: Environment Report

```bash
transformers env

# Output:
# - `transformers` version: 5.0.0
# - Platform: Linux-5.15.0-58-generic
# - Python version: 3.10.6
# - PyTorch version (accelerator?): 2.1.0+cu118 (CUDA)
# - Using GPU in script?: <fill in>
# - GPU type: NVIDIA RTX 4090
```

Copy this output when filing GitHub issues.

### Example 2: Check Version

```bash
transformers version
# Output: 5.0.0
```

### Example 3: Programmatic Access

```python
from transformers.cli.system import env, version

# Get environment info as dict
info_dict = env()

# Get version string
from transformers import __version__
print(__version__)
```

## Design & Architecture

### Hardware Detection Strategy

The `env` command uses a **feature detection pattern**:

```python
if is_torch_available():
    import torch
    if torch.cuda.is_available():
        pt_accelerator = "CUDA"
    elif is_torch_xpu_available():
        pt_accelerator = "XPU"
    # ... etc
```

This ensures graceful degradation when libraries or hardware are unavailable.

### Environment Reporting Best Practices

The command includes placeholders (`<fill in>`) for user-provided information, making bug reports more complete while reducing boilerplate.

## Related Files

- [system.py_kw.md](./system.py_kw.md) - Keywords
- [../../../docs/index.md](../../../docs/index.md) - Global index
