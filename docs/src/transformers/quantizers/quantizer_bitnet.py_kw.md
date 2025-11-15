# Keywords: quantizer_bitnet.py

**File**: `src/transformers/quantizers/quantizer_bitnet.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BitLinear`

Occurrences: 1

Context: ...efore loading: it converts the linear layers into BitLinear layers during loading.      Check out the paper i...

[View in documentation](quantizer_bitnet.py_docs.md)

### `BitNet`

Occurrences: 4

Context: ...uantizer):     """     1.58-bit quantization from BitNet quantization method:     Before loading: it conve...

[View in documentation](quantizer_bitnet.py_docs.md)

### `BitNetHfQuantizer`

Occurrences: 1

Context: ...h   logger = logging.get_logger(__name__)   class BitNetHfQuantizer(HfQuantizer):     """     1.58-bit quantization f...

[View in documentation](quantizer_bitnet.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...TYPE_CHECKING, Optional, Union  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_bitnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_bitnet.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... not is_accelerate_available():             raise ImportError("Loading a BitNet quantized model requires accele...

[View in documentation](quantizer_bitnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_accelerate_available, is_...

[View in documentation](quantizer_bitnet.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional, Union  from .base import HfQuantizer  ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...k" in device_map.values()):                 raise ValueError(                     "You are attempting to load ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...      required_packages = ["accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_bitnet.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ... from the device_map."                 )      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `adjust_max_memory`

Occurrences: 1

Context: ..._quantized=self.pre_quantized,         )      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `adjust_target_dtype`

Occurrences: 1

Context: ...emory.items()}         return max_memory      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtyp...

[View in documentation](quantizer_bitnet.py_docs.md)

### `device_map`

Occurrences: 9

Context: ...acking"             )             return          device_map = kwargs.get("device_map")         if device_map ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class BitNetHfQuantizer(HfQuantizer):...

[View in documentation](quantizer_bitnet.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...inear          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_bitnet.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_accelerate_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](quantizer_bitnet.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...install accelerate`)")          if not torch.cuda.is_available():             logger.warning_once(              ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `is_qat_trainable`

Occurrences: 1

Context: ...mode == "online"         )      @property     def is_qat_trainable(self) -> bool:         """Flag indicating whether...

[View in documentation](quantizer_bitnet.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...= torch.int8         return target_dtype      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_bitnet.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...del  from ..utils import is_accelerate_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](quantizer_bitnet.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return (             self....

[View in documentation](quantizer_bitnet.py_docs.md)

### `linear_class`

Occurrences: 2

Context: ...    return (             self.quantization_config.linear_class == "autobitlinear"             and self.quantizat...

[View in documentation](quantizer_bitnet.py_docs.md)

### `max_memory`

Occurrences: 4

Context: ...tized,         )      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> dict[str, Union[i...

[View in documentation](quantizer_bitnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_ac...

[View in documentation](quantizer_bitnet.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...s import replace_with_bitnet_linear          self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_bitnet.py_docs.md)

### `pre_quantized`

Occurrences: 2

Context: ...tion_config=self.quantization_config,             pre_quantized=self.pre_quantized,         )      def adjust_max...

[View in documentation](quantizer_bitnet.py_docs.md)

### `quantization_config`

Occurrences: 11

Context: ...packages = ["accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_bitnet.py_docs.md)

### `quantization_mode`

Occurrences: 2

Context: ...tlinear"             and self.quantization_config.quantization_mode == "online"         )      @property     def is_q...

[View in documentation](quantizer_bitnet.py_docs.md)

### `replace_with_bitnet_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_bitnet_linear          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_bitnet.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tion = False     requires_calibration = True      required_packages = ["accelerate"]      def __init__(self, quantiza...

[View in documentation](quantizer_bitnet.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...     requires_parameters_quantization = False     requires_calibration = True      required_packages = ["accelerate"]   ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...s://huggingface.co/papers/2402.17764     """      requires_parameters_quantization = False     requires_calibration = True      requ...

[View in documentation](quantizer_bitnet.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...eturn target_dtype      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](quantizer_bitnet.py_docs.md)

### `target_dtype`

Occurrences: 3

Context: ...urn max_memory      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtype":         target_...

[View in documentation](quantizer_bitnet.py_docs.md)

### `torch`

Occurrences: 5

Context: ...le, logging   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class B...

[View in documentation](quantizer_bitnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional, Union  from .base...

[View in documentation](quantizer_bitnet.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_acceler...

[View in documentation](quantizer_bitnet.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...not torch.cuda.is_available():             logger.warning_once(                 "You don't have a GPU available ...

[View in documentation](quantizer_bitnet.py_docs.md)

