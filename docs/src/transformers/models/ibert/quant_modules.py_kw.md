# Keywords: quant_modules.py

**File**: `src/transformers/models/ibert/quant_modules.py`
**Keywords extracted**: 130

---

## Keyword Index

### `FixedPointMul`

Occurrences: 2

Context: ...factor)         else:             quant_act_int = FixedPointMul.apply(                 x,                 pre_act...

[View in documentation](quant_modules.py_docs.md)

### `Function`

Occurrences: 6

Context: ...h from torch import nn from torch.autograd import Function  from ...utils import logging   logger = logging....

[View in documentation](quant_modules.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...hael Mahoney, Kurt Keutzer - UC Berkeley) and The HuggingFace Inc. team. # Copyright (c) 20121, NVIDIA CORPORAT...

[View in documentation](quant_modules.py_docs.md)

### `IntGELU`

Occurrences: 1

Context: ...           bias_scaling_factor,         )   class IntGELU(nn.Module):     """     Quantized version of `tor...

[View in documentation](quant_modules.py_docs.md)

### `IntLayerNorm`

Occurrences: 1

Context: ... exp_int * scaling_factor, scaling_factor   class IntLayerNorm(nn.Module):     """     Quantized version of `tor...

[View in documentation](quant_modules.py_docs.md)

### `IntSoftmax`

Occurrences: 1

Context: ...rn x_int * scaling_factor, scaling_factor   class IntSoftmax(nn.Module):     """     Quantized version of `tor...

[View in documentation](quant_modules.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...dule):     """     Quantized version of `torch.nn.LayerNorm`. Adds quantization-specific arguments on top of ...

[View in documentation](quant_modules.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...elf.x_max += 1e-5         else:             raise NotImplementedError("per-channel mode is not currently supported for ...

[View in documentation](quant_modules.py_docs.md)

### `QuantAct`

Occurrences: 5

Context: ...caling_factor, self.weight_scaling_factor   class QuantAct(nn.Module):     """     Quantizes the given activ...

[View in documentation](quant_modules.py_docs.md)

### `QuantEmbedding`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class QuantEmbedding(nn.Module):     """     Quantized version of `tor...

[View in documentation](quant_modules.py_docs.md)

### `QuantLinear`

Occurrences: 2

Context: ...ect_output_scale, self.act_scaling_factor   class QuantLinear(nn.Module):     """     Quantized version of `tor...

[View in documentation](quant_modules.py_docs.md)

### `SymmetricQuantFunction`

Occurrences: 5

Context: ...ntile_mode = False         self.weight_function = SymmetricQuantFunction.apply      def forward(self, x, positions=None, i...

[View in documentation](quant_modules.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...r or not the layer is quantized.     """      def __init__(         self,         num_embeddings,         em...

[View in documentation](quant_modules.py_docs.md)

### `__repr__`

Occurrences: 3

Context: ...ot currently supported for activation.")      def __repr__(self):         return (             f"{self.__cla...

[View in documentation](quant_modules.py_docs.md)

### `abs_int`

Occurrences: 2

Context: ...tor**2)         sign = torch.sign(x_int)          abs_int = torch.min(torch.abs(x_int), -b_int)         y_i...

[View in documentation](quant_modules.py_docs.md)

### `act_function`

Occurrences: 2

Context: ...nnel         self.percentile = False         self.act_function = SymmetricQuantFunction.apply          if not se...

[View in documentation](quant_modules.py_docs.md)

### `act_range_momentum`

Occurrences: 9

Context: ...   Bitwidth for the quantized activation.         act_range_momentum (`float`, *optional*, defaults to `0.95`):       ...

[View in documentation](quant_modules.py_docs.md)

### `act_scaling_factor`

Occurrences: 6

Context: ...torch.zeros(1))             self.register_buffer("act_scaling_factor", torch.zeros(1))             self.x_min -= 1e-5 ...

[View in documentation](quant_modules.py_docs.md)

### `activation_bit`

Occurrences: 9

