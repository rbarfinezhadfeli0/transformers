# Keywords: quantizer_quark.py

**File**: `src/transformers/quantizers/quantizer_quark.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HfQuantizer`

Occurrences: 2

Context: ...om typing import TYPE_CHECKING  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_quark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 Advanced Micro Devices, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_quark.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...   if not is_quark_available():             raise ImportError(                 "Loading a Quark quantized model...

[View in documentation](quantizer_quark.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_quark_available, logging ...

[View in documentation](quantizer_quark.py_docs.md)

### `QuarkHfQuantizer`

Occurrences: 1

Context: ..._point": "output_quantizer.zero_point", }   class QuarkHfQuantizer(HfQuantizer):     """     Quark quantizer (https:...

[View in documentation](quantizer_quark.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...imitations under the License.  from typing import TYPE_CHECKING  from .base import HfQuantizer   if TYPE_CHECKING...

[View in documentation](quantizer_quark.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... requires_parameters_quantization = True      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_quark.py_docs.md)

### `_load_parameter_into_model`

Occurrences: 2

Context: ..., **kwargs):         from ..modeling_utils import _load_parameter_into_model          postfix = param_name.split(".")[-1]     ...

[View in documentation](quantizer_quark.py_docs.md)

### `_map_to_quark`

Occurrences: 2

Context: ...args):         from quark.torch.export.api import _map_to_quark          _map_to_quark(             model,       ...

[View in documentation](quantizer_quark.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ....com/latest/install.html."             )      def _process_model_before_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_quark.py_docs.md)

### `bias_quantizer`

Occurrences: 2

Context: ...le": "weight_quantizer.scale",     "bias_scale": "bias_quantizer.scale",     "input_scale": "input_quantizer.scale...

[View in documentation](quantizer_quark.py_docs.md)

### `bias_scale`

Occurrences: 1

Context: ...   "weight_scale": "weight_quantizer.scale",     "bias_scale": "bias_quantizer.scale",     "input_scale": "inp...

[View in documentation](quantizer_quark.py_docs.md)

### `bias_zero_point`

Occurrences: 1

Context: ..._zero_point": "weight_quantizer.zero_point",     "bias_zero_point": "bias_quantizer.zero_point",     "input_zero_po...

[View in documentation](quantizer_quark.py_docs.md)

### `create_quantized_param`

Occurrences: 2

Context: ...t mismatch the model parameters keys, we use the `create_quantized_param` method     # to load the checkpoints, remapping ...

[View in documentation](quantizer_quark.py_docs.md)

### `custom_mode`

Occurrences: 2

Context: ...=self.json_export_config.pack_method,             custom_mode=self.quantization_config.custom_mode,         )  ...

[View in documentation](quantizer_quark.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt is_quark_available, logging   logger = logging.get_logger(__name__)   CHECKPOINT_KEYS = {     "weight_scale...

[View in documentation](quantizer_quark.py_docs.md)

### `input_quantizer`

Occurrences: 2

Context: ...ale": "bias_quantizer.scale",     "input_scale": "input_quantizer.scale",     "output_scale": "output_quantizer.sca...

[View in documentation](quantizer_quark.py_docs.md)

### `input_scale`

Occurrences: 1

Context: ...",     "bias_scale": "bias_quantizer.scale",     "input_scale": "input_quantizer.scale",     "output_scale": "o...

[View in documentation](quantizer_quark.py_docs.md)

### `input_zero_point`

Occurrences: 1

Context: ...as_zero_point": "bias_quantizer.zero_point",     "input_zero_point": "input_quantizer.zero_point",     "output_zero_...

[View in documentation](quantizer_quark.py_docs.md)

### `is_quark_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_quark_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](quantizer_quark.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...del, param_name, param.to(param_device))      def is_serializable(self, safe_serialization=None):         return Fa...

[View in documentation](quantizer_quark.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...one):         return False      @property     def is_trainable(self):         return False ...

[View in documentation](quantizer_quark.py_docs.md)

### `json_export_config`

Occurrences: 3

Context: ...it__(quantization_config, **kwargs)          self.json_export_config = quantization_config.json_export_config      def...

[View in documentation](quantizer_quark.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_qu...

[View in documentation](quantizer_quark.py_docs.md)

### `output_quantizer`

Occurrences: 2

Context: ...e": "input_quantizer.scale",     "output_scale": "output_quantizer.scale",     "weight_zero_point": "weight_quantize...

[View in documentation](quantizer_quark.py_docs.md)

### `output_scale`

Occurrences: 1

Context: ...     "input_scale": "input_quantizer.scale",     "output_scale": "output_quantizer.scale",     "weight_zero_poin...

[View in documentation](quantizer_quark.py_docs.md)

### `output_zero_point`

Occurrences: 1

Context: ...t_zero_point": "input_quantizer.zero_point",     "output_zero_point": "output_quantizer.zero_point", }   class QuarkH...

[View in documentation](quantizer_quark.py_docs.md)

### `pack_method`

Occurrences: 2

Context: ...elf.quantization_config.quant_config,             pack_method=self.json_export_config.pack_method,             ...

[View in documentation](quantizer_quark.py_docs.md)

### `param_device`

Occurrences: 2

Context: ...e_quantized_param(self, model, param, param_name, param_device, **kwargs):         from ..modeling_utils import ...

[View in documentation](quantizer_quark.py_docs.md)

### `param_name`

Occurrences: 6

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         return True     ...

[View in documentation](quantizer_quark.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...om_mode,         )          return model      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_quark.py_docs.md)

### `quant_config`

Occurrences: 1

Context: ...      model,             self.quantization_config.quant_config,             pack_method=self.json_export_config....

[View in documentation](quantizer_quark.py_docs.md)

### `quantization_config`

Occurrences: 5

Context: ...eters_quantization = True      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_quark.py_docs.md)

### `quark.torch.export.api`

Occurrences: 1

Context: ...model: "PreTrainedModel", **kwargs):         from quark.torch.export.api import _map_to_quark          _map_to_quark(     ...

[View in documentation](quantizer_quark.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tization with quark is not supported for now.     required_packages = ["quark"]      # Checkpoints are expected to be...

[View in documentation](quantizer_quark.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...https://quark.docs.amd.com/latest/).     """      requires_calibration = True  # On-the-fly quantization with quark is n...

[View in documentation](quantizer_quark.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ... to load the checkpoints, remapping the keys.     requires_parameters_quantization = True      def __init__(self, quantization_confi...

[View in documentation](quantizer_quark.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ....to(param_device))      def is_serializable(self, safe_serialization=None):         return False      @property     de...

[View in documentation](quantizer_quark.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import TYPE_CHECKING  from .base import HfQuantiz...

[View in documentation](quantizer_quark.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...= quantization_config.json_export_config      def validate_environment(self, *args, **kwargs):         if not is_quark_a...

[View in documentation](quantizer_quark.py_docs.md)

### `weight_quantizer`

Occurrences: 2

Context: ...ame__)   CHECKPOINT_KEYS = {     "weight_scale": "weight_quantizer.scale",     "bias_scale": "bias_quantizer.scale",...

[View in documentation](quantizer_quark.py_docs.md)

### `weight_scale`

Occurrences: 1

Context: ...g.get_logger(__name__)   CHECKPOINT_KEYS = {     "weight_scale": "weight_quantizer.scale",     "bias_scale": "bi...

[View in documentation](quantizer_quark.py_docs.md)

### `weight_zero_point`

Occurrences: 1

Context: ...   "output_scale": "output_quantizer.scale",     "weight_zero_point": "weight_quantizer.zero_point",     "bias_zero_p...

[View in documentation](quantizer_quark.py_docs.md)

### `zero_point`

Occurrences: 4

Context: ...cale",     "weight_zero_point": "weight_quantizer.zero_point",     "bias_zero_point": "bias_quantizer.zero_poi...

[View in documentation](quantizer_quark.py_docs.md)

