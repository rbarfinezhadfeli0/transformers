# Keywords: quantizer_finegrained_fp8.py

**File**: `src/transformers/quantizers/quantizer_finegrained_fp8.py`
**Keywords extracted**: 80

---

## Keyword Index

### `ConversionType`

Occurrences: 1

Context: ...      return dtype      # TODO: make this into a `ConversionType` ops -> potentially requires all weights on all r...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `FP8Expert`

Occurrences: 2

Context: ...       from ..integrations.finegrained_fp8 import FP8Expert, FP8Linear          module, tensor_name = get_mod...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `FP8Linear`

Occurrences: 6

Context: ...       from ..integrations.finegrained_fp8 import FP8Linear         from ..modeling_utils import _load_parame...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `FineGrainedFP8HfQuantizer`

Occurrences: 1

Context: ...el  logger = logging.get_logger(__name__)   class FineGrainedFP8HfQuantizer(HfQuantizer):     """     FP8 quantization implem...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...is_torch_xpu_available, logging from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...   if not is_torch_available():             raise ImportError(                 "Using fp8 quantization requires...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  logger = logging.get_logger(__name__)   class Fi...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...) or is_torch_xpu_available()):             raise RuntimeError("No GPU or XPU found. A GPU or XPU is needed for ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...from typing import TYPE_CHECKING, Optional  from ..utils import is_accelerate_avai...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...(major == 8 and minor < 9):                 raise ValueError(                     "FP8 quantized models is onl...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e     required_packages = ["accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `_load_parameter_into_model`

Occurrences: 3

Context: ...rt FP8Linear         from ..modeling_utils import _load_parameter_into_model          # Sanity checks         module, tensor_n...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...        return True         return False      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...mlp": "gather",             }              config.base_model_tp_plan = text_plan          return config      def is_se...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `block_size_m`

Occurrences: 5

Context: ...x = torch.finfo(torch.float8_e4m3fn).max          block_size_m, block_size_n = self.quantization_config.weight_b...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `block_size_n`

Occurrences: 5

Context: ...o(torch.float8_e4m3fn).max          block_size_m, block_size_n = self.quantization_config.weight_block_size     ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `compute_capability`

Occurrences: 2

Context: ...        if torch.cuda.is_available():             compute_capability = torch.cuda.get_device_capability()             ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...nding on the layer type (moe -> no if ep)     def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `device_map`

Occurrences: 10

Context: ...l = `{major}.{minor}`"                 )          device_map = kwargs.get("device_map")         if device_map ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...": "local_colwise",                 "layers.*.mlp.down_proj.weight": "local_rowwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ype to torch.float32 as no dtype was specified in from_pretrained")             dtype = torch.float32         retur...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...lf_attn": "gather",                 "layers.*.mlp.gate_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `get_accelerator_warm_up_factor`

Occurrences: 1

Context: ...able(self) -> bool:         return False      def get_accelerator_warm_up_factor(self):         # Pre-processing is done cleanly, ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ...le():             compute_capability = torch.cuda.get_device_capability()             major, minor = compute_capability  ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ng_utils import PreTrainedModel  logger = logging.get_logger(__name__)   class FineGrainedFP8HfQuantizer(HfQua...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if is_torch_available():     import torch  if T...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...econds         self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...port TYPE_CHECKING, Optional  from ..utils import is_accelerate_available, is_torch_available, is_torch_xpu_available, logg...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...nstall accelerate`)")          if not (torch.cuda.is_available() or is_torch_xpu_available()):             raise...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ..._plan = text_plan          return config      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...nal  from ..utils import is_accelerate_available, is_torch_available, is_torch_xpu_available, logging from .base impor...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...port is_accelerate_available, is_torch_available, is_torch_xpu_available, logging from .base import HfQuantizer from .quan...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return False      def get_...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...cal_colwise",                 "layers.*.self_attn.k_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `local_colwise`

Occurrences: 10

Context: ...             "layers.*.self_attn.q_proj.weight": "local_colwise",                 "layers.*.self_attn.q_proj.weig...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `local_rowwise`

Occurrences: 4

Context: ...             "layers.*.self_attn.o_proj.weight": "local_rowwise",                 "layers.*.self_attn.o_proj.weig...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `max_abs`

Occurrences: 2

Context: ...# Calculate scaling factor for each block         max_abs = torch.amax(torch.abs(param_value), dim=(-1, -2)...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ..._config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         fr...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...):     import torch  if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  logger = logging.get_logg...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...r          # takes 2 fucking seconds         self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ssing_keys = []         for name, module in model.named_modules():             if isinstance(module, FP8Linear): ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `not_missing_keys`

Occurrences: 3

Context: ...    from ..integrations import FP8Linear          not_missing_keys = []         for name, module in model.named_modu...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...cal_colwise",                 "layers.*.self_attn.o_proj.weight": "local_rowwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `param_name`

Occurrences: 6

Context: ...el",         param_value: "torch.Tensor",         param_name: str,         target_device: "torch.device",     ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...".", 1)[0] + ".weight_scale_inv", scale)      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `param_value`

Occurrences: 10

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `param_value_orig_shape`

Occurrences: 2

Context: ...k_size_m}, {block_size_n})"             )         param_value_orig_shape = param_value.shape          param_value = param_...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `pre_quantized`

Occurrences: 3

Context: ...t None:             if (                 not self.pre_quantized                 and isinstance(device_map, dict) ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...text_plan = {                 "layers.*.self_attn.q_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `quantization_config`

Occurrences: 10

Context: ...packages = ["accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `quantized_param`

Occurrences: 6

Context: ...ueeze(-1)          # Quantize the weights         quantized_param = torch.clamp(param_value * scale, min=fp8_min, m...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...able, logging from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if is_torch_availab...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `replace_with_fp8_linear`

Occurrences: 2

Context: ...       from ..integrations.finegrained_fp8 import replace_with_fp8_linear          # takes 2 fucking seconds         self.m...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...ation = True     requires_calibration = False     required_packages = ["accelerate"]      def __init__(self, quantiza...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...      requires_parameters_quantization = True     requires_calibration = False     required_packages = ["accelerate"]   ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...th e4m3fn formats based on platform.     """      requires_parameters_quantization = True     requires_calibration = False     requi...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...     return config      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `scale_orig_shape`

