# Keywords: quantizer_awq.py

**File**: `src/transformers/quantizers/quantizer_awq.py`
**Keywords extracted**: 51

---

## Keyword Index

### `AWQLinearVersion`

Occurrences: 7

Context: ..., logging from ..utils.quantization_config import AWQLinearVersion   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_awq.py_docs.md)

### `AwqQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class AwqQuantizer(HfQuantizer):     """     4-bit quantization for ...

[View in documentation](quantizer_awq.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ... from packaging import version  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_awq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_awq.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...if not is_auto_awq_available():             raise ImportError("Loading an AWQ quantized model requires auto-awq...

[View in documentation](quantizer_awq.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_accelerate_available, is_...

[View in documentation](quantizer_awq.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...) < version.parse("0.2.6"):                 raise RuntimeError(                     "To use IPEX backend, you ne...

[View in documentation](quantizer_awq.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...nse. import importlib.metadata from typing import TYPE_CHECKING, Optional  from packaging import version  from .b...

[View in documentation](quantizer_awq.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...sk" in device_map.values():                 raise ValueError(                     "You are attempting to load ...

[View in documentation](quantizer_awq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...equired_packages = ["awq", "accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_awq.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ... you think this is a bug."             )      def _process_model_after_weight_loading(self, model, **kwargs):         if self.quantizat...

[View in documentation](quantizer_awq.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...UDA/XPU with AWQ.")         return dtype      def _process_model_before_weight_loading(         self, model: "PreTrainedModel", keep_in_...

[View in documentation](quantizer_awq.py_docs.md)

### `add_default_skips`

Occurrences: 1

Context: ...fig.modules_to_not_convert, keep_in_fp32_modules, add_default_skips=True         )          model, has_been_replaced ...

[View in documentation](quantizer_awq.py_docs.md)

### `device_map`

Occurrences: 13

Context: ...ig, **kwargs)      def validate_environment(self, device_map, **kwargs):         if not is_auto_awq_available(...

[View in documentation](quantizer_awq.py_docs.md)

### `do_fuse`

Occurrences: 2

Context: ...l, **kwargs):         if self.quantization_config.do_fuse:             from ..integrations import fuse_awq_...

[View in documentation](quantizer_awq.py_docs.md)

### `exllama_config`

Occurrences: 1

Context: ...q_exllama_modules(model, self.quantization_config.exllama_config)          if self.quantization_config.version == ...

[View in documentation](quantizer_awq.py_docs.md)

### `fuse_awq_modules`

Occurrences: 2

Context: ...g.do_fuse:             from ..integrations import fuse_awq_modules              model = fuse_awq_modules(model, self...

[View in documentation](quantizer_awq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class AwqQuantizer(HfQuantizer):     ...

[View in documentation](quantizer_awq.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...inear          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_awq.py_docs.md)

### `has_been_replaced`

Occurrences: 2

Context: ... add_default_skips=True         )          model, has_been_replaced = replace_with_awq_linear(             model, qua...

[View in documentation](quantizer_awq.py_docs.md)

### `importlib.metadata`

Occurrences: 3

Context: ...sions and # limitations under the License. import importlib.metadata from typing import TYPE_CHECKING, Optional  from ...

[View in documentation](quantizer_awq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_accelerate_available, is_auto_awq_available, is_torch_available, loggi...

[View in documentation](quantizer_awq.py_docs.md)

### `is_auto_awq_available`

Occurrences: 2

Context: ...del  from ..utils import is_accelerate_available, is_auto_awq_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_awq.py_docs.md)

### `is_available`

Occurrences: 8

Context: ...LinearVersion.GEMM             and not torch.cuda.is_available()             and not torch.xpu.is_available()   ...

[View in documentation](quantizer_awq.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...odel = post_init_awq_ipex_modules(model)      def is_serializable(self, safe_serialization=None):         # AWQ thr...

[View in documentation](quantizer_awq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...t is_accelerate_available, is_auto_awq_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_awq.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...False          return True      @property     def is_trainable(self):         # AWQ supports PEFT fine-tuning fr...

[View in documentation](quantizer_awq.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...= replace_quantization_scales(model, model.config.model_type)          if not has_been_replaced:             l...

[View in documentation](quantizer_awq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_ac...

[View in documentation](quantizer_awq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...ion_scales, replace_with_awq_linear          self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_awq.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... from typing import TYPE_CHECKING, Optional  from packaging import version  from .base import HfQuantizer   i...

[View in documentation](quantizer_awq.py_docs.md)

### `post_init_awq_exllama_modules`

Occurrences: 2

Context: ...n.EXLLAMA:             from ..integrations import post_init_awq_exllama_modules              model = post_init_awq_exllama_module...

[View in documentation](quantizer_awq.py_docs.md)

### `post_init_awq_ipex_modules`

Occurrences: 2

Context: ...sion.IPEX:             from ..integrations import post_init_awq_ipex_modules              model = post_init_awq_ipex_modules(m...

[View in documentation](quantizer_awq.py_docs.md)

### `quantization_config`

Occurrences: 16

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import AWQLinearVersion   if is_torch_available()...

[View in documentation](quantizer_awq.py_docs.md)

### `replace_quantization_scales`

Occurrences: 2

Context: ...*kwargs     ):         from ..integrations import replace_quantization_scales, replace_with_awq_linear          self.modules_to...

[View in documentation](quantizer_awq.py_docs.md)

### `replace_with_awq_linear`

Occurrences: 2

Context: ....integrations import replace_quantization_scales, replace_with_awq_linear          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_awq.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...ly inference     requires_calibration = True      required_packages = ["awq", "accelerate"]      def __init__(self, q...

[View in documentation](quantizer_awq.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ... data calibration - we support only inference     requires_calibration = True      required_packages = ["awq", "accelera...

[View in documentation](quantizer_awq.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...pex_modules(model)      def is_serializable(self, safe_serialization=None):         # AWQ through auto-awq has been al...

[View in documentation](quantizer_awq.py_docs.md)

### `torch`

Occurrences: 18

Context: ...nearVersion   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Aw...

[View in documentation](quantizer_awq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...under the License. import importlib.metadata from typing import TYPE_CHECKING, Optional  from packaging im...

[View in documentation](quantizer_awq.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...m the device_map."                     )      def update_dtype(self, dtype):         if dtype is None:          ...

[View in documentation](quantizer_awq.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ....__init__(quantization_config, **kwargs)      def validate_environment(self, device_map, **kwargs):         if not is_au...

[View in documentation](quantizer_awq.py_docs.md)

### `version`

Occurrences: 18

Context: ...rt TYPE_CHECKING, Optional  from packaging import version  from .base import HfQuantizer   if TYPE_CHECKING...

[View in documentation](quantizer_awq.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ....xpu.is_available()         ):             logger.warning_once("No CUDA or XPU found, consider switching to the ...

[View in documentation](quantizer_awq.py_docs.md)

