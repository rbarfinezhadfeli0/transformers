# Keywords: modeling_falcon_mamba.py

**File**: `src/transformers/models/falcon_mamba/modeling_falcon_mamba.py`
**Keywords extracted**: 195

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoTokenizer, FalconMambaForCausalLM, FalconMambaCache        ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMamba`

Occurrences: 5

Context: ...          >>> inputs = tokenizer(text="My name is FalconMamba", return_tensors="pt")          >>> # Prepare a c...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaBlock`

Occurrences: 3

Context: ...t.shape[0]}, eps={self.variance_epsilon}"   class FalconMambaBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaCache`

Occurrences: 19

Context: ...e   logger = logging.get_logger(__name__)   class FalconMambaCache:     """     Cache for falcon_mamba model which d...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaCausalLMOutput`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class FalconMambaCausalLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaConfig`

Occurrences: 3

Context: ...ilable, ) from .configuration_falcon_mamba import FalconMambaConfig   if is_mambapy_available():     from mambapy.psc...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaForCausalLM`

Occurrences: 4

Context: ...      >>> from transformers import AutoTokenizer, FalconMambaForCausalLM, FalconMambaCache          >>> model = FalconMamb...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaMixer`

Occurrences: 4

Context: ...     return hidden_states.to(input_dtype)   class FalconMambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaModel`

Occurrences: 3

Context: ...orch.FloatTensor]] = None   @auto_docstring class FalconMambaModel(FalconMambaPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaOutput`

Occurrences: 3

Context: ...r the FALCON_MAMBA model outputs.     """ ) class FalconMambaOutput(ModelOutput):     r"""     cache_params (`FalconM...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class FalconMambaPreTrainedModel(PreTrainedModel):     config: FalconMambaConfig  ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FalconMambaRMSNorm`

Occurrences: 5

Context: ...e_params, cache_position, attention_mask)   class FalconMambaRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...es     """      last_hidden_state: Optional[torch.FloatTensor] = None     cache_params: Optional[FalconMambaCac...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...integrations.hub_kernels import lazy_load...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...t lazy_load_kernel from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...Albert Gu, Technological Innovation Institute and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...)                 else:                     raise ImportError(                         "use_mambapy is set to T...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...w_conv_state: torch.Tensor, cache_position: torch.LongTensor     ) -> torch.Tensor:         # This `if` blocks...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ...utils.import_uti...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList(             [FalconMambaBlock(config, layer_idx=...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ... import ACT2FN from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     cache_params (`FalconMambaCache`):         ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...t None):  # ^ is python for xor             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `__init__`

Occurrences: 11

Context: ...and update code in `generate` accordingly     def __init__(         self,         config: PreTrainedConfig, ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 1

Context: ...one.set_input_embeddings(new_embeddings)      def _update_model_kwargs_for_generation(         self, outputs: ModelOutput, model_kwargs...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ne          hidden_states = inputs_embeds         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...ition: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ...utils.import_utils import (     ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `b_c_dt_rms_eps`

Occurrences: 1

Context: ...       dt_rms_weight=self.dt_rms,                 b_c_dt_rms_eps=self.rms_eps,             )          else:       ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `b_c_rms`

Occurrences: 3

Context: ...s here         self.register_buffer(             "b_c_rms", torch.nn.Parameter(torch.ones(self.ssm_state_si...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `b_rms_weight`

Occurrences: 1

Context: ...             delta_softplus=True,                 b_rms_weight=self.b_c_rms,                 c_rms_weight=self.b...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: FalconMambaConfig     base_model_prefix = "backbone"     _no_split_modules = ["FalconMamb...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...Optional[torch.LongTensor] = None,     ):         batch_size, seq_len, _ = input_states.shape         dtype = ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `c_rms_weight`

Occurrences: 1

Context: ...       b_rms_weight=self.b_c_rms,                 c_rms_weight=self.b_c_rms,                 dt_rms_weight=self....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `cache_params`

Occurrences: 61

Context: ... class and pass it to model's forward         >>> cache_params = FalconMambaCache(config=model.config, max_batch...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `cache_position`

Occurrences: 44

Context: ...vice=model.device, dtype=model.dtype)         >>> cache_position = torch.arange(len(inputs["input_ids"][0]), devic...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `configuration_falcon_mamba`

Occurrences: 1

Context: ..._ssm_available,     is_mambapy_available, ) from .configuration_falcon_mamba import FalconMambaConfig   if is_mambapy_availabl...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `contextualized_states`

Occurrences: 6

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see FalconMamba...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `conv_kernel`

Occurrences: 7

Context: ...state_size         self.conv_kernel_size = config.conv_kernel          self.conv_states: list[torch.Tensor] = [...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...f.ssm_state_size = config.state_size         self.conv_kernel_size = config.conv_kernel          self.conv_states: l...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `conv_state`

Occurrences: 16

Context: ..._ in range(config.num_hidden_layers):             conv_state: torch.Tensor = torch.zeros(                 self...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `conv_states`

Occurrences: 16

Context: ...nv_kernel_size = config.conv_kernel          self.conv_states: list[torch.Tensor] = []         self.ssm_states:...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: .... Convolution sequence transformation             conv_weights = self.conv1d.weight.view(self.conv1d.weight.size...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...om/alxndrTL/mamba.py."                 )      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...eight, std=std)   @dataclass @auto_docstring(     custom_intro="""     Class for the FALCON_MAMBA model outputs....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...the License.  import math from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... limitations under the License.  import math from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `delta_bias`

Occurrences: 1

Context: ...C                 self.D.float(),                 delta_bias=self.dt_proj.bias.float(),                 delta_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `delta_softplus`

Occurrences: 2

Context: ...a_bias=self.dt_proj.bias.float(),                 delta_softplus=True,                 b_rms_weight=self.b_c_rms, ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `discrete_time_step`

Occurrences: 9

Context: ...nfig, "_pre_quantization_dtype"):                 discrete_time_step = (self.dt_proj(time_step) - self.dt_proj.bias).t...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dt_init_std`

Occurrences: 4

Context: ...A))             init.ones_(module.D)              dt_init_std = self.config.time_step_rank**-0.5 * self.config....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dt_proj`

Occurrences: 12

Context: ...ime step projection (discretization)         self.dt_proj = nn.Linear(self.time_step_rank, self.intermediat...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dt_rms`

Occurrences: 2

Context: ...     )         self.register_buffer(             "dt_rms", torch.nn.Parameter(torch.ones(self.intermediate...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dt_rms_weight`

Occurrences: 1

Context: ...       c_rms_weight=self.b_c_rms,                 dt_rms_weight=self.dt_rms,                 b_c_dt_rms_eps=self....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `dt_softplus`

Occurrences: 1

Context: ...              time_proj_bias,                     dt_softplus=True,                 ).unsqueeze(-1)            ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ..._epsilon=self.variance_epsilon         )      def extra_repr(self):         return f"{self.weight.shape[0]}, e...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `falcon_mamba`

Occurrences: 3

Context: ...omatically generated from src/transformers/models/falcon_mamba/modular_falcon_mamba.py. #               Do NOT e...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `falcon_mamba_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          falcon_mamba_outputs = self.backbone(             input_ids,          ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `forward`

Occurrences: 10

Context: ...>> # Prepare a cache class and pass it to model's forward         >>> cache_params = FalconMambaCache(confi...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `from`

Occurrences: 21

Context: ...#           This file was automatically generated from src/transformers/models/falcon_mamba/modular_falc...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...Cache          >>> model = FalconMambaForCausalLM.from_pretrained("tiiuae/falcon-mamba-7b")         >>> tokenizer =...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ba_inner_fn = None, None, None   logger = logging.get_logger(__name__)   class FalconMambaCache:     """     C...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py                 # Special Scaled Initializatio...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...onfig.num_hidden_layers)]         )          self.gradient_checkpointing = False         self.norm_f = FalconMambaRMSNorm(...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ... - 1,         )          self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.ssm_state_size ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `hidden_states`

Occurrences: 80

Context: ...f.ssm_states[layer_idx].zero_()   def rms_forward(hidden_states, variance_epsilon=1e-6):     """     Calculates s...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ...ation import GenerationMixin from ...integrations.hub_kernels import lazy_load_kernel from ...modeling_layers i...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...odelOutput, auto_docstring, logging from ...utils.import_utils import (     is_mamba_ssm_available,     is_mamba...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...bias         self.conv1d = nn.Conv1d(             in_channels=self.intermediate_size,             out_channels=...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ...rojection of the input hidden states         self.in_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `initialization`

Occurrences: 6

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...tialize the weights."""         std = self.config.initializer_range         if isinstance(module, FalconMambaMixer): ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...add in the square root scaling factor     """     input_dtype = hidden_states.dtype     hidden_states = hidden_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...    >>> cache_position = torch.arange(len(inputs["input_ids"][0]), device=model.device)  # sequence length   ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `input_states`

Occurrences: 4

Context: ...    # fmt: off     def slow_forward(self,         input_states,         cache_params: Optional[FalconMambaCache]...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `inputs_embeds`

Occurrences: 21

Context: ...t_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `intermediate_size`

Occurrences: 34

Context: ...tch_size         self._dtype = dtype         self.intermediate_size = config.intermediate_size         self.ssm_state...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `inv_dt`

Occurrences: 2

Context: ...thub.com/pytorch/pytorch/issues/72759             inv_dt = dt + torch.log(-torch.expm1(-dt))             i...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...>>> outputs.cache_params         ```     """      is_compileable = True      # TODO (joao): add layer_device_map a...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `is_compiling`

Occurrences: 1

Context: ...f.x_proj.weight.device.type and not torch._dynamo.is_compiling():             return self.cuda_kernels_forward(h...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `is_fast_path_available`

Occurrences: 4

Context: ...e             else (None, None)         )         is_fast_path_available = all(             (selective_state_update, selec...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ..., logging from ...utils.import_utils import (     is_mamba_ssm_available,     is_mambapy_available, ) from .configuration_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `is_mambapy_available`

Occurrences: 3

Context: ...rt_utils import (     is_mamba_ssm_available,     is_mambapy_available, ) from .configuration_falcon_mamba import Falcon...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `kaiming_uniform_`

Occurrences: 2

Context: ...y_(module.dt_proj.bias, inv_dt)              init.kaiming_uniform_(module.conv1d.weight, a=math.sqrt(5))            ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...           bias=config.use_conv_bias,             kernel_size=config.conv_kernel,             groups=self.inter...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...e scan, and the Convolutional states     """      last_hidden_state: Optional[torch.FloatTensor] = None     cache_par...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `layer_device_map`

Occurrences: 2

Context: ...    is_compileable = True      # TODO (joao): add layer_device_map arg and update code in `generate` accordingly    ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `layer_idx`

Occurrences: 33

Context: ..._state)      def update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_positio...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...FalconMambaRMSNorm(config.hidden_size, eps=config.layer_norm_epsilon)         self.mixer = FalconMambaMixer(config, la...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `lazy_load_kernel`

Occurrences: 4

Context: ...tionMixin from ...integrations.hub_kernels import lazy_load_kernel from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "backbone.embeddings.weight"}      def _...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mamba_inner_fn`

Occurrences: 7

Context: ...e_update      from ...kernels.falcon_mamba import mamba_inner_fn else:     selective_state_update, selective_scan_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...can = None  if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import selective_sca...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mamba_ssm.ops.selective_scan_interface`

Occurrences: 1

Context: ...can = None  if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import selective_scan_fn     from mamba_ssm.ops.t...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ..._scan_interface import selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update      from ...kernel...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mambapy.pscan`

Occurrences: 1

Context: ...MambaConfig   if is_mambapy_available():     from mambapy.pscan import pscan else:     pscan = None  if is_mamba_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mark_static_address`

Occurrences: 2

Context: ...._dtype,             )              torch._dynamo.mark_static_address(conv_state)             torch._dynamo.mark_static...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `math`

Occurrences: 7

Context: ...ions and # limitations under the License.  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `max_batch_size`

Occurrences: 10

Context: ... required to initialize the static cache.         max_batch_size (`int`):             The maximum batch size with ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mixer_block`

Occurrences: 2

Context: ... () if output_hidden_states else None         for mixer_block in self.layers:             hidden_states = mixer...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `mixer_rms_eps`

Occurrences: 1

Context: ...ent=False         )         self.rms_eps = config.mixer_rms_eps      def warn_slow_implementation(self):         ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...e_params` as opposed to `past_key_values`         model_inputs = {"input_ids": input_ids.contiguous()}         i...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `model_kwargs`

Occurrences: 11

Context: ...r_generation(         self, outputs: ModelOutput, model_kwargs: dict[str, Any], num_new_tokens: int = 1, **kwarg...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tions.hub_kernels import lazy_load_kernel from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `modular_falcon_mamba`

Occurrences: 2

Context: ...nerated from src/transformers/models/falcon_mamba/modular_falcon_mamba.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...ollowing Pytorch init, except scale by 1/sqrt(2 * n_layer)                 # We need to reinit p since this...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `new_conv_state`

Occurrences: 4

Context: ... update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_position: torch.LongTensor  ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...lf.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = new_embeddings      @...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...(                 [attention_mask, attention_mask.new_ones((attention_mask.shape[0], 1))], dim=-1           ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `new_ssm_state`

Occurrences: 2

Context: ...]      def update_ssm_state(self, layer_idx: int, new_ssm_state: torch.Tensor):         self.ssm_states[layer_idx...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...inting = True     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `norm_f`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.norm_f = FalconMambaRMSNorm(config.hidden_size, eps=conf...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ... not None else None         for _ in range(config.num_hidden_layers):             conv_state: torch.Tensor = torch.ze...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `num_new_tokens`

Occurrences: 2

Context: ...tputs: ModelOutput, model_kwargs: dict[str, Any], num_new_tokens: int = 1, **kwargs     ) -> dict[str, Any]:      ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...  in_channels=self.intermediate_size,             out_channels=self.intermediate_size,             bias=config.u...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `out_proj`

Occurrences: 7

Context: ...(torch.ones(self.intermediate_size))         self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...        use_cache: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...Overwritten -- uses `cache_params` as opposed to `past_key_values`         model_inputs = {"input_ids": input_ids.c...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...          )          return model_kwargs      def prepare_inputs_for_generation(         self,         input_ids,         inputs_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `projected_states`

Occurrences: 5

Context: ...       # 1. Gated MLP's linear projection         projected_states = self.in_proj(hidden_states).transpose(1, 2)    ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `pscan`

Occurrences: 4

Context: ...fig   if is_mambapy_available():     from mambapy.pscan import pscan else:     pscan = None  if is_mamba_...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...we need to create these weights here         self.register_buffer(             "b_c_rms", torch.nn.Parameter(torch....

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...rch.nn.Parameter(torch.ones(self.ssm_state_size), requires_grad=False), persistent=False         )         self.r...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `rescale_prenorm_residual`

Occurrences: 1

Context: ...ight, a=math.sqrt(5))              if self.config.rescale_prenorm_residual:                 # Reinitialize selected weights ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `reset`

Occurrences: 1

Context: ...       return self.ssm_states[layer_idx]      def reset(self):         for layer_idx in range(len(self.co...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `return_last_state`

Occurrences: 1

Context: ...         delta_softplus=True,                     return_last_state=True,                 )                 if ssm_st...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...inputs = tokenizer(text="My name is FalconMamba", return_tensors="pt")          >>> # Prepare a cache class and pa...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `rms_eps`

Occurrences: 8

Context: ...d=False), persistent=False         )         self.rms_eps = config.mixer_rms_eps      def warn_slow_impleme...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `rms_forward`

Occurrences: 8

Context: ...         self.ssm_states[layer_idx].zero_()   def rms_forward(hidden_states, variance_epsilon=1e-6):     """   ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `scan_output`

Occurrences: 13

Context: ...n, intermediate_size, ssm_state_size]             scan_output = (hs @ C.unsqueeze(-1)).squeeze(3).transpose(1, ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `scan_outputs`

Occurrences: 6

Context: ...t None and cache_position[0] > 0:                 scan_outputs = selective_state_update(                     cac...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `selective_scan_fn`

Occurrences: 7

Context: ...rom mamba_ssm.ops.selective_scan_interface import selective_scan_fn     from mamba_ssm.ops.triton.selective_state_upd...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `selective_scan_interface`

Occurrences: 1

Context: ... is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import selective_scan_fn     from mamba_ssm.ops.t...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `selective_state_update`

Occurrences: 8

Context: ...t selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update      from ...kernel...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `seq_len`

Occurrences: 17

Context: ...ch.LongTensor] = None,     ):         batch_size, seq_len, _ = input_states.shape         dtype = input_sta...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `shift_logits`

Occurrences: 3

Context: ... # Shift so that tokens < n predict n             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...urn contextualized_states      # fmt: off     def slow_forward(self,         input_states,         cache_params:...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ssm_parameters`

Occurrences: 4

Context: ... initialization of time_step, B and C             ssm_parameters = self.x_proj(hidden_states.transpose(1, 2))     ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ssm_state`

Occurrences: 15

Context: ...     dtype=self._dtype,             )             ssm_state: torch.Tensor = torch.zeros(                 self...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ssm_state_size`

Occurrences: 18

Context: ...iate_size = config.intermediate_size         self.ssm_state_size = config.state_size         self.conv_kernel_size...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `ssm_states`

Occurrences: 9

Context: ...conv_states: list[torch.Tensor] = []         self.ssm_states: list[torch.Tensor] = []         device = torch.d...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `state_input_ids`

Occurrences: 2

Context: ...        `input_ids` provided as if the model add `state_input_ids + input_ids` as context).         use_cache (`boo...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `state_size`

Occurrences: 2

Context: ...mediate_size         self.ssm_state_size = config.state_size         self.conv_kernel_size = config.conv_kerne...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...es = ["FalconMambaBlock", "FalconMambaMixer"]     supports_gradient_checkpointing = True     _is_stateful = True      @torch.no_gra...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_proj_bias`

Occurrences: 3

Context: ...rm the recurrence y ← SSM(A, B, C)(x)             time_proj_bias = self.dt_proj.bias.float() if hasattr(self.dt_pr...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step`

Occurrences: 10

Context: ...           # 3.a. input varying initialization of time_step, B and C             ssm_parameters = self.x_proj...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step_floor`

Occurrences: 1

Context: ...ime_step_min)             ).clamp(min=self.config.time_step_floor)             # # Inverse of softplus: https://git...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step_init_scheme`

Occurrences: 2

Context: ...config.time_step_scale             if self.config.time_step_init_scheme == "constant":                 init.constant_(mod...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step_max`

Occurrences: 1

Context: ...ate_size)                 * (math.log(self.config.time_step_max) - math.log(self.config.time_step_min))          ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step_min`

Occurrences: 2

Context: ...self.config.time_step_max) - math.log(self.config.time_step_min))                 + math.log(self.config.time_ste...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step_rank`

Occurrences: 8

Context: ...iate_size = config.intermediate_size         self.time_step_rank = int(config.time_step_rank)         self.layer_i...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `time_step_scale`

Occurrences: 1

Context: ... = self.config.time_step_rank**-0.5 * self.config.time_step_scale             if self.config.time_step_init_scheme ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `torch`

Occurrences: 88

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/falcon_mamba/modular_falcon_mamba.py. #   ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `update_conv_state`

Occurrences: 4

Context: ...       self.ssm_states.append(ssm_state)      def update_conv_state(         self, layer_idx: int, new_conv_state: to...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `update_ssm_state`

Occurrences: 3

Context: ...      return self.conv_states[layer_idx]      def update_ssm_state(self, layer_idx: int, new_ssm_state: torch.Tensor...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `use_bias`

Occurrences: 5

Context: ...den_size, self.intermediate_size * 2, bias=config.use_bias)         # selective projection used to make dt, ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...rams=cache_params, cache_position=cache_position, use_cache=True)         >>> outputs.cache_params         ``...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `use_conv_bias`

Occurrences: 5

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.use_conv_bias         self.conv1d = nn.C...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `use_falcon_mambapy`

Occurrences: 4

Context: ...elf.act = ACT2FN[config.hidden_act]          self.use_falcon_mambapy = config.use_falcon_mambapy          # projection...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `use_mambapy`

Occurrences: 2

Context: ...      raise ImportError(                         "use_mambapy is set to True but the mambapy package is not ins...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `variance_epsilon`

Occurrences: 13

Context: ...yer_idx].zero_()   def rms_forward(hidden_states, variance_epsilon=1e-6):     """     Calculates simple RMSNorm with...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `warn_slow_implementation`

Occurrences: 2

Context: ...    self.use_bias = config.use_bias          self.warn_slow_implementation()         # Triton expects to pass RMS weights ev...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...s_mambapy_available():                     logger.warning_once(                         "The fast path is not av...

[View in documentation](modeling_falcon_mamba.py_docs.md)

### `x_proj`

Occurrences: 5

Context: ... to make dt, B and C input dependent         self.x_proj = nn.Linear(self.intermediate_size, self.time_ste...

[View in documentation](modeling_falcon_mamba.py_docs.md)

