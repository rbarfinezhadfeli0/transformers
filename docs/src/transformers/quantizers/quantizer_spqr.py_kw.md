# Keywords: quantizer_spqr.py

**File**: `src/transformers/quantizers/quantizer_spqr.py`
**Keywords extracted**: 35

---

## Keyword Index

### `HfQuantizer`

Occurrences: 2

Context: ...import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_spqr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_spqr.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ... not is_accelerate_available():             raise ImportError("Using `spqr` quantization requires Accelerate: `...

[View in documentation](quantizer_spqr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..integrations import replace_with_spqr_lin...

[View in documentation](quantizer_spqr.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_spqr.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ... not torch.cuda.is_available():             raise RuntimeError("GPU is required to run SpQR quantized model.")  ...

[View in documentation](quantizer_spqr.py_docs.md)

### `SpQRHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class SpQRHfQuantizer(HfQuantizer):     """     Quantizer of the SpQR m...

[View in documentation](quantizer_spqr.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYP...

[View in documentation](quantizer_spqr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   elif dtype != torch.float16:             raise ValueError(                 "You cannot use any type other t...

[View in documentation](quantizer_spqr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    """      requires_calibration = True      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_spqr.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...tly."             )         return dtype      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_spqr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class SpQRHfQuantizer(HfQuantizer):  ...

[View in documentation](quantizer_spqr.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...    ):         self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_spqr.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...port replace_with_spqr_linear from ..utils import is_accelerate_available, is_spqr_available, is_torch_available, logging f...

[View in documentation](quantizer_spqr.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...self, *args, **kwargs):         if not torch.cuda.is_available():             raise RuntimeError("GPU is require...

[View in documentation](quantizer_spqr.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...is_trainable(self):         return False      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_spqr.py_docs.md)

### `is_spqr_available`

Occurrences: 2

Context: ...near from ..utils import is_accelerate_available, is_spqr_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_spqr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mport is_accelerate_available, is_spqr_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_spqr.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...= self.quantization_config      @property     def is_trainable(self):         return False      def is_serializa...

[View in documentation](quantizer_spqr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..integrations impor...

[View in documentation](quantizer_spqr.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...r]] = None,         **kwargs,     ):         self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_spqr.py_docs.md)

### `quantization_config`

Occurrences: 10

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_avai...

[View in documentation](quantizer_spqr.py_docs.md)

### `replace_with_spqr_linear`

Occurrences: 2

Context: ...mport PreTrainedModel  from ..integrations import replace_with_spqr_linear from ..utils import is_accelerate_available, is_s...

[View in documentation](quantizer_spqr.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ... the loading of prequantized models.     """      requires_calibration = True      def __init__(self, quantization_confi...

[View in documentation](quantizer_spqr.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return False      def is_serializable(self, safe_serialization=None):         return True ...

[View in documentation](quantizer_spqr.py_docs.md)

### `spqr_quant`

Occurrences: 1

Context: ...g `spqr` quantization requires SpQR: `pip install spqr_quant[gpu]`")      def update_dtype(self, dtype: "torch...

[View in documentation](quantizer_spqr.py_docs.md)

### `torch`

Occurrences: 9

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Sp...

[View in documentation](quantizer_spqr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import...

[View in documentation](quantizer_spqr.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...es SpQR: `pip install spqr_quant[gpu]`")      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_spqr.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not torch.cuda...

[View in documentation](quantizer_spqr.py_docs.md)

