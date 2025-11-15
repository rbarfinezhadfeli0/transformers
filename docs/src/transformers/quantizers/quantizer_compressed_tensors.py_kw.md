# Keywords: quantizer_compressed_tensors.py

**File**: `src/transformers/quantizers/quantizer_compressed_tensors.py`
**Keywords extracted**: 48

---

## Keyword Index

### `CompressedTensorsConfig`

Occurrences: 3

Context: ..., logging from ..utils.quantization_config import CompressedTensorsConfig from .base import HfQuantizer   if is_torch_avail...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `CompressedTensorsHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class CompressedTensorsHfQuantizer(HfQuantizer):     """     Quantizer for the compr...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ... import CompressedTensorsConfig from .base import HfQuantizer   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...compressed_tensors_available():             raise ImportError(                 "Using `compressed_tensors` quan...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `ModelCompressor`

Occurrences: 2

Context: ...       from compressed_tensors.compressors import ModelCompressor          self.compressor = ModelCompressor.from_c...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...quired_packages = ["compressed_tensors"]      def __init__(self, quantization_config: CompressedTensorsConfi...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...f.compressor.compress_model(model=model)      def _process_model_after_weight_loading(self, model, **kwargs):         """Decompress loa...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...mpressed_tensors.")         return dtype      def _process_model_before_weight_loading(self, model, **kwargs):         from compressed_t...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `additional_plan`

Occurrences: 2

Context: ...l)      def update_tp_plan(self, config):         additional_plan = {             "layers.*.feed_forward.experts.*....

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `apply_quantization_config`

Occurrences: 2

Context: ...      from compressed_tensors.quantization import apply_quantization_config          ct_quantization_config = self.compressor...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `base_model_tp_plan`

Occurrences: 2

Context: ...config() is not None and config.get_text_config().base_model_tp_plan is not None:             config.get_text_config()...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `compress_model`

Occurrences: 1

Context: ...compressed         ):             self.compressor.compress_model(model=model)      def _process_model_after_weight...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `compressed_tensors`

Occurrences: 8

Context: ...tizer(HfQuantizer):     """     Quantizer for the compressed_tensors package.  Loads and restores models to     quanti...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `compressed_tensors.compressors`

Occurrences: 1

Context: ...     quantization_config.post_init()         from compressed_tensors.compressors import ModelCompressor          self.compressor =...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `compressed_tensors.quantization`

Occurrences: 1

Context: ...ight_loading(self, model, **kwargs):         from compressed_tensors.quantization import apply_quantization_config          ct_quan...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `ct_quantization_config`

Occurrences: 2

Context: ...ization import apply_quantization_config          ct_quantization_config = self.compressor.quantization_config          # ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `decompress_model`

Occurrences: 1

Context: ...ification_compressed:             self.compressor.decompress_model(model=model)      def update_tp_plan(self, config...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...se",             "layers.*.feed_forward.experts.*.down_proj.weight": "local_rowwise",         }         if co...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `feed_forward`

Occurrences: 5

Context: ...        additional_plan = {             "layers.*.feed_forward.experts.*.gate_proj.weight": "local_colwise",    ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `from_compression_config`

Occurrences: 1

Context: ...ressor          self.compressor = ModelCompressor.from_compression_config(quantization_config)         self.run_compressed ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ... = {             "layers.*.feed_forward.experts.*.gate_proj.weight": "local_colwise",             "layers.*.f...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class CompressedTensorsHfQuantizer(Hf...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...ht": "local_rowwise",         }         if config.get_text_config() is not None and config.get_text_config().base_m...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_compressed_tensors_available`

Occurrences: 3

Context: ...itations under the License.   from ..utils import is_compressed_tensors_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_qat_trainable`

Occurrences: 1

Context: ... is_trainable(self):         return True      def is_qat_trainable(self) -> bool:         """Loaded Models can carry...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_quantization_compressed`

Occurrences: 3

Context: ...        if (             self.quantization_config.is_quantization_compressed             or self.quantization_config.is_sparsi...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...zation_config.is_quantization_compressed      def is_serializable(self, safe_serialization=None) -> bool:         "...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_sparsification_compressed`

Occurrences: 2

Context: ...ompressed             or self.quantization_config.is_sparsification_compressed         ):             self.compressor.compress_m...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...m ..utils import is_compressed_tensors_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...an)          return config      @property     def is_trainable(self):         return True      def is_qat_traina...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `local_colwise`

Occurrences: 4

Context: ...yers.*.feed_forward.experts.*.gate_proj.weight": "local_colwise",             "layers.*.feed_forward.experts.*.ga...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `local_rowwise`

Occurrences: 1

Context: ...yers.*.feed_forward.experts.*.down_proj.weight": "local_rowwise",         }         if config.get_text_config() i...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...ompressed-tensors`"             )          # Call post_init here to ensure proper config setup when `run_comp...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `quantization_config`

Occurrences: 14

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import CompressedTensorsConfig from .base import ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...sors     """      requires_calibration = True     required_packages = ["compressed_tensors"]      def __init__(self, ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...ntized state with compressed_tensors     """      requires_calibration = True     required_packages = ["compressed_tenso...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `run_compressed`

Occurrences: 6

Context: ...ost_init here to ensure proper config setup when `run_compressed`         # is provided directly via CompressedTen...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...ization_compressed      def is_serializable(self, safe_serialization=None) -> bool:         """Models quantized using ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `torch`

Occurrences: 9

Context: ...HfQuantizer   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Co...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...se",             "layers.*.feed_forward.experts.*.up_proj.weight": "local_colwise",             "layers.*.f...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ... using compressed-tensors quantization")      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `update_tp_plan`

Occurrences: 1

Context: ...compressor.decompress_model(model=model)      def update_tp_plan(self, config):         additional_plan = {       ...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_compres...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

### `weight_scale`

Occurrences: 2

Context: ...       "layers.*.feed_forward.experts.*.gate_proj.weight_scale": "local_colwise",             "layers.*.feed_for...

[View in documentation](quantizer_compressed_tensors.py_docs.md)

