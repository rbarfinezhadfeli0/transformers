# Keywords: quantizer_gptq.py

**File**: `src/transformers/quantizers/quantizer_gptq.py`
**Keywords extracted**: 53

---

## Keyword Index

### `GPTQConfig`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import GPTQConfig, QuantizationConfigMixin   if is_torch_available(...

[View in documentation](quantizer_gptq.py_docs.md)

### `GPTQQuantizer`

Occurrences: 2

Context: ...tall optimum`)")         from optimum.gptq import GPTQQuantizer          self.optimum_quantizer = GPTQQuantizer.f...

[View in documentation](quantizer_gptq.py_docs.md)

### `GptqHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class GptqHfQuantizer(HfQuantizer):     """     Quantizer of the GPTQ m...

[View in documentation](quantizer_gptq.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ... from packaging import version  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_gptq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_gptq.py_docs.md)

### `ImportError`

Occurrences: 5

Context: ... if not is_optimum_available():             raise ImportError("Loading a GPTQ quantized model requires optimum ...

[View in documentation](quantizer_gptq.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_auto_gptq_available, is_g...

[View in documentation](quantizer_gptq.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ...om ..utils.quantization_config import GPTQConfig, QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_gptq.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ... not torch.cuda.is_available():             raise RuntimeError("GPU is required to quantize or run quantize mode...

[View in documentation](quantizer_gptq.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... the License. import importlib from typing import TYPE_CHECKING  from packaging import version  from .base import...

[View in documentation](quantizer_gptq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gptqmodel"]     optimum_quantizer = None      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_gptq.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...quantizer.convert_model(model, **kwargs)      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_gptq.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ..._map = {"": 0}         return device_map      def _process_model_before_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_gptq.py_docs.md)

### `auto_gptq`

Occurrences: 4

Context: ...zer support calibration of the model through     `auto_gptq` or `gptqmodel` package. Quantization is done und...

[View in documentation](quantizer_gptq.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ...):                 model = self.optimum_quantizer.convert_model(model)             else:                 model = ...

[View in documentation](quantizer_gptq.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...    return dtype      def update_device_map(self, device_map):         if device_map is None:             devi...

[View in documentation](quantizer_gptq.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...r          self.optimum_quantizer = GPTQQuantizer.from_dict(self.quantization_config.to_dict_optimum())      ...

[View in documentation](quantizer_gptq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class GptqHfQuantizer(HfQuantizer):  ...

[View in documentation](quantizer_gptq.py_docs.md)

### `gptq_supports_cpu`

Occurrences: 2

Context: ...odel and auto-gptq, will use gptqmodel")          gptq_supports_cpu = (             is_auto_gptq_available()         ...

[View in documentation](quantizer_gptq.py_docs.md)

### `importlib`

Occurrences: 6

Context: ...sions and # limitations under the License. import importlib from typing import TYPE_CHECKING  from packaging ...

[View in documentation](quantizer_gptq.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...):         if model.__class__.main_input_name != "input_ids":             raise RuntimeError("We can only qua...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_auto_gptq_available`

Occurrences: 5

Context: ...utils import PreTrainedModel  from ..utils import is_auto_gptq_available, is_gptqmodel_available, is_optimum_available, is...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...      if not gptq_supports_cpu and not torch.cuda.is_available():             raise RuntimeError("GPU is require...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_gptqmodel_available`

Occurrences: 6

Context: ...odel  from ..utils import is_auto_gptq_available, is_gptqmodel_available, is_optimum_available, is_torch_available, loggin...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_optimum_available`

Occurrences: 3

Context: ...t is_auto_gptq_available, is_gptqmodel_available, is_optimum_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...nable(self) -> bool:         return True      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...le, is_gptqmodel_available, is_optimum_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_gptq.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...timum_quantizer.to_dict())      @property     def is_trainable(self) -> bool:         return True      def is_se...

[View in documentation](quantizer_gptq.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...inedModel", **kwargs):         if model.__class__.main_input_name != "input_ids":             raise RuntimeError("W...

[View in documentation](quantizer_gptq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_au...

[View in documentation](quantizer_gptq.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...       self.quantization_config.tokenizer = model.name_or_path              self.optimum_quantizer.quantize_mode...

[View in documentation](quantizer_gptq.py_docs.md)

### `optimum.gptq`

Occurrences: 1

Context: ...es optimum (`pip install optimum`)")         from optimum.gptq import GPTQQuantizer          self.optimum_quanti...

[View in documentation](quantizer_gptq.py_docs.md)

### `optimum_quantizer`

Occurrences: 7

Context: ...kages = ["optimum", "auto_gptq", "gptqmodel"]     optimum_quantizer = None      def __init__(self, quantization_confi...

[View in documentation](quantizer_gptq.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... importlib from typing import TYPE_CHECKING  from packaging import version  from .base import HfQuantizer   i...

[View in documentation](quantizer_gptq.py_docs.md)

### `post_init_model`

Occurrences: 1

Context: ...tized:             model = self.optimum_quantizer.post_init_model(model)         else:             if self.quantiza...

[View in documentation](quantizer_gptq.py_docs.md)

### `pre_quantized`

Occurrences: 2

Context: ...only quantize pure text model.")          if self.pre_quantized:             # compat: latest optimum has gptqmod...

[View in documentation](quantizer_gptq.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import GPTQConfig, QuantizationConfigMixin   if i...

[View in documentation](quantizer_gptq.py_docs.md)

### `quantize_model`

Occurrences: 1

Context: ....name_or_path              self.optimum_quantizer.quantize_model(model, self.quantization_config.tokenizer)       ...

[View in documentation](quantizer_gptq.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...el.     """      requires_calibration = False     required_packages = ["optimum", "auto_gptq", "gptqmodel"]     optim...

[View in documentation](quantizer_gptq.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ... they load a non-prequantized model.     """      requires_calibration = False     required_packages = ["optimum", "auto...

[View in documentation](quantizer_gptq.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...       return True      def is_serializable(self, safe_serialization=None):         return True ...

[View in documentation](quantizer_gptq.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...fig = GPTQConfig.from_dict(self.optimum_quantizer.to_dict())      @property     def is_trainable(self) -> b...

[View in documentation](quantizer_gptq.py_docs.md)

### `to_dict_optimum`

Occurrences: 1

Context: ... GPTQQuantizer.from_dict(self.quantization_config.to_dict_optimum())      def validate_environment(self, *args, **k...

[View in documentation](quantizer_gptq.py_docs.md)

### `torch`

Occurrences: 10

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Gp...

[View in documentation](quantizer_gptq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...itations under the License. import importlib from typing import TYPE_CHECKING  from packaging import versi...

[View in documentation](quantizer_gptq.py_docs.md)

### `update_device_map`

Occurrences: 1

Context: ...ciency with GPTQ.")         return dtype      def update_device_map(self, device_map):         if device_map is None:...

[View in documentation](quantizer_gptq.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ....4.3, optimum version should >= 1.24.0")      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_gptq.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...f.quantization_config.to_dict_optimum())      def validate_environment(self, *args, **kwargs):         if not is_optimum...

[View in documentation](quantizer_gptq.py_docs.md)

### `version`

Occurrences: 19

Context: ...yping import TYPE_CHECKING  from packaging import version  from .base import HfQuantizer   if TYPE_CHECKING...

[View in documentation](quantizer_gptq.py_docs.md)

