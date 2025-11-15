# Keywords: quantizer_aqlm.py

**File**: `src/transformers/quantizers/quantizer_aqlm.py`
**Keywords extracted**: 37

---

## Keyword Index

### `AqlmHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class AqlmHfQuantizer(HfQuantizer):     """     Quantizer of the AQLM m...

[View in documentation](quantizer_aqlm.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ... from packaging import version  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_aqlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_aqlm.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ... not is_accelerate_available():             raise ImportError("Using `aqlm` quantization requires Accelerate: `...

[View in documentation](quantizer_aqlm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..integrations import replace_with_aqlm_lin...

[View in documentation](quantizer_aqlm.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_aqlm.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... the License. import importlib from typing import TYPE_CHECKING  from packaging import version  from .base import...

[View in documentation](quantizer_aqlm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = ["aqlm"]     optimum_quantizer = None      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_aqlm.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ..."                 )         return dtype      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `aqlm_supports_training`

Occurrences: 2

Context: ...perty     def is_trainable(self) -> bool:         aqlm_supports_training = version.parse(importlib.metadata.version("aqlm"...

[View in documentation](quantizer_aqlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class AqlmHfQuantizer(HfQuantizer):  ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `importlib`

Occurrences: 3

Context: ...sions and # limitations under the License. import importlib from typing import TYPE_CHECKING  from packaging ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...port replace_with_aqlm_linear from ..utils import is_accelerate_available, is_aqlm_available, is_torch_available, logging f...

[View in documentation](quantizer_aqlm.py_docs.md)

### `is_aqlm_available`

Occurrences: 2

Context: ...near from ..utils import is_accelerate_available, is_aqlm_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_aqlm.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...      if dtype is None:             if torch.cuda.is_available():                 dtype = torch.float16         ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ..."             )             return False      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_aqlm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mport is_accelerate_available, is_aqlm_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...= self.quantization_config      @property     def is_trainable(self) -> bool:         aqlm_supports_training = v...

[View in documentation](quantizer_aqlm.py_docs.md)

### `linear_weights_not_to_quantize`

Occurrences: 2

Context: ...tion_config=self.quantization_config,             linear_weights_not_to_quantize=self.quantization_config.linear_weights_not_to_qu...

[View in documentation](quantizer_aqlm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..integrations impor...

[View in documentation](quantizer_aqlm.py_docs.md)

### `optimum_quantizer`

Occurrences: 1

Context: ...ation = True     required_packages = ["aqlm"]     optimum_quantizer = None      def __init__(self, quantization_confi...

[View in documentation](quantizer_aqlm.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... importlib from typing import TYPE_CHECKING  from packaging import version  from .base import HfQuantizer   i...

[View in documentation](quantizer_aqlm.py_docs.md)

### `quantization_config`

Occurrences: 10

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_avai...

[View in documentation](quantizer_aqlm.py_docs.md)

### `replace_with_aqlm_linear`

Occurrences: 2

Context: ...mport PreTrainedModel  from ..integrations import replace_with_aqlm_linear from ..utils import is_accelerate_available, is_a...

[View in documentation](quantizer_aqlm.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...els.     """      requires_calibration = True     required_packages = ["aqlm"]     optimum_quantizer = None      def ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ... the loading of prequantized models.     """      requires_calibration = True     required_packages = ["aqlm"]     optim...

[View in documentation](quantizer_aqlm.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return False      def is_serializable(self, safe_serialization=None):         return True ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `torch`

Occurrences: 8

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Aq...

[View in documentation](quantizer_aqlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...itations under the License. import importlib from typing import TYPE_CHECKING  from packaging import versi...

[View in documentation](quantizer_aqlm.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...ires AQLM: `pip install aqlm[gpu,cpu]`")      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_aqlm.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_acceler...

[View in documentation](quantizer_aqlm.py_docs.md)

### `version`

Occurrences: 6

Context: ...yping import TYPE_CHECKING  from packaging import version  from .base import HfQuantizer   if TYPE_CHECKING...

[View in documentation](quantizer_aqlm.py_docs.md)

