# Keywords: fp_quant.py

**File**: `src/transformers/integrations/fp_quant.py`
**Keywords extracted**: 17

---

## Keyword Index

### `FPQuantConfig`

Occurrences: 3

Context: ...is_fp_quant_available():     from fp_quant import FPQuantConfig as FPQuantLinearConfig     from fp_quant import F...

[View in documentation](fp_quant.py_docs.md)

### `FPQuantDtype`

Occurrences: 6

Context: ...g as FPQuantLinearConfig     from fp_quant import FPQuantDtype  from transformers.utils.quantization_config impo...

[View in documentation](fp_quant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](fp_quant.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...type = FPQuantDtype.NVFP4     else:         raise ValueError(f"Unsupported forward dtype: {config.forward_dtyp...

[View in documentation](fp_quant.py_docs.md)

### `adapt_fp_quant_config`

Occurrences: 1

Context: ...ls.quantization_config import FPQuantConfig   def adapt_fp_quant_config(config: FPQuantConfig):     if config.forward_dty...

[View in documentation](fp_quant.py_docs.md)

### `backward_dtype`

Occurrences: 9

Context: ...rd dtype: {config.forward_dtype}")      if config.backward_dtype == "bf16":         backward_dtype = FPQuantDtype....

[View in documentation](fp_quant.py_docs.md)

### `forward_dtype`

Occurrences: 7

Context: ...uant_config(config: FPQuantConfig):     if config.forward_dtype == "mxfp4":         forward_dtype = FPQuantDtype....

[View in documentation](fp_quant.py_docs.md)

### `forward_method`

Occurrences: 2

Context: ...fig(         forward_dtype=forward_dtype,         forward_method=config.forward_method,         backward_dtype=bac...

[View in documentation](fp_quant.py_docs.md)

### `fp_quant`

Occurrences: 2

Context: ...ailable, )   if is_fp_quant_available():     from fp_quant import FPQuantConfig as FPQuantLinearConfig     f...

[View in documentation](fp_quant.py_docs.md)

### `hadamard_group_size`

Occurrences: 2

Context: ...ster_weights=config.store_master_weights,         hadamard_group_size=config.hadamard_group_size,         pseudoquantiz...

[View in documentation](fp_quant.py_docs.md)

### `is_fp_quant_available`

Occurrences: 2

Context: ...uant integration file"  from ..utils import (     is_fp_quant_available, )   if is_fp_quant_available():     from fp_quan...

[View in documentation](fp_quant.py_docs.md)

### `modules_to_not_convert`

Occurrences: 2

Context: ...    transform_init=config.transform_init,         modules_to_not_convert=config.modules_to_not_convert,     ) ...

[View in documentation](fp_quant.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...uant import FPQuantDtype  from transformers.utils.quantization_config import FPQuantConfig   def adapt_fp_quant_config(...

[View in documentation](fp_quant.py_docs.md)

### `store_master_weights`

Occurrences: 2

Context: ...d,         backward_dtype=backward_dtype,         store_master_weights=config.store_master_weights,         hadamard_gro...

[View in documentation](fp_quant.py_docs.md)

### `transform_init`

Occurrences: 2

Context: ...doquantization=config.pseudoquantization,         transform_init=config.transform_init,         modules_to_not_con...

[View in documentation](fp_quant.py_docs.md)

### `transformers.utils.quantization_config`

Occurrences: 1

Context: ...onfig     from fp_quant import FPQuantDtype  from transformers.utils.quantization_config import FPQuantConfig   def adapt_fp_quant_config(...

[View in documentation](fp_quant.py_docs.md)

