# Keywords: modeling_rope_utils.py

**File**: `src/transformers/modeling_rope_utils.py`
**Keywords extracted**: 102

---

## Keyword Index

### `DeekSeek`

Occurrences: 1

Context: ...arameters_dict.get("mscale_all_dim")      # NOTE: DeekSeek-V3 (and potentially other models) modify `max_pos...

[View in documentation](modeling_rope_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_rope_utils.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ... received_keys     if missing_keys:         raise KeyError(f"Missing required keys in `rope_parameters` for ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `Optional`

Occurrences: 39

Context: ...th from functools import wraps from typing import Optional, TypedDict  from .configuration_utils import PreT...

[View in documentation](modeling_rope_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 20

Context: ...onal, TypedDict  from .configuration_utils import PreTrainedConfig from .utils import is_torch_available, logging   ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ... 'rope_type'='{rope_type}'"             )   class RopeParameters(TypedDict):     """     Args:         rope_theta ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ...nctools import wraps from typing import Optional, TypedDict  from .configuration_utils import PreTrainedConfi...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_check_received_keys`

Occurrences: 7

Context: ...    "llama3": _compute_llama3_parameters, }   def _check_received_keys(     rope_type: str,     received_keys: set,     ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_compute_dynamic_ntk_parameters`

Occurrences: 2

Context: ...actor     return inv_freq, attention_factor   def _compute_dynamic_ntk_parameters(     config: Optional[PreTrainedConfig] = None,  ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_compute_linear_scaling_rope_parameters`

Occurrences: 2

Context: ...position_ids, **kwargs)      return wrapper   def _compute_linear_scaling_rope_parameters(     config: Optional[PreTrainedConfig] = None,  ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_compute_llama3_parameters`

Occurrences: 2

Context: ...ape)      return inv_freq, attention_factor   def _compute_llama3_parameters(     config: PreTrainedConfig,     device: "torch...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_compute_longrope_parameters`

Occurrences: 2

Context: ...    )     return inv_freq, attention_factor   def _compute_longrope_parameters(     config: PreTrainedConfig,     device: "torch...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_compute_yarn_parameters`

Occurrences: 2

Context: ...dim))     return inv_freq, attention_factor   def _compute_yarn_parameters(     config: PreTrainedConfig,     device: "torch...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_validate_default_rope_parameters`

Occurrences: 2

Context: ... 'rope_type'='{rope_type}': {unused_keys}")   def _validate_default_rope_parameters(     rope_parameters: dict, config: Optional[PreT...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_validate_dynamic_scaling_rope_parameters`

Occurrences: 2

Context: ... field must be a float >= 1, got {factor}")   def _validate_dynamic_scaling_rope_parameters(     rope_parameters: dict, config: Optional[PreT...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_validate_linear_scaling_rope_parameters`

Occurrences: 2

Context: ...ys, required_keys, ignore_keys=ignore_keys)   def _validate_linear_scaling_rope_parameters(     rope_parameters: dict, config: Optional[PreT...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_validate_llama3_parameters`

Occurrences: 2

Context: ..., got {attention_factor}"                 )   def _validate_llama3_parameters(rope_parameters: dict, config: PreTrainedConfig, ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_validate_longrope_parameters`

Occurrences: 2

Context: ... optimal downstream model usage."         )   def _validate_longrope_parameters(rope_parameters: dict, config: PreTrainedConfig, ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `_validate_yarn_parameters`

Occurrences: 2

Context: ... field must be a float >= 1, got {factor}")   def _validate_yarn_parameters(     rope_parameters: dict, config: Optional[PreT...

[View in documentation](modeling_rope_utils.py_docs.md)

### `attention_factor`

Occurrences: 47

Context: ...  dim = int(head_dim * partial_rotary_factor)     attention_factor = 1.0  # Unused in this type of RoPE      # Compu...

[View in documentation](modeling_rope_utils.py_docs.md)

### `attention_scaling`

Occurrences: 1

Context: ...T_FUNCTIONS[rope_type]             inv_freq, self.attention_scaling = rope_init_fn(                 self.config,     ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `beta_fast`

Occurrences: 18

Context: ...scale_all_dim` as avaialble.                 *   `beta_fast` (`float`, *optional*, defaults to 32): Parameter...

[View in documentation](modeling_rope_utils.py_docs.md)

### `beta_slow`

Occurrences: 18

Context: ...in the linear ramp function.                 *   `beta_slow` (`float`, *optional*, defaults to 1): Parameter ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...aps from typing import Optional, TypedDict  from .configuration_utils import PreTrainedConfig from .utils import is_tor...

[View in documentation](modeling_rope_utils.py_docs.md)

### `curr_rope_type`

Occurrences: 4

Context: ...f not is_field_in_new_format:                     curr_rope_type = rope_parameters.get("rope_type", rope_parameter...

[View in documentation](modeling_rope_utils.py_docs.md)

### `dynamic_frequency_update`

Occurrences: 2

Context: ...x}original_inv_freq", original_inv_freq)      def dynamic_frequency_update(self, position_ids, device, layer_type=None):    ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `dynamic_rope_update`

Occurrences: 1

Context: ...parameters = rope_parameters_per_layer_type   def dynamic_rope_update(rope_forward):     """     Decorator function to ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `ext_factors`

Occurrences: 3

Context: ...q_len > original_max_position_embeddings:         ext_factors = torch.tensor(long_factor, dtype=torch.float32, ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `find_correction_dim`

Occurrences: 3

Context: ... 1      # Compute the inverse frequencies     def find_correction_dim(num_rotations, dim, base, max_position_embeddings...

[View in documentation](modeling_rope_utils.py_docs.md)

### `find_correction_range`

Occurrences: 2

Context: ... * 2 * math.pi))) / (2 * math.log(base))      def find_correction_range(low_rot, high_rot, dim, base, max_position_embedd...

[View in documentation](modeling_rope_utils.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...  pass     else:         rope_parameters_dict = {"full_attention": rope_parameters_dict}      for rope_parameters ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ... limitations under the License.  import math from functools import wraps from typing import Optional, TypedDi...

[View in documentation](modeling_rope_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt is_torch_available, logging   logger = logging.get_logger(__name__)   if is_torch_available():     import t...

[View in documentation](modeling_rope_utils.py_docs.md)

### `get_mscale`

Occurrences: 4

Context: ...eddings = config.max_position_embeddings      def get_mscale(scale, mscale=1):         if scale <= 1:         ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `head_dim`

Occurrences: 38

Context: ...idden_size (`int`): The numerator when deriving a head_dim, if not provided directly.             *   num_at...

[View in documentation](modeling_rope_utils.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...erse frequencies will be derived.             *   hidden_size (`int`): The numerator when deriving a head_dim, ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `high_freq_factor`

Occurrences: 18

Context: ...           during smoothing.                 *   `high_freq_factor` (`float`): The scale factor used to compute `hig...

[View in documentation](modeling_rope_utils.py_docs.md)

### `high_freq_wavelen`

Occurrences: 4

Context: ...tor` (`float`): The scale factor used to compute `high_freq_wavelen` and                     the value for the denomi...

[View in documentation](modeling_rope_utils.py_docs.md)

### `high_rot`

Occurrences: 2

Context: ...og(base))      def find_correction_range(low_rot, high_rot, dim, base, max_position_embeddings, truncate):  ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `ignore_keys`

Occurrences: 24

Context: ...set,     optional_keys: Optional[set] = None,     ignore_keys: Optional[set] = None, ):     """Compare the rece...

[View in documentation](modeling_rope_utils.py_docs.md)

### `implicit_factor`

Occurrences: 3

Context: ...e pre-yarn and post-yarn context lengths.         implicit_factor = config.max_position_embeddings / original_max_p...

[View in documentation](modeling_rope_utils.py_docs.md)

### `inv_freq`

Occurrences: 21

Context: ...     )             self.register_buffer(f"{prefix}inv_freq", long_inv_freq, persistent=False)             se...

[View in documentation](modeling_rope_utils.py_docs.md)

### `inv_freq_extrapolation`

Occurrences: 2

Context: ...).to(device=device, dtype=torch.float) / dim)     inv_freq_extrapolation = 1.0 / pos_freqs     inv_freq_interpolation = 1....

[View in documentation](modeling_rope_utils.py_docs.md)

### `inv_freq_extrapolation_factor`

Occurrences: 3

Context: ...otational scaling corrected for extrapolation     inv_freq_extrapolation_factor = 1 - linear_ramp_factor(low, high, dim // 2).to(...

[View in documentation](modeling_rope_utils.py_docs.md)

### `inv_freq_interpolation`

Occurrences: 2

Context: ...     inv_freq_extrapolation = 1.0 / pos_freqs     inv_freq_interpolation = 1.0 / (factor * pos_freqs)      truncate = conf...

[View in documentation](modeling_rope_utils.py_docs.md)

### `inv_freq_llama`

Occurrences: 6

Context: ... wavelen > low_freq_wavelen: divide by factor     inv_freq_llama = torch.where(wavelen > low_freq_wavelen, inv_fre...

[View in documentation](modeling_rope_utils.py_docs.md)

### `inv_freq_shape`

Occurrences: 2

Context: ...t_factor, dtype=torch.float32, device=device)     inv_freq_shape = torch.arange(0, dim, 2, dtype=torch.int64, devi...

[View in documentation](modeling_rope_utils.py_docs.md)

### `is_field_in_new_format`

Occurrences: 2

Context: ...              }             else:                 is_field_in_new_format = any(layer_type in rope_parameters for layer_typ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `is_medium_freq`

Occurrences: 2

Context: ...ama / factor + smooth_factor * inv_freq_llama     is_medium_freq = ~(wavelen < high_freq_wavelen) * ~(wavelen > lo...

[View in documentation](modeling_rope_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._utils import PreTrainedConfig from .utils import is_torch_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `layer_type`

Occurrences: 51

Context: ...  rope_parameters_per_layer_type = {}         for layer_type in layer_types:             if rope_parameters is...

[View in documentation](modeling_rope_utils.py_docs.md)

### `layer_types`

Occurrences: 6

Context: ...rs = getattr(config, "rope_parameters", None)     layer_types = getattr(config, "layer_types", None)     if rop...

[View in documentation](modeling_rope_utils.py_docs.md)

### `linear_func`

Occurrences: 2

Context: ...     max += 0.001  # Prevent singularity          linear_func = (torch.arange(dim, dtype=torch.float32) - min) ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `linear_ramp_factor`

Occurrences: 2

Context: ...  return max(low, 0), min(high, dim - 1)      def linear_ramp_factor(min, max, dim):         if min == max:           ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `long_factor`

Occurrences: 16

Context: ... ratio between those values.                 *   `long_factor` (`float`, *optional*): The scale factor applied ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `long_inv_freq`

Occurrences: 4

Context: ... = ROPE_INIT_FUNCTIONS[rope_type]                 long_inv_freq, _ = rope_init_fn(                     self.confi...

[View in documentation](modeling_rope_utils.py_docs.md)

### `longrope_frequency_update`

Occurrences: 2

Context: ...     The decorated forward pass.     """      def longrope_frequency_update(self, position_ids, device, layer_type=None):    ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `low_freq_factor`

Occurrences: 20

Context: ...denominator of the smoothing factor prior to the `low_freq_factor` shift.                 *   `low_freq_factor` (`f...

[View in documentation](modeling_rope_utils.py_docs.md)

### `low_freq_wavelen`

Occurrences: 6

Context: ...e                     wavelength is greater than `low_freq_wavelen` prior to smoothing, and 2) to all inverse freque...

[View in documentation](modeling_rope_utils.py_docs.md)

### `low_rot`

Occurrences: 2

Context: ... * math.log(base))      def find_correction_range(low_rot, high_rot, dim, base, max_position_embeddings, tr...

[View in documentation](modeling_rope_utils.py_docs.md)

### `math`

Occurrences: 11

Context: ...ions and # limitations under the License.  import math from functools import wraps from typing import Op...

[View in documentation](modeling_rope_utils.py_docs.md)

### `max_position_embeddings`

Occurrences: 43

Context: ..., "original_max_position_embeddings", self.config.max_position_embeddings         )         if layer_type is None:         ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `max_seq_len_cached`

Occurrences: 6

Context: ...           rope_type = self.rope_type             max_seq_len_cached = self.max_seq_len_cached             original_in...

[View in documentation](modeling_rope_utils.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...t None:         received_keys -= ignore_keys      missing_keys = required_keys - received_keys     if missing_ke...

[View in documentation](modeling_rope_utils.py_docs.md)

### `mscale_all_dim`

Occurrences: 11

Context: ...e value is inferred from `factor`, `mscale`, and `mscale_all_dim` as avaialble.                 *   `beta_fast` (`...

[View in documentation](modeling_rope_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...ad_dim, if not provided directly.             *   num_attention_heads (`int`): The denominator when deriving a head_dim...

[View in documentation](modeling_rope_utils.py_docs.md)

### `num_rotations`

Occurrences: 2

Context: ...e inverse frequencies     def find_correction_dim(num_rotations, dim, base, max_position_embeddings):         """...

[View in documentation](modeling_rope_utils.py_docs.md)

### `old_context_len`

Occurrences: 4

Context: ...actor"]  # `4` in the original implementation     old_context_len = rope_parameters_dict["original_max_position_emb...

[View in documentation](modeling_rope_utils.py_docs.md)

### `optional_keys`

Occurrences: 9

Context: ...  received_keys: set,     required_keys: set,     optional_keys: Optional[set] = None,     ignore_keys: Optional[...

[View in documentation](modeling_rope_utils.py_docs.md)

### `original_inv_freq`

Occurrences: 16

Context: ...           rope_type = self.rope_type             original_inv_freq = self.original_inv_freq             prefix = "" ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 59

Context: ...    seq_len = torch.max(position_ids) + 1         original_max_position_embeddings = getattr(             self.config, "original_max...

[View in documentation](modeling_rope_utils.py_docs.md)

### `original_max_seq_len`

Occurrences: 3

Context: ..._len_cached", seq_len)          if seq_len < self.original_max_seq_len and max_seq_len_cached > self.original_max_seq_le...

[View in documentation](modeling_rope_utils.py_docs.md)

### `partial_rotary_factor`

Occurrences: 26

Context: ...dden_size // num_attention_heads.             *   partial_rotary_factor (`float`, *optional*): If less than 1.0, inverse ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `pos_freqs`

Occurrences: 3

Context: ... words, interpolation = apply scaling factor.     pos_freqs = base ** (torch.arange(0, dim, 2).to(device=devi...

[View in documentation](modeling_rope_utils.py_docs.md)

### `position_ids`

Occurrences: 10

Context: ...     """      def longrope_frequency_update(self, position_ids, device, layer_type=None):         """Longrope us...

[View in documentation](modeling_rope_utils.py_docs.md)

### `ramp_func`

Occurrences: 2

Context: ...dtype=torch.float32) - min) / (max - min)         ramp_func = torch.clamp(linear_func, 0, 1)         return r...

[View in documentation](modeling_rope_utils.py_docs.md)

### `received_keys`

Occurrences: 19

Context: ...def _check_received_keys(     rope_type: str,     received_keys: set,     required_keys: set,     optional_keys: ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...pe=layer_type,                 )             self.register_buffer(f"{prefix}inv_freq", long_inv_freq, persistent=Fa...

[View in documentation](modeling_rope_utils.py_docs.md)

### `required_keys`

Occurrences: 17

Context: ...(     rope_type: str,     received_keys: set,     required_keys: set,     optional_keys: Optional[set] = None,   ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_config_validation`

Occurrences: 1

Context: ...   "llama3": _validate_llama3_parameters, }   def rope_config_validation(config: PreTrainedConfig, ignore_keys: Optional[s...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_forward`

Occurrences: 4

Context: ...rameters_per_layer_type   def dynamic_rope_update(rope_forward):     """     Decorator function to update the Ro...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_init_fn`

Occurrences: 4

Context: ..., f"{layer_type}_long_inv_freq"):                 rope_init_fn = ROPE_INIT_FUNCTIONS[rope_type]                 ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_parameters`

Occurrences: 108

Context: ...h layer type (backward compatibility)     """     rope_parameters = getattr(config, "rope_parameters", None)     la...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_parameters_dict`

Occurrences: 39

Context: ...    # For backward compatibility standardize the `rope_parameters_dict` if it uses old format     standardize_rope_param...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_parameters_per_layer_type`

Occurrences: 5

Context: ...E for each layer as nested dict     else:         rope_parameters_per_layer_type = {}         for layer_type in layer_types:      ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_theta`

Occurrences: 39

Context: ...mport torch   def standardize_rope_params(config, rope_theta: float | dict[str, float] | None = None):     """...

[View in documentation](modeling_rope_utils.py_docs.md)

### `rope_type`

Occurrences: 69

Context: ...rameters is None:             rope_parameters = {"rope_type": "default", "rope_theta": rope_theta}         el...

[View in documentation](modeling_rope_utils.py_docs.md)

### `seq_len`

Occurrences: 38

Context: ...l pretraining length, short otherwise."""         seq_len = torch.max(position_ids) + 1         original_ma...

[View in documentation](modeling_rope_utils.py_docs.md)

### `short_factor`

Occurrences: 16

Context: ...al_max_position_embeddings`.                 *   `short_factor` (`float`, *optional*): The scale factor applied ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `smooth_factor`

Occurrences: 3

Context: ...polate between the two, using a smooth factor     smooth_factor = (old_context_len / wavelen - low_freq_factor) /...

[View in documentation](modeling_rope_utils.py_docs.md)

### `smoothed_inv_freq`

Occurrences: 2

Context: ...actor) / (high_freq_factor - low_freq_factor)     smoothed_inv_freq = (1 - smooth_factor) * inv_freq_llama / factor +...

[View in documentation](modeling_rope_utils.py_docs.md)

### `standardize_rope_params`

Occurrences: 6

Context: ...  if is_torch_available():     import torch   def standardize_rope_params(config, rope_theta: float | dict[str, float] | No...

[View in documentation](modeling_rope_utils.py_docs.md)

### `torch`

Occurrences: 49

Context: ...r(__name__)   if is_torch_available():     import torch   def standardize_rope_params(config, rope_theta:...

[View in documentation](modeling_rope_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se.  import math from functools import wraps from typing import Optional, TypedDict  from .configuration_u...

[View in documentation](modeling_rope_utils.py_docs.md)

### `unused_keys`

Occurrences: 4

Context: ...eys}")      if optional_keys is not None:         unused_keys = received_keys - required_keys - optional_keys  ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `validation_fn`

Occurrences: 3

Context: ..., rope_parameters.get("type", "default"))         validation_fn = ROPE_VALIDATION_FUNCTIONS.get(rope_type)       ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ... if implicit_factor != factor:             logger.warning_once(                 f"The explicitly set RoPE scalin...

[View in documentation](modeling_rope_utils.py_docs.md)

### `which`

Occurrences: 9

Context: ...   rope_theta (`float`): The base wavelength from which the inverse frequencies will be derived.         ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...al_max_seq_len)      @wraps(rope_forward)     def wrapper(self, x, position_ids, layer_type=None):         ...

[View in documentation](modeling_rope_utils.py_docs.md)

### `wraps`

Occurrences: 2

Context: ...r the License.  import math from functools import wraps from typing import Optional, TypedDict  from .con...

[View in documentation](modeling_rope_utils.py_docs.md)

