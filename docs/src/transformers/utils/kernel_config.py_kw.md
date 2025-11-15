# Keywords: kernel_config.py

**File**: `src/transformers/utils/kernel_config.py`
**Keywords extracted**: 31

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](kernel_config.py_docs.md)

### `KernelConfig`

Occurrences: 1

Context: ...layer_name,             )         }     }   class KernelConfig(PushToHubMixin):     """     Kernel configuration...

[View in documentation](kernel_config.py_docs.md)

### `LayerRepository`

Occurrences: 5

Context: ...ode, compatible_mapping):     from kernels import LayerRepository      if device not in ["cuda", "rocm", "xpu"]:   ...

[View in documentation](kernel_config.py_docs.md)

### `Mode`

Occurrences: 9

Context: ...                "cuda": {                         Mode.INFERENCE: LayerRepository(                      ...

[View in documentation](kernel_config.py_docs.md)

### `PushToHubMixin`

Occurrences: 2

Context: ...mitations under the License.  from ..utils import PushToHubMixin, is_torch_available   if is_torch_available():   ...

[View in documentation](kernel_config.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...      param = next(model.parameters())     except StopIteration:         raise ValueError(             f"Cannot d...

[View in documentation](kernel_config.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...meters())     except StopIteration:         raise ValueError(             f"Cannot determine model device, ple...

[View in documentation](kernel_config.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... the kernel mapping for a model.     """      def __init__(self, kernel_mapping={}):         self.kernel_map...

[View in documentation](kernel_config.py_docs.md)

### `add_to_mapping`

Occurrences: 3

Context: ...         return "rocm"      return dev_type   def add_to_mapping(layer_name, device, repo_name, mode, compatible_m...

[View in documentation](kernel_config.py_docs.md)

### `compatible_mapping`

Occurrences: 6

Context: ...d_to_mapping(layer_name, device, repo_name, mode, compatible_mapping):     from kernels import LayerRepository      if...

[View in documentation](kernel_config.py_docs.md)

### `create_compatible_mapping`

Occurrences: 1

Context: ...ormat: {MAPPING_FORMAT}, got: {kernel}")      def create_compatible_mapping(self, model, compile=False):         """         ...

[View in documentation](kernel_config.py_docs.md)

### `dev_type`

Occurrences: 3

Context: ...pping. Example: {EXAMPLE_MAPPING}"         )      dev_type = param.device.type     if dev_type == "cuda":   ...

[View in documentation](kernel_config.py_docs.md)

### `infer_device`

Occurrences: 2

Context: ...  if is_torch_available():     import torch   def infer_device(model):     """     Infers the device type from t...

[View in documentation](kernel_config.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...the License.  from ..utils import PushToHubMixin, is_torch_available   if is_torch_available():     import torch   def...

[View in documentation](kernel_config.py_docs.md)

### `kernel_layer_name`

Occurrences: 4

Context: ....named_modules():             if hasattr(module, "kernel_layer_name"):                 self.registered_layer_names[na...

[View in documentation](kernel_config.py_docs.md)

### `kernel_mapping`

Occurrences: 11

Context: ...ping for a model.     """      def __init__(self, kernel_mapping={}):         self.kernel_mapping = kernel_mapping...

[View in documentation](kernel_config.py_docs.md)

### `kernels`

Occurrences: 12

Context: ..."RMSNorm": {             "cuda":                 "kernels-community/layer_norm:LlamaRMSNorm",             ....

[View in documentation](kernel_config.py_docs.md)

### `layer_name`

Occurrences: 22

Context: ... "rocm"      return dev_type   def add_to_mapping(layer_name, device, repo_name, mode, compatible_mapping):   ...

[View in documentation](kernel_config.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ...       "cuda":                 "kernels-community/layer_norm:LlamaRMSNorm",             ...         },        ...

[View in documentation](kernel_config.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...s(self, model):         for name, module in model.named_modules():             if hasattr(module, "kernel_layer_n...

[View in documentation](kernel_config.py_docs.md)

### `register_kernel_forward_from_hub`

Occurrences: 1

Context: ...ered in the model, please register it first using register_kernel_forward_from_hub"                 )              if isinstance(ker...

[View in documentation](kernel_config.py_docs.md)

### `registered_layer_names`

Occurrences: 3

Context: ...self.kernel_mapping = kernel_mapping         self.registered_layer_names = {}      def update_kernel(self, repo_id, regist...

[View in documentation](kernel_config.py_docs.md)

### `registered_name`

Occurrences: 2

Context: ..._names = {}      def update_kernel(self, repo_id, registered_name, layer_name, device, mode, revision=None):       ...

[View in documentation](kernel_config.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...    repo_layer_name = repo_name.split(":")[1]     repo_id = repo_name.split(":")[0]     compatible_mapping[...

[View in documentation](kernel_config.py_docs.md)

### `repo_layer_name`

Occurrences: 2

Context: ...m, and xpu devices supported, got: {device}")     repo_layer_name = repo_name.split(":")[1]     repo_id = repo_name...

[View in documentation](kernel_config.py_docs.md)

### `repo_name`

Occurrences: 14

Context: ...dev_type   def add_to_mapping(layer_name, device, repo_name, mode, compatible_mapping):     from kernels impo...

[View in documentation](kernel_config.py_docs.md)

### `sanitize_kernel_mapping`

Occurrences: 1

Context: ...r_names[name] = module.kernel_layer_name      def sanitize_kernel_mapping(self, model):         """         Validates the k...

[View in documentation](kernel_config.py_docs.md)

### `store_registered_layer_names`

Occurrences: 2

Context: ...               )             }         }      def store_registered_layer_names(self, model):         for name, module in model.n...

[View in documentation](kernel_config.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch   def infer_device(model):     """     Infers the...

[View in documentation](kernel_config.py_docs.md)

### `update_kernel`

Occurrences: 1

Context: ...        self.registered_layer_names = {}      def update_kernel(self, repo_id, registered_name, layer_name, devic...

[View in documentation](kernel_config.py_docs.md)

