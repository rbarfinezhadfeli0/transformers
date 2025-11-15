# Keywords: quantizer_auto_round.py

**File**: `src/transformers/quantizers/quantizer_auto_round.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AutoRound`

Occurrences: 5

Context: ...ntizer(HfQuantizer):     """     Quantizer of the AutoRound method. (https://huggingface.co/papers/2309.05516...

[View in documentation](quantizer_auto_round.py_docs.md)

### `AutoRoundQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class AutoRoundQuantizer(HfQuantizer):     """     Quantizer of the AutoRo...

[View in documentation](quantizer_auto_round.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...om typing import TYPE_CHECKING  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_auto_round.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_auto_round.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... not is_auto_round_available():             raise ImportError(                 "Loading an AutoRound quantized ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_auto_round_available, is_...

[View in documentation](quantizer_auto_round.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_auto_round.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING  from .base import HfQuantizer   if TYPE_CHECKING...

[View in documentation](quantizer_auto_round.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...lf.used_backends)         else:             raise ValueError("AutoRound only sports pre-quantized models.")   ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e     required_packages = ["auto_round"]      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_auto_round.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...      self.used_backends = used_backends      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...`dtype` manually.")         return dtype      def _process_model_before_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `auto_round`

Occurrences: 3

Context: ...ires_calibration = True     required_packages = ["auto_round"]      def __init__(self, quantization_config: Qu...

[View in documentation](quantizer_auto_round.py_docs.md)

### `auto_round.inference.convert_model`

Occurrences: 2

Context: ... that are not strictly text-based.")         from auto_round.inference.convert_model import convert_hf_model, infer_target_device     ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `convert_hf_model`

Occurrences: 2

Context: ...   from auto_round.inference.convert_model import convert_hf_model, infer_target_device          if self.pre_quantiz...

[View in documentation](quantizer_auto_round.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ...y text-based.")         from auto_round.inference.convert_model import convert_hf_model, infer_target_device     ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `device_map`

Occurrences: 3

Context: ..._environment(self, *args, **kwargs):         self.device_map = kwargs.get("device_map")         if not is_auto...

[View in documentation](quantizer_auto_round.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class AutoRoundQuantizer(HfQuantizer)...

[View in documentation](quantizer_auto_round.py_docs.md)

### `infer_target_device`

Occurrences: 2

Context: ....inference.convert_model import convert_hf_model, infer_target_device          if self.pre_quantized:             targe...

[View in documentation](quantizer_auto_round.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...):         if model.__class__.main_input_name != "input_ids":             logger.warning("AutoRound offers on...

[View in documentation](quantizer_auto_round.py_docs.md)

### `is_auto_round_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_auto_round_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_auto_round.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...able(self) -> bool:         return False      def is_serializable(self, safe_serialization=None):         ## for gp...

[View in documentation](quantizer_auto_round.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...del  from ..utils import is_auto_round_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...ts pre-quantized models.")      @property     def is_trainable(self) -> bool:         return False      def is_s...

[View in documentation](quantizer_auto_round.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...inedModel", **kwargs):         if model.__class__.main_input_name != "input_ids":             logger.warning("AutoR...

[View in documentation](quantizer_auto_round.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_au...

[View in documentation](quantizer_auto_round.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...   from auto_round.inference.convert_model import post_init              post_init(model, self.used_backends)...

[View in documentation](quantizer_auto_round.py_docs.md)

### `pre_quantized`

Occurrences: 2

Context: ...rt_hf_model, infer_target_device          if self.pre_quantized:             target_device = infer_target_device(...

[View in documentation](quantizer_auto_round.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_avai...

[View in documentation](quantizer_auto_round.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...nly inference     requires_calibration = True     required_packages = ["auto_round"]      def __init__(self, quantiza...

[View in documentation](quantizer_auto_round.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ... data calibration - we support only inference     requires_calibration = True     required_packages = ["auto_round"]    ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return False      def is_serializable(self, safe_serialization=None):         ## for gptq/awq models, the quanti...

[View in documentation](quantizer_auto_round.py_docs.md)

### `target_device`

Occurrences: 2

Context: ...evice          if self.pre_quantized:             target_device = infer_target_device(self.device_map)           ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Au...

[View in documentation](quantizer_auto_round.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING  from .base import HfQuantiz...

[View in documentation](quantizer_auto_round.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...stall 'auto-round>=0.5'`)"             )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `used_backends`

Occurrences: 4

Context: ...target_device(self.device_map)             model, used_backends = convert_hf_model(model, target_device)         ...

[View in documentation](quantizer_auto_round.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ....__init__(quantization_config, **kwargs)      def validate_environment(self, *args, **kwargs):         self.device_map =...

[View in documentation](quantizer_auto_round.py_docs.md)