Occurrences: 2

Context: ...1, -2))         scale = fp8_max / max_abs         scale_orig_shape = scale.shape         scale = scale.unsqueeze(-1)...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `self_attn`

Occurrences: 9

Context: ...          text_plan = {                 "layers.*.self_attn.q_proj.weight": "local_colwise",                 ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `target_device`

Occurrences: 2

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `tensor_name`

Occurrences: 6

Context: ...to_model          # Sanity checks         module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `text_plan`

Occurrences: 2

Context: ..."Qwen3" in config.__class__.__name__:             text_plan = {                 "layers.*.self_attn.q_proj.we...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `torch`

Occurrences: 22

Context: ...e_from_name   if is_torch_available():     import torch  if TYPE_CHECKING:     from ..modeling_utils impo...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import TYPE_CHECKING, Optional  from ..utils impo...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...": "local_colwise",                 "layers.*.mlp.up_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ... from the device_map."                 )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...zation_config = self.quantization_config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `update_tp_plan`

Occurrences: 1

Context: ...re to put     # the gather and that's it.     def update_tp_plan(self, config):         if "Qwen3" in config.__cla...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...cal_colwise",                 "layers.*.self_attn.v_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_torch_a...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...        if device_map is None:             logger.warning_once(                 "You have loaded an FP8 model on...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `weight_block_size`

Occurrences: 1

Context: ...k_size_m, block_size_n = self.quantization_config.weight_block_size          rows, cols = param_value.shape[-2:]     ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `weight_scale`

Occurrences: 1

Context: ...r("Expect unquantized weights but got a quantized weight_scale")          param_value = param_value.to(target_de...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

### `weight_scale_inv`

Occurrences: 9

Context: ...      return                 # if tensor_name == "weight_scale_inv":                 #     raise ValueError("Expect ...

[View in documentation](quantizer_finegrained_fp8.py_docs.md)

