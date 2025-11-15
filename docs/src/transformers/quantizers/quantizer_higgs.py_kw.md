# Keywords: quantizer_higgs.py

**File**: `src/transformers/quantizers/quantizer_higgs.py`
**Keywords extracted**: 76

---

## Keyword Index

### `HfQuantizer`

Occurrences: 2

Context: ...rom ..utils.logging import tqdm from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_higgs.py_docs.md)

### `HiggsHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class HiggsHfQuantizer(HfQuantizer):     """     Quantizer of the HIGGS ...

[View in documentation](quantizer_higgs.py_docs.md)

### `HiggsLinear`

Occurrences: 8

Context: ...space_streamk          from ..integrations import HiggsLinear          flute_workspaces = {}         flute_modu...

[View in documentation](quantizer_higgs.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_higgs.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ... not is_accelerate_available():             raise ImportError("Using `higgs` quantization requires Accelerate: ...

[View in documentation](quantizer_higgs.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... not torch.cuda.is_available():             raise NotImplementedError("HIGGS quantization is only supported on GPU. Ple...

[View in documentation](quantizer_higgs.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_accelerate_available, is_...

[View in documentation](quantizer_higgs.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_higgs.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from ..utils.logging import tqdm from ...

[View in documentation](quantizer_higgs.py_docs.md)

### `TuneMetaData`

Occurrences: 2

Context: ...Model", **kwargs):         from flute.tune import TuneMetaData, maybe_tune_and_repack         from flute.utils i...

[View in documentation](quantizer_higgs.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...         if device_map is None:             raise ValueError(                 "You are attempting to load a HI...

[View in documentation](quantizer_higgs.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lute-kernel", "fast_hadamard_transform"]      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_higgs.py_docs.md)

### `_dequantize`

Occurrences: 1

Context: ...e         else:             return False      def _dequantize(self, model):         from ..integrations import ...

[View in documentation](quantizer_higgs.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...zation_config = self.quantization_config      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_higgs.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...nexpected key {key} in module {module}")      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_higgs.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...6`."             )          return dtype      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_higgs.py_docs.md)

### `dequantize_higgs`

Occurrences: 2

Context: ...(self, model):         from ..integrations import dequantize_higgs          model = dequantize_higgs(model)         ...

[View in documentation](quantizer_higgs.py_docs.md)

### `device_map`

Occurrences: 9

Context: ...zation_config      def validate_environment(self, device_map, **kwargs):         if not torch.cuda.is_availabl...

[View in documentation](quantizer_higgs.py_docs.md)

### `fast_hadamard_transform`

Occurrences: 3

Context: ... = True     required_packages = ["flute-kernel", "fast_hadamard_transform"]      def __init__(self, quantization_config: Qu...

[View in documentation](quantizer_higgs.py_docs.md)

### `flute.tune`

Occurrences: 1

Context: ...model: "PreTrainedModel", **kwargs):         from flute.tune import TuneMetaData, maybe_tune_and_repack       ...

[View in documentation](quantizer_higgs.py_docs.md)

### `flute.utils`

Occurrences: 1

Context: ... TuneMetaData, maybe_tune_and_repack         from flute.utils import make_workspace_streamk          from ..int...

[View in documentation](quantizer_higgs.py_docs.md)

### `flute_dict`

Occurrences: 2

Context: ....integrations import quantize_with_higgs          flute_dict = quantize_with_higgs(             param_value.to...

[View in documentation](quantizer_higgs.py_docs.md)

### `flute_modules`

Occurrences: 2

Context: ...iggsLinear          flute_workspaces = {}         flute_modules = {name: module for name, module in model.named_m...

[View in documentation](quantizer_higgs.py_docs.md)

### `flute_workspaces`

Occurrences: 4

Context: ...  from ..integrations import HiggsLinear          flute_workspaces = {}         flute_modules = {name: module for na...

[View in documentation](quantizer_higgs.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ....             module.tune_metadata = TuneMetaData.from_dict(self.quantization_config.tune_metadata[name])    ...

[View in documentation](quantizer_higgs.py_docs.md)

### `full_key`

Occurrences: 2

Context: ....bias"):                 return False             full_key = f"{prefix}.{key}"             return any(name i...

[View in documentation](quantizer_higgs.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class HiggsHfQuantizer(HfQuantizer): ...

[View in documentation](quantizer_higgs.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_higgs.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...inear          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_higgs.py_docs.md)

### `group_size`

Occurrences: 1

Context: ...on_config.p,             self.quantization_config.group_size,             self.quantization_config.hadamard_si...

[View in documentation](quantizer_higgs.py_docs.md)

### `hadamard_size`

Occurrences: 1

Context: ....group_size,             self.quantization_config.hadamard_size,         )         del param_value          modul...

[View in documentation](quantizer_higgs.py_docs.md)

### `higgs_names`

Occurrences: 2

Context: ...  from ..integrations import HiggsLinear          higgs_names = {name for name, module in model.named_modules()...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_accelerate_available, is_flute_available, is_hadamard_available, is_to...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... device_map, **kwargs):         if not torch.cuda.is_available():             raise NotImplementedError("HIGGS q...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_flute_available`

Occurrences: 2

Context: ...del  from ..utils import is_accelerate_available, is_flute_available, is_hadamard_available, is_torch_available, loggi...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_hadamard_available`

Occurrences: 2

Context: ...port is_accelerate_available, is_flute_available, is_hadamard_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...able(self) -> bool:         return False      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...lable, is_flute_available, is_hadamard_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_higgs.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...if not should_update(key)]      @property     def is_trainable(self) -> bool:         return False      def is_s...

[View in documentation](quantizer_higgs.py_docs.md)

### `make_workspace_streamk`

Occurrences: 2

Context: ...e_tune_and_repack         from flute.utils import make_workspace_streamk          from ..integrations import HiggsLinear  ...

[View in documentation](quantizer_higgs.py_docs.md)

### `maybe_tune_and_repack`

Occurrences: 2

Context: ...gs):         from flute.tune import TuneMetaData, maybe_tune_and_repack         from flute.utils import make_workspace_st...

[View in documentation](quantizer_higgs.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ..._dict()      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         fr...

[View in documentation](quantizer_higgs.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t_module_from_name   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_ac...

[View in documentation](quantizer_higgs.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...= get_module_from_name(model, param_name)         module_name = ".".join(param_name.split(".")[:-1])         fo...

[View in documentation](quantizer_higgs.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...ns import replace_with_higgs_linear          self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_higgs.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...modules = {name: module for name, module in model.named_modules() if isinstance(module, HiggsLinear)}         for...

[View in documentation](quantizer_higgs.py_docs.md)

### `param_name`

Occurrences: 5

Context: ...el",         param_value: "torch.Tensor",         param_name: str,         target_device: "torch.device",     ...

[View in documentation](quantizer_higgs.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...serialization=None):         return True      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_higgs.py_docs.md)

### `param_value`

Occurrences: 3

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_higgs.py_docs.md)

### `quantization_config`

Occurrences: 17

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_avai...

[View in documentation](quantizer_higgs.py_docs.md)

### `quantize_with_higgs`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import quantize_with_higgs          flute_dict = quantize_with_higgs(       ...

[View in documentation](quantizer_higgs.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...g import tqdm from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:  ...

[View in documentation](quantizer_higgs.py_docs.md)

### `replace_with_higgs_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_higgs_linear          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_higgs.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...e     requires_parameters_quantization = True     required_packages = ["flute-kernel", "fast_hadamard_transform"]    ...

[View in documentation](quantizer_higgs.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...antization of full-precision models.     """      requires_calibration = False     requires_parameters_quantization = Tr...

[View in documentation](quantizer_higgs.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...dule._parameters[key] = torch.nn.Parameter(value, requires_grad=False)             elif key in module._buffers:  ...

[View in documentation](quantizer_higgs.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...ls.     """      requires_calibration = False     requires_parameters_quantization = True     required_packages = ["flute-kernel", "...

[View in documentation](quantizer_higgs.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return False      def is_serializable(self, safe_serialization=None):         return True      def param_needs_q...

[View in documentation](quantizer_higgs.py_docs.md)

### `should_update`

Occurrences: 2

Context: ... if isinstance(module, HiggsLinear)}          def should_update(key: str) -> bool:             if key.endswith("....

[View in documentation](quantizer_higgs.py_docs.md)

### `target_device`

Occurrences: 2

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_higgs.py_docs.md)

### `tensor_name`

Occurrences: 2

Context: ....integrations import HiggsLinear          module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_higgs.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...ization_config.tune_metadata[module_name] = value.to_dict()             else:                 raise ValueEr...

[View in documentation](quantizer_higgs.py_docs.md)

### `torch`

Occurrences: 14

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Hi...

[View in documentation](quantizer_higgs.py_docs.md)

### `tqdm`

Occurrences: 2

Context: ...E_CHECKING, Optional  from ..utils.logging import tqdm from .base import HfQuantizer from .quantizers_ut...

[View in documentation](quantizer_higgs.py_docs.md)

### `tune_metadata`

Occurrences: 9

Context: ...= torch.nn.Buffer(value)             elif key == "tune_metadata":                 module.tune_metadata = value   ...

[View in documentation](quantizer_higgs.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from ..utils.logg...

[View in documentation](quantizer_higgs.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...vice from the device_map."             )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_higgs.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...a[name] = module.tune_metadata.to_dict()      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](quantizer_higgs.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, device_map, **kwargs):         if not torch...

[View in documentation](quantizer_higgs.py_docs.md)