Context: ...uantizes the given activation.      Args:         activation_bit (`int`):             Bitwidth for the quantized a...

[View in documentation](quant_modules.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...         if not self.quant_mode:             self.activation_fn = nn.GELU()          self.k = 1.4142         self...

[View in documentation](quant_modules.py_docs.md)

### `b_int`

Occurrences: 5

Context: ...def int_erf(self, x_int, scaling_factor):         b_int = torch.floor(self.coeff[1] / scaling_factor)    ...

[View in documentation](quant_modules.py_docs.md)

### `backward`

Occurrences: 4

Context: ...    return new_quant_x      @staticmethod     def backward(ctx, grad_output):         scale = ctx.scale     ...

[View in documentation](quant_modules.py_docs.md)

### `batch_frexp`

Occurrences: 3

Context: ...output):         return grad_output.clone()   def batch_frexp(inputs, max_bit=31):     """     Decompose the sc...

[View in documentation](quant_modules.py_docs.md)

### `bias_bit`

Occurrences: 5

Context: ...       Bitwidth for the quantized weight.         bias_bit (`int`, *optional*, defaults to `32`):           ...

[View in documentation](quant_modules.py_docs.md)

### `bias_int`

Occurrences: 2

Context: ...ta.detach() / (self.weight.data.detach())         bias_int = floor_ste.apply(bias / scaling_factor)         ...

[View in documentation](quant_modules.py_docs.md)

### `bias_integer`

Occurrences: 3

Context: ...(out_features))             self.register_buffer("bias_integer", torch.zeros_like(self.bias))          self.weig...

[View in documentation](quant_modules.py_docs.md)

### `bias_scaling_factor`

Occurrences: 4

Context: ...e_mode, self.fc_scaling_factor         )          bias_scaling_factor = self.fc_scaling_factor * prev_act_scaling_facto...

[View in documentation](quant_modules.py_docs.md)

### `bit_num`

Occurrences: 3

Context: ...ing factor of the input tensor *pre_act*.         bit_num (`int`):             Quantization bitwidth.      ...

[View in documentation](quant_modules.py_docs.md)

### `c_int`

Occurrences: 4

Context: ...rch.floor(self.coeff[1] / scaling_factor)         c_int = torch.floor(self.coeff[2] / scaling_factor**2) ...

[View in documentation](quant_modules.py_docs.md)

### `channel_len`

Occurrences: 2

Context: ... to or not use channel-wise quantization.         channel_len (`int`, *optional*):             Specify the chan...

[View in documentation](quant_modules.py_docs.md)

### `correct_output_scale`

Occurrences: 2

Context: ...  identity_scaling_factor,             )          correct_output_scale = self.act_scaling_factor.view(-1)          retur...

[View in documentation](quant_modules.py_docs.md)

### `decimal`

Occurrences: 4

Context: ...ions and # limitations under the License.  import decimal  import numpy as np import torch from torch impor...

[View in documentation](quant_modules.py_docs.md)

### `dim_sqrt`

Occurrences: 4

Context: ...output_bit         self.max_bit = 32         self.dim_sqrt = None         self.activation = QuantAct(self.ou...

[View in documentation](quant_modules.py_docs.md)

### `emb_int`

Occurrences: 2

Context: ...de, self.weight_scaling_factor         )          emb_int = nn.functional.embedding(             x,        ...

[View in documentation](quant_modules.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...__(         self,         num_embeddings,         embedding_dim,         padding_idx=None,         max_norm=None,...

[View in documentation](quant_modules.py_docs.md)

### `exp_int`

Occurrences: 11

Context: ... / x0_int)         r = x_int - x0_int * q         exp_int, exp_scaling_factor = self.int_polynomial(r, scal...

[View in documentation](quant_modules.py_docs.md)

### `exp_int_sum`

Occurrences: 2

Context: ...      exp_int = exp / exp_scaling_factor          exp_int_sum = exp_int.sum(dim=-1, keepdim=True)         facto...

[View in documentation](quant_modules.py_docs.md)

### `exp_scaling_factor`

Occurrences: 6

Context: ...)         r = x_int - x0_int * q         exp_int, exp_scaling_factor = self.int_polynomial(r, scaling_factor)         ...

[View in documentation](quant_modules.py_docs.md)

### `fc_scaling_factor`

Occurrences: 4

Context: ..._like(self.weight))         self.register_buffer("fc_scaling_factor", torch.zeros(self.out_features))         if bias...

[View in documentation](quant_modules.py_docs.md)

### `floor_ste`

Occurrences: 12

Context: ...oeff[0]          # avoid overflow         y_int = floor_ste.apply(y_int / 2**self.const)         scaling_fact...

[View in documentation](quant_modules.py_docs.md)

### `force_dequant`

Occurrences: 9

Context: ...   Whether or not the layer is quantized.         force_dequant (`str`, *optional*, defaults to `"none"`):       ...

[View in documentation](quant_modules.py_docs.md)

### `forward`

Occurrences: 10

Context: ..._function = SymmetricQuantFunction.apply      def forward(self, x, positions=None, incremental_state=None):...

[View in documentation](quant_modules.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...t(max_bit) - output_e      return (         torch.from_numpy(output_m).to(inputs.device).view(shape_of_input),...

[View in documentation](quant_modules.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...  from ...utils import logging   logger = logging.get_logger(__name__)   class QuantEmbedding(nn.Module):     ...

[View in documentation](quant_modules.py_docs.md)

### `get_percentile_min_max`

Occurrences: 1

Context: ...ng_factor          return x, scaling_factor   def get_percentile_min_max(input, lower_percentile, upper_percentile, output...

[View in documentation](quant_modules.py_docs.md)

### `grad_output`

Occurrences: 11

Context: ..._quant_x      @staticmethod     def backward(ctx, grad_output):         scale = ctx.scale         if len(grad_o...

[View in documentation](quant_modules.py_docs.md)

### `identity_grad`

Occurrences: 3

Context: ...ethod     def backward(ctx, grad_output):         identity_grad = None         if ctx.identity is not None:      ...

[View in documentation](quant_modules.py_docs.md)

### `identity_scaling_factor`

Occurrences: 8

Context: ...aling_factor=None,         identity=None,         identity_scaling_factor=None,         specified_min=None,         specifi...

[View in documentation](quant_modules.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...antized.     """      def __init__(         self, in_features, out_features, bias=True, weight_bit=8, bias_bit=...

[View in documentation](quant_modules.py_docs.md)

### `incremental_state`

Occurrences: 1

Context: ...n.apply      def forward(self, x, positions=None, incremental_state=None):         if not self.quant_mode:           ...

[View in documentation](quant_modules.py_docs.md)

### `input_length`

Occurrences: 3

Context: ...rcentile min and max value of *input*     """     input_length = input.shape[0]      lower_index = round(input_l...

[View in documentation](quant_modules.py_docs.md)

### `int_erf`

Occurrences: 2

Context: ...c         self.coeff[2] /= self.coeff[0]      def int_erf(self, x_int, scaling_factor):         b_int = tor...

[View in documentation](quant_modules.py_docs.md)

### `int_exp`

Occurrences: 2

Context: ...ctor**2         return z, scaling_factor      def int_exp(self, x_int, scaling_factor):         with torch....

[View in documentation](quant_modules.py_docs.md)

### `int_m_shifted`

Occurrences: 2

Context: ...())     tmp_m = []     for m in output_m:         int_m_shifted = int(             decimal.Decimal(m * (2**max_bi...

[View in documentation](quant_modules.py_docs.md)

### `int_polynomial`

Occurrences: 2

Context: ...[0]         self.coef[2] /= self.coef[0]      def int_polynomial(self, x_int, scaling_factor):         with torch....

[View in documentation](quant_modules.py_docs.md)

### `linear_quantize`

Occurrences: 2

Context: ....item()     return lower_bound, upper_bound   def linear_quantize(input, scale, zero_point, inplace=False):     """...

[View in documentation](quant_modules.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ch.autograd import Function  from ...utils import logging   logger = logging.get_logger(__name__)   class Q...

[View in documentation](quant_modules.py_docs.md)

### `lower_bound`

Occurrences: 5

Context: ...ex).values      if lower_percentile == 0:         lower_bound = upper_bound * 0         # lower_index += 1     ...

[View in documentation](quant_modules.py_docs.md)

### `lower_index`

Occurrences: 3

Context: ...t*     """     input_length = input.shape[0]      lower_index = round(input_length * (1 - lower_percentile * 0....

[View in documentation](quant_modules.py_docs.md)

### `lower_percentile`

Occurrences: 4

Context: ...caling_factor   def get_percentile_min_max(input, lower_percentile, upper_percentile, output_tensor=False):     """ ...

[View in documentation](quant_modules.py_docs.md)

### `max_bit`

Occurrences: 11

Context: ...        self.output_bit = output_bit         self.max_bit = 32         self.quant_mode = quant_mode        ...

[View in documentation](quant_modules.py_docs.md)

### `max_norm`

Occurrences: 5

Context: ... embedding_dim,         padding_idx=None,         max_norm=None,         norm_type=2.0,         scale_grad_b...

[View in documentation](quant_modules.py_docs.md)

### `mean_int`

Occurrences: 2

Context: ...e(std)         x_int = x / scaling_factor         mean_int = round_ste.apply(x_int.mean(axis=2, keepdim=True...

[View in documentation](quant_modules.py_docs.md)

### `new_quant_x`

Occurrences: 4

Context: ...ale.device)          n = 2 ** (k - 1) - 1         new_quant_x = linear_quantize(x, scale, zero_point, inplace=F...

[View in documentation](quant_modules.py_docs.md)

### `new_scale`

Occurrences: 8

Context: ...type(torch.float)).type(torch.double)             new_scale = _A / _B             new_scale = reshape(new_sca...

[View in documentation](quant_modules.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...(self, x_int, scaling_factor):         with torch.no_grad():             b_int = torch.floor(self.coef[1] /...

[View in documentation](quant_modules.py_docs.md)

### `norm_type`

Occurrences: 5

Context: ... padding_idx=None,         max_norm=None,         norm_type=2.0,         scale_grad_by_freq=False,         sp...

[View in documentation](quant_modules.py_docs.md)

### `normalized_shape`

Occurrences: 5

Context: ...linear" is given.     """      def __init__(self, normalized_shape, eps, output_bit=8, quant_mode=False, force_dequa...

[View in documentation](quant_modules.py_docs.md)

### `num_bits`

Occurrences: 2

Context: ...point)   def symmetric_linear_quantization_params(num_bits, saturation_min, saturation_max, per_channel=Fals...

[View in documentation](quant_modules.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ...     """      def __init__(         self,         num_embeddings,         embedding_dim,         padding_idx=None,...

[View in documentation](quant_modules.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ations under the License.  import decimal  import numpy as np import torch from torch import nn from torc...

[View in documentation](quant_modules.py_docs.md)

### `out_features`

Occurrences: 6

Context: ..."""      def __init__(         self, in_features, out_features, bias=True, weight_bit=8, bias_bit=32, per_channe...

[View in documentation](quant_modules.py_docs.md)

### `output_bit`

Occurrences: 11

Context: ... on top of `torch.nn.Softmax`.      Args:         output_bit (`int`):             Bitwidth for the layer outpu...

[View in documentation](quant_modules.py_docs.md)

### `output_e`

Occurrences: 4

Context: ...ensor     inputs = inputs.view(-1)      output_m, output_e = np.frexp(inputs.cpu().numpy())     tmp_m = []  ...

[View in documentation](quant_modules.py_docs.md)

### `output_m`

Occurrences: 4

Context: ...be a 1-d tensor     inputs = inputs.view(-1)      output_m, output_e = np.frexp(inputs.cpu().numpy())     tm...

[View in documentation](quant_modules.py_docs.md)

### `output_tensor`

Occurrences: 3

Context: ...in_max(input, lower_percentile, upper_percentile, output_tensor=False):     """     Calculate the percentile max ...

[View in documentation](quant_modules.py_docs.md)

### `overflow_fallback`

Occurrences: 2

Context: ... {int(shift_old)} -> {int(self.shift)}")      def overflow_fallback(self, y_int):         """         This fallback f...

[View in documentation](quant_modules.py_docs.md)

### `padding_idx`

Occurrences: 5

Context: ...   num_embeddings,         embedding_dim,         padding_idx=None,         max_norm=None,         norm_type=2....

[View in documentation](quant_modules.py_docs.md)

### `per_channel`

Occurrences: 19

Context: ...dating the activation quantization range.         per_channel (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quant_modules.py_docs.md)

### `percentile_mode`

Occurrences: 6

Context: ...        self.quant_mode = quant_mode         self.percentile_mode = False         self.weight_function = SymmetricQ...

[View in documentation](quant_modules.py_docs.md)

### `pre_act`

Occurrences: 6

Context: ...nteger arithmetic on hardware.      Args:         pre_act (`torch.Tensor`):             Input tensor.      ...

[View in documentation](quant_modules.py_docs.md)

### `pre_act_scaling_factor`

Occurrences: 10

Context: ...    def forward(         self,         x,         pre_act_scaling_factor=None,         identity=None,         identity_sca...

[View in documentation](quant_modules.py_docs.md)

### `prev_act_scaling_factor`

Occurrences: 8

Context: ...ode})"         return s      def forward(self, x, prev_act_scaling_factor=None):         if not self.quant_mode:           ...

[View in documentation](quant_modules.py_docs.md)

### `quant_act_int`

Occurrences: 3

Context: ... # this is for the input quantization             quant_act_int = self.act_function(x, self.activation_bit, self....

[View in documentation](quant_modules.py_docs.md)

### `quant_mode`

Occurrences: 44

Context: ...dating the activation quantization range.         quant_mode (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quant_modules.py_docs.md)

### `register_buffer`

Occurrences: 9

Context: ...os([num_embeddings, embedding_dim]))         self.register_buffer("weight_scaling_factor", torch.zeros(1))         ...

[View in documentation](quant_modules.py_docs.md)

### `round_ste`

Occurrences: 2

Context: ...    x_int = x / scaling_factor         mean_int = round_ste.apply(x_int.mean(axis=2, keepdim=True))         y...

[View in documentation](quant_modules.py_docs.md)

### `saturation_max`

Occurrences: 5

Context: ...ear_quantization_params(num_bits, saturation_min, saturation_max, per_channel=False):     """     Compute the scal...

[View in documentation](quant_modules.py_docs.md)

### `saturation_min`

Occurrences: 5

Context: ...ef symmetric_linear_quantization_params(num_bits, saturation_min, saturation_max, per_channel=False):     """     ...

[View in documentation](quant_modules.py_docs.md)

### `scale_grad_by_freq`

Occurrences: 5

Context: ...    max_norm=None,         norm_type=2.0,         scale_grad_by_freq=False,         sparse=False,         _weight=None...

[View in documentation](quant_modules.py_docs.md)

### `scaling_factor`

Occurrences: 41

Context: ...2] /= self.coeff[0]      def int_erf(self, x_int, scaling_factor):         b_int = torch.floor(self.coeff[1] / sca...

[View in documentation](quant_modules.py_docs.md)

### `set_shift`

Occurrences: 2

Context: ....output_bit, quant_mode=self.quant_mode)      def set_shift(self, y_int):         with torch.no_grad():      ...

[View in documentation](quant_modules.py_docs.md)

### `shape_of_input`

Occurrences: 3

Context: ...torch.Tensor)`: mantisa and exponent     """      shape_of_input = inputs.size()      # trans the input to be a 1-...

[View in documentation](quant_modules.py_docs.md)

### `shift_int`

Occurrences: 2

Context: ....int_erf(x_int, scaling_factor / self.k)          shift_int = 1.0 // sigmoid_scaling_factor          x_int = ...

[View in documentation](quant_modules.py_docs.md)

### `shift_old`

Occurrences: 2

Context: ...int / 2**self.max_bit)).ceil()).max()             shift_old = self.shift             self.shift = torch.max(s...

[View in documentation](quant_modules.py_docs.md)

### `sigmoid_int`

Occurrences: 2

Context: ... None          x_int = x / scaling_factor         sigmoid_int, sigmoid_scaling_factor = self.int_erf(x_int, sca...

[View in documentation](quant_modules.py_docs.md)

### `sigmoid_scaling_factor`

Occurrences: 3

Context: ...  x_int = x / scaling_factor         sigmoid_int, sigmoid_scaling_factor = self.int_erf(x_int, scaling_factor / self.k)   ...

[View in documentation](quant_modules.py_docs.md)

### `specified_max`

Occurrences: 3

Context: ..._factor=None,         specified_min=None,         specified_max=None,     ):         x_act = x if identity is Non...

[View in documentation](quant_modules.py_docs.md)

### `specified_min`

Occurrences: 3

Context: ...ne,         identity_scaling_factor=None,         specified_min=None,         specified_max=None,     ):         ...

[View in documentation](quant_modules.py_docs.md)

### `std_int`

Occurrences: 2

Context: ...sqrt kernel that produces the same output         std_int = floor_ste.apply(torch.sqrt(var_int)) * 2**self....

[View in documentation](quant_modules.py_docs.md)

### `symmetric_linear_quantization_params`

Occurrences: 4

Context: ...).expand(1)          self.weight_scaling_factor = symmetric_linear_quantization_params(self.weight_bit, w_min, w_max, False)         sel...

[View in documentation](quant_modules.py_docs.md)

### `tmp_m`

Occurrences: 3

Context: ..._m, output_e = np.frexp(inputs.cpu().numpy())     tmp_m = []     for m in output_m:         int_m_shifted...

[View in documentation](quant_modules.py_docs.md)

### `torch`

Occurrences: 112

Context: ...cense.  import decimal  import numpy as np import torch from torch import nn from torch.autograd import F...

[View in documentation](quant_modules.py_docs.md)

### `torch.autograd`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.autograd import Function  from ...utils import logging   l...

[View in documentation](quant_modules.py_docs.md)

### `upper_bound`

Occurrences: 5

Context: ...ound(input_length * upper_percentile * 0.01)      upper_bound = torch.kthvalue(input, k=upper_index).values    ...

[View in documentation](quant_modules.py_docs.md)

### `upper_index`

Occurrences: 2

Context: ...input_length * (1 - lower_percentile * 0.01))     upper_index = round(input_length * upper_percentile * 0.01)  ...

[View in documentation](quant_modules.py_docs.md)

### `upper_percentile`

Occurrences: 3

Context: ...f get_percentile_min_max(input, lower_percentile, upper_percentile, output_tensor=False):     """     Calculate the ...

[View in documentation](quant_modules.py_docs.md)

### `var_int`

Occurrences: 10

Context: ...ad():             y_sq_int = y_int**2             var_int = torch.sum(y_sq_int, axis=2, keepdim=True)      ...

[View in documentation](quant_modules.py_docs.md)

### `w_max`

Occurrences: 5

Context: ...      w_min = w_transform.min().expand(1)         w_max = w_transform.max().expand(1)          self.weigh...

[View in documentation](quant_modules.py_docs.md)

### `w_min`

Occurrences: 5

Context: ...ght         w_transform = w.data.detach()         w_min = w_transform.min().expand(1)         w_max = w_t...

[View in documentation](quant_modules.py_docs.md)

### `w_transform`

Occurrences: 8

Context: ...e,             )          w = self.weight         w_transform = w.data.detach()         w_min = w_transform.min...

[View in documentation](quant_modules.py_docs.md)

### `weight_bit`

Occurrences: 14

Context: ...n top of `torch.nn.Embedding`.      Args:         weight_bit (`int`, *optional*, defaults to `8`):            ...

[View in documentation](quant_modules.py_docs.md)

### `weight_function`

Occurrences: 5

Context: ...        self.percentile_mode = False         self.weight_function = SymmetricQuantFunction.apply      def forward(s...

[View in documentation](quant_modules.py_docs.md)

### `weight_integer`

Occurrences: 6

Context: ...r", torch.zeros(1))         self.register_buffer("weight_integer", torch.zeros_like(self.weight))          self.we...

[View in documentation](quant_modules.py_docs.md)

### `weight_scaling_factor`

Occurrences: 5

Context: ...s, embedding_dim]))         self.register_buffer("weight_scaling_factor", torch.zeros(1))         self.register_buffer("w...

[View in documentation](quant_modules.py_docs.md)

### `wx_int`

Occurrences: 2

Context: ...s addition of identity activation                 wx_int = torch.round(identity / identity_scaling_factor)...

[View in documentation](quant_modules.py_docs.md)

### `x_act`

Occurrences: 4

Context: ...=None,         specified_max=None,     ):         x_act = x if identity is None else identity + x        ...

[View in documentation](quant_modules.py_docs.md)

### `x_int`

Occurrences: 26

Context: ...tor = prev_act_scaling_factor.view(1, -1)         x_int = x / prev_act_scaling_factor          return (  ...

[View in documentation](quant_modules.py_docs.md)

### `x_int_max`

Occurrences: 2

Context: ...None          x_int = x / scaling_factor          x_int_max, _ = x_int.max(dim=-1, keepdim=True)         x_in...

[View in documentation](quant_modules.py_docs.md)

### `x_max`

Occurrences: 18

Context: ...torch.zeros(1))             self.register_buffer("x_max", torch.zeros(1))             self.register_buffe...

[View in documentation](quant_modules.py_docs.md)

### `x_min`

Occurrences: 18

Context: ...lf.per_channel:             self.register_buffer("x_min", torch.zeros(1))             self.register_buffe...

[View in documentation](quant_modules.py_docs.md)

### `y_int`

Occurrences: 17

Context: ...int = torch.min(torch.abs(x_int), -b_int)         y_int = sign * ((abs_int + b_int) ** 2 + c_int)        ...

[View in documentation](quant_modules.py_docs.md)

### `y_int_shifted`

Occurrences: 4

Context: ....set_shift(y_int)  # adjusts `self.shift`         y_int_shifted = floor_ste.apply(y_int / 2**self.shift)         ...

[View in documentation](quant_modules.py_docs.md)

### `y_sq_int`

Occurrences: 6

Context: ...y_int):         with torch.no_grad():             y_sq_int = y_int**2             var_int = torch.sum(y_sq_i...

[View in documentation](quant_modules.py_docs.md)

### `z_int`

Occurrences: 2

Context: ....z_scaling_factor = z_scaling_factor              z_int = torch.round(pre_act / pre_act_scaling_factor)  ...

[View in documentation](quant_modules.py_docs.md)

### `z_scaling_factor`

Occurrences: 9

Context: ...int`):             Quantization bitwidth.         z_scaling_factor (`torch.Tensor`):             Scaling factor of t...

[View in documentation](quant_modules.py_docs.md)

### `zero_pint`

Occurrences: 1

Context: ...         Scaling factor for quantization.         zero_pint (`torch.Tensor`):             Shift for quantizat...

[View in documentation](quant_modules.py_docs.md)

### `zero_point`

Occurrences: 13

Context: ..., upper_bound   def linear_quantize(input, scale, zero_point, inplace=False):     """     Quantize single-prec...

[View in documentation](quant_modules.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...     self.register_buffer("weight_integer", torch.zeros_like(self.weight))          self.weight_bit = weight_b...

[View in documentation](quant_modules.py_docs.md)

