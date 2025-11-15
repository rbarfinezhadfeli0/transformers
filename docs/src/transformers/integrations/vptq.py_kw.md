# Keywords: vptq.py

**File**: `src/transformers/integrations/vptq.py`
**Keywords extracted**: 32

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](vptq.py_docs.md)

### `VQuantLinear`

Occurrences: 3

Context: ...lerate import init_empty_weights from vptq import VQuantLinear   def replace_with_vptq_linear(     model,     qu...

[View in documentation](vptq.py_docs.md)

### `VptqConfig`

Occurrences: 1

Context: ...n.Module` instance.         quantization_config (`VptqConfig`):             The quantization config object tha...

[View in documentation](vptq.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...on) integration file"  import torch.nn as nn from accelerate import init_empty_weights from vptq import VQuant...

[View in documentation](vptq.py_docs.md)

### `config_for_layers`

Occurrences: 4

Context: ...= quantization_config.shared_layer_config         config_for_layers = quantization_config.config_for_layers          ...

[View in documentation](vptq.py_docs.md)

### `current_key_name`

Occurrences: 11

Context: ...config=None,     modules_to_not_convert=None,     current_key_name=None,     has_been_replaced=False, ):     """    ...

[View in documentation](vptq.py_docs.md)

### `enable_norm`

Occurrences: 2

Context: ...r_params["indices_as_float"],                     enable_norm=layer_params["enable_norm"],                     ...

[View in documentation](vptq.py_docs.md)

### `enable_perm`

Occurrences: 2

Context: ...=layer_params["enable_norm"],                     enable_perm=layer_params["enable_perm"],                     ...

[View in documentation](vptq.py_docs.md)

### `enable_proxy_error`

Occurrences: 1

Context: ...       is_indice_packed=True,                     enable_proxy_error=False,                     bias=module.bias is no...

[View in documentation](vptq.py_docs.md)

### `group_num`

Occurrences: 2

Context: ..._params["num_res_centroids"],                     group_num=layer_params["group_num"],                     gr...

[View in documentation](vptq.py_docs.md)

### `group_size`

Occurrences: 2

Context: ...um=layer_params["group_num"],                     group_size=layer_params["group_size"],                     o...

[View in documentation](vptq.py_docs.md)

### `has_been_replaced`

Occurrences: 7

Context: ..._not_convert=None,     current_key_name=None,     has_been_replaced=False, ):     """     Public method that recursiv...

[View in documentation](vptq.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...       with init_empty_weights():                 in_features = module.in_features                 out_features...

[View in documentation](vptq.py_docs.md)

### `indices_as_float`

Occurrences: 2

Context: ...layer_params["outlier_size"],                     indices_as_float=layer_params["indices_as_float"],                ...

[View in documentation](vptq.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...le"  import torch.nn as nn from accelerate import init_empty_weights from vptq import VQuantLinear   def replace_with_...

[View in documentation](vptq.py_docs.md)

### `is_indice_packed`

Occurrences: 1

Context: ...=layer_params["enable_perm"],                     is_indice_packed=True,                     enable_proxy_error=Fals...

[View in documentation](vptq.py_docs.md)

### `layer_name`

Occurrences: 4

Context: ... []         current_key_name.append(name)         layer_name = ".".join(current_key_name)         shared_layer...

[View in documentation](vptq.py_docs.md)

### `layer_params`

Occurrences: 10

Context: ...] in shared_layer_config))         ):             layer_params = config_for_layers.get(layer_name, None) or shar...

[View in documentation](vptq.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...onvert (`list[`str`]`, *optional*, defaults to `["lm_head"]`):             Names of the modules to not conv...

[View in documentation](vptq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 8

Context: ...ear(     model,     quantization_config=None,     modules_to_not_convert=None,     current_key_name=None,     has_been_rep...

[View in documentation](vptq.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...t else ["lm_head"]      for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](vptq.py_docs.md)

### `num_centroids`

Occurrences: 2

Context: ...=layer_params["vector_lens"],                     num_centroids=layer_params["num_centroids"],                   ...

[View in documentation](vptq.py_docs.md)

### `num_res_centroids`

Occurrences: 2

Context: ...ayer_params["num_centroids"],                     num_res_centroids=layer_params["num_res_centroids"],               ...

[View in documentation](vptq.py_docs.md)

### `out_features`

Occurrences: 3

Context: ... in_features = module.in_features                 out_features = module.out_features                  model._mod...

[View in documentation](vptq.py_docs.md)

### `outlier_size`

Occurrences: 2

Context: ...e=layer_params["group_size"],                     outlier_size=layer_params["outlier_size"],                    ...

[View in documentation](vptq.py_docs.md)

### `quantization_config`

Occurrences: 6

Context: ...ar   def replace_with_vptq_linear(     model,     quantization_config=None,     modules_to_not_convert=None,     curren...

[View in documentation](vptq.py_docs.md)

### `replace_with_vptq_linear`

Occurrences: 2

Context: ...empty_weights from vptq import VQuantLinear   def replace_with_vptq_linear(     model,     quantization_config=None,     mod...

[View in documentation](vptq.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...ected errors                 model._modules[name].requires_grad_(False)         if len(list(module.children())) > ...

[View in documentation](vptq.py_docs.md)

### `shared_layer_config`

Occurrences: 4

Context: ...  layer_name = ".".join(current_key_name)         shared_layer_config = quantization_config.shared_layer_config        ...

[View in documentation](vptq.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...-Training Quantization) integration file"  import torch.nn as nn from accelerate import init_empty_weights f...

[View in documentation](vptq.py_docs.md)

### `vector_lens`

Occurrences: 2

Context: ...                out_features,                     vector_lens=layer_params["vector_lens"],                     ...

[View in documentation](vptq.py_docs.md)

### `vptq`

Occurrences: 1

Context: ...nn from accelerate import init_empty_weights from vptq import VQuantLinear   def replace_with_vptq_linea...

[View in documentation](vptq.py_docs.md)

