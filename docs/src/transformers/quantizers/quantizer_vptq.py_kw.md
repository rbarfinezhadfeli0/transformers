# Keywords: quantizer_vptq.py

**File**: `src/transformers/quantizers/quantizer_vptq.py`
**Keywords extracted**: 36

---

## Keyword Index

### `HfQuantizer`

Occurrences: 2

Context: ...import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_vptq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_vptq.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ... not is_accelerate_available():             raise ImportError("Using `vptq` quantization requires Accelerate: `...

[View in documentation](quantizer_vptq.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_accelerate_available, is_...

[View in documentation](quantizer_vptq.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_vptq.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ability("cpu") is True:                     raise RuntimeError("No GPU found. Please wait for the next release o...

[View in documentation](quantizer_vptq.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYP...

[View in documentation](quantizer_vptq.py_docs.md)

### `VptqHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class VptqHfQuantizer(HfQuantizer):     """     Quantizer of the VPTQ m...

[View in documentation](quantizer_vptq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = True     required_packages = ["vptq"]      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_vptq.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ... `torch.float32`.")         return dtype      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_vptq.py_docs.md)

### `device_availability`

Occurrences: 3

Context: ...lse:                 import vptq                  device_availability = getattr(vptq, "device_availability", lambda dev...

[View in documentation](quantizer_vptq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class VptqHfQuantizer(HfQuantizer):  ...

[View in documentation](quantizer_vptq.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...inear          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_vptq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_accelerate_available, is_torch_available, is_vptq_available, logging f...

[View in documentation](quantizer_vptq.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...      if dtype is None:             if torch.cuda.is_available():                 dtype = torch.float16         ...

[View in documentation](quantizer_vptq.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...able(self) -> bool:         return False      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_vptq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...del  from ..utils import is_accelerate_available, is_torch_available, is_vptq_available, logging from ..utils.quantiza...

[View in documentation](quantizer_vptq.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...= self.quantization_config      @property     def is_trainable(self) -> bool:         return False      def is_s...

[View in documentation](quantizer_vptq.py_docs.md)

### `is_vptq_available`

Occurrences: 2

Context: ...port is_accelerate_available, is_torch_available, is_vptq_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_vptq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_ac...

[View in documentation](quantizer_vptq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 5

Context: ...  ):         """         we don't have param like modules_to_not_convert to indicate which layers should not be quantized ...

[View in documentation](quantizer_vptq.py_docs.md)

### `quantization_config`

Occurrences: 11

Context: ...vailable, is_vptq_available, logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_avai...

[View in documentation](quantizer_vptq.py_docs.md)

### `replace_with_vptq_linear`

Occurrences: 2

Context: ...ed         """         from ..integrations import replace_with_vptq_linear          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_vptq.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...els.     """      requires_calibration = True     required_packages = ["vptq"]      def __init__(self, quantization_c...

[View in documentation](quantizer_vptq.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ... the loading of prequantized models.     """      requires_calibration = True     required_packages = ["vptq"]      def ...

[View in documentation](quantizer_vptq.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return False      def is_serializable(self, safe_serialization=None):         return True ...

[View in documentation](quantizer_vptq.py_docs.md)

### `torch`

Occurrences: 8

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Vp...

[View in documentation](quantizer_vptq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import...

[View in documentation](quantizer_vptq.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...res VPTQ>=0.0.4: `pip install -U vptq`")      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_vptq.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_acceler...

[View in documentation](quantizer_vptq.py_docs.md)

### `vptq`

Occurrences: 6

Context: ...ires_calibration = True     required_packages = ["vptq"]      def __init__(self, quantization_config: Qu...

[View in documentation](quantizer_vptq.py_docs.md)

