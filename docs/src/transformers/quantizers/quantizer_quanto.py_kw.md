# Keywords: quantizer_quanto.py

**File**: `src/transformers/quantizers/quantizer_quanto.py`
**Keywords extracted**: 62

---

## Keyword Index

### `CustomDtype`

Occurrences: 4

Context: ...orch.dtype":         from accelerate.utils import CustomDtype          mapping = {             "int8": torch.in...

[View in documentation](quantizer_quanto.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...TYPE_CHECKING, Optional, Union  from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_quanto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_quanto.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ... is_optimum_quanto_available():             raise ImportError(                 "Loading an optimum-quanto quant...

[View in documentation](quantizer_quanto.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (     is_accelerate_availabl...

[View in documentation](quantizer_quanto.py_docs.md)

### `QModuleMixin`

Occurrences: 4

Context: ...ailable():             from optimum.quanto import QModuleMixin          not_missing_keys = []         for name, ...

[View in documentation](quantizer_quanto.py_docs.md)

### `QuantoConfig`

Occurrences: 2

Context: ...ogging, ) from ..utils.quantization_config import QuantoConfig   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_quanto.py_docs.md)

### `QuantoHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class QuantoHfQuantizer(HfQuantizer):     """     Quantizer for the quant...

[View in documentation](quantizer_quanto.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional, Union  from .base import HfQuantizer f...

[View in documentation](quantizer_quanto.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...one and not self.pre_quantized:             raise ValueError(                 "We don't support quantizing the...

[View in documentation](quantizer_quanto.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = True     requires_calibration = False      def __init__(self, quantization_config: QuantoConfig, **kwargs...

[View in documentation](quantizer_quanto.py_docs.md)

### `_load_parameter_into_model`

Occurrences: 2

Context: ...args,     ):         from ..modeling_utils import _load_parameter_into_model          _load_parameter_into_model(model, param_...

[View in documentation](quantizer_quanto.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...fig.weights]         return target_dtype      def _process_model_before_weight_loading(         self, model: "PreTrainedModel", keep_in_...

[View in documentation](quantizer_quanto.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...pe: "torch.dtype") -> "torch.dtype":         from accelerate.utils import CustomDtype          mapping = {          ...

[View in documentation](quantizer_quanto.py_docs.md)

### `adjust_max_memory`

Occurrences: 1

Context: ...n         else:             return False      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> ...

[View in documentation](quantizer_quanto.py_docs.md)

### `adjust_target_dtype`

Occurrences: 1

Context: ...     module.weight.requires_grad = False      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtyp...

[View in documentation](quantizer_quanto.py_docs.md)

### `create_quantized_param`

Occurrences: 2

Context: ... quantized, don't need to recreate it again with `create_quantized_param`             return not module.frozen         els...

[View in documentation](quantizer_quanto.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...)"             )      def update_device_map(self, device_map):         if device_map is None:             devi...

[View in documentation](quantizer_quanto.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...     logger.info("You did not specify `dtype` in `from_pretrained`. Setting it to `torch.float32`.")             dt...

[View in documentation](quantizer_quanto.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class QuantoHfQuantizer(HfQuantizer):...

[View in documentation](quantizer_quanto.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_quanto.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...ayers          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_quanto.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...import PreTrainedModel  from ..utils import (     is_accelerate_available,     is_optimum_quanto_available,     is_torch_av...

[View in documentation](quantizer_quanto.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 4

Context: .....utils import (     is_accelerate_available,     is_optimum_quanto_available,     is_torch_available,     logging, ) from ..ut...

[View in documentation](quantizer_quanto.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...nable(self) -> bool:         return True      def is_serializable(self, safe_serialization=None):         return Fa...

[View in documentation](quantizer_quanto.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...e_available,     is_optimum_quanto_available,     is_torch_available,     logging, ) from ..utils.quantization_config ...

[View in documentation](quantizer_quanto.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...= self.quantization_config      @property     def is_trainable(self) -> bool:         return True      def is_se...

[View in documentation](quantizer_quanto.py_docs.md)

### `max_memory`

Occurrences: 4

Context: ...    return False      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> dict[str, Union[i...

[View in documentation](quantizer_quanto.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...n dtype      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         if...

[View in documentation](quantizer_quanto.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...t_module_from_name   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (    ...

[View in documentation](quantizer_quanto.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...s import replace_with_quanto_layers          self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_quanto.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ssing_keys = []         for name, module in model.named_modules():             if isinstance(module, QModuleMixin...

[View in documentation](quantizer_quanto.py_docs.md)

### `not_missing_keys`

Occurrences: 3

Context: ... from optimum.quanto import QModuleMixin          not_missing_keys = []         for name, module in model.named_modu...

[View in documentation](quantizer_quanto.py_docs.md)

### `optimum.quanto`

Occurrences: 2

Context: ...f is_optimum_quanto_available():             from optimum.quanto import QModuleMixin          not_missing_keys = [...

[View in documentation](quantizer_quanto.py_docs.md)

### `param_name`

Occurrences: 5

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         if is_optimum_qu...

[View in documentation](quantizer_quanto.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...ssing_keys if k not in not_missing_keys]      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_quanto.py_docs.md)

### `param_value`

Occurrences: 2

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_quanto.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...nit__(quantization_config, **kwargs)         self.post_init()      def post_init(self):         r"""         ...

[View in documentation](quantizer_quanto.py_docs.md)

### `pre_quantized`

Occurrences: 1

Context: ...ation_config.activations is not None and not self.pre_quantized:             raise ValueError(                 "W...

[View in documentation](quantizer_quanto.py_docs.md)

### `quantization_config`

Occurrences: 10

Context: ...  is_torch_available,     logging, ) from ..utils.quantization_config import QuantoConfig   if is_torch_available():   ...

[View in documentation](quantizer_quanto.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...ional, Union  from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:  ...

[View in documentation](quantizer_quanto.py_docs.md)

### `replace_with_quanto_layers`

Occurrences: 2

Context: ...*kwargs     ):         from ..integrations import replace_with_quanto_layers          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_quanto.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...    Quantizer for the quanto library     """      required_packages = ["quanto", "accelerate"]     requires_parameter...

[View in documentation](quantizer_quanto.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...]     requires_parameters_quantization = True     requires_calibration = False      def __init__(self, quantization_conf...

[View in documentation](quantizer_quanto.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...me)         module.freeze()         module.weight.requires_grad = False      def adjust_target_dtype(self, target...

[View in documentation](quantizer_quanto.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ... required_packages = ["quanto", "accelerate"]     requires_parameters_quantization = True     requires_calibration = False      def ...

[View in documentation](quantizer_quanto.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...       return True      def is_serializable(self, safe_serialization=None):         return False ...

[View in documentation](quantizer_quanto.py_docs.md)

### `target_device`

Occurrences: 2

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_quanto.py_docs.md)

### `target_dtype`

Occurrences: 3

Context: ...s_grad = False      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtype":         from ac...

[View in documentation](quantizer_quanto.py_docs.md)

### `tensor_name`

Occurrences: 2

Context: ...timum.quanto import QModuleMixin          module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_quanto.py_docs.md)

### `torch`

Occurrences: 10

Context: ...uantoConfig   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Qu...

[View in documentation](quantizer_quanto.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional, Union  from .base...

[View in documentation](quantizer_quanto.py_docs.md)

### `update_device_map`

Occurrences: 1

Context: ...`pip install accelerate`)"             )      def update_device_map(self, device_map):         if device_map is None:...

[View in documentation](quantizer_quanto.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...             )         return device_map      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_quanto.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...ype = torch.float32         return dtype      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](quantizer_quanto.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...ntization aware training."             )      def validate_environment(self, *args, **kwargs):         if not is_optimum...

[View in documentation](quantizer_quanto.py_docs.md)

