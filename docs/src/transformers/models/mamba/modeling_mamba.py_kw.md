# Keywords: modeling_mamba.py

**File**: `src/transformers/models/mamba/modeling_mamba.py`
**Keywords extracted**: 182

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_mamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoTokenizer, MambaForCausalLM, MambaCache          >>> model ...

[View in documentation](modeling_mamba.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_mamba.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...es     """      last_hidden_state: Optional[torch.FloatTensor] = None     cache_params: Optional[MambaCache] = ...

[View in documentation](modeling_mamba.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...integrations.hub_kernels import lazy_load...

[View in documentation](modeling_mamba.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...t lazy_load_kernel from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_mamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 state-spaces/mamba org and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_mamba.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...)                 else:                     raise ImportError(                         "use_mambapy is set to T...

[View in documentation](modeling_mamba.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...w_conv_state: torch.Tensor, cache_position: torch.LongTensor     ) -> torch.Tensor:         # This `if` blocks...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaBlock`

Occurrences: 3

Context: ...t.shape[0]}, eps={self.variance_epsilon}"   class MambaBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaCache`

Occurrences: 19

Context: ...can_fn, mamba_inner_fn = None, None, None   class MambaCache:     """     Cache for mamba model which does not...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaCausalLMOutput`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class MambaCausalLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaConfig`

Occurrences: 3

Context: ...apy_available, ) from .configuration_mamba import MambaConfig   logger = logging.get_logger(__name__)  if is_ma...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaForCausalLM`

Occurrences: 4

Context: ...      >>> from transformers import AutoTokenizer, MambaForCausalLM, MambaCache          >>> model = MambaForCausalLM...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaMixer`

Occurrences: 4

Context: ...       self.ssm_states[layer_idx].zero_()   class MambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaModel`

Occurrences: 3

Context: ...orch.FloatTensor]] = None   @auto_docstring class MambaModel(MambaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaOutput`

Occurrences: 3

Context: ...lass for the MAMBA model outputs.     """ ) class MambaOutput(ModelOutput):     r"""     cache_params (`MambaCa...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class MambaPreTrainedModel(PreTrainedModel):     config: MambaConfig     bas...

[View in documentation](modeling_mamba.py_docs.md)

### `MambaRMSNorm`

Occurrences: 5

Context: ...e_params, cache_position, attention_mask)   class MambaRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_mamba.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modeling_mamba.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList([MambaBlock(config, layer_idx=idx) for idx in ran...

[View in documentation](modeling_mamba.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ... import ACT2FN from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_mamba.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_mamba.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MAMBA model."""  import math from dataclasses imp...

[View in documentation](modeling_mamba.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     cache_params (`MambaCache`):         The st...

[View in documentation](modeling_mamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...t None):  # ^ is python for xor             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_mamba.py_docs.md)

### `__init__`

Occurrences: 11

Context: ...and update code in `generate` accordingly     def __init__(         self,         config: PreTrainedConfig, ...

[View in documentation](modeling_mamba.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_mamba.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 1

Context: ...one.set_input_embeddings(new_embeddings)      def _update_model_kwargs_for_generation(         self, outputs: ModelOutput, model_kwargs...

[View in documentation](modeling_mamba.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ne          hidden_states = inputs_embeds         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_mamba.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...ition: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modeling_mamba.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils.import_utils import...

[View in documentation](modeling_mamba.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: MambaConfig     base_model_prefix = "backbone"     _no_split_modules = ["MambaBlock...

[View in documentation](modeling_mamba.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...mask: Optional[torch.LongTensor] = None):         batch_size, seq_len, _ = input_states.shape         dtype = ...

[View in documentation](modeling_mamba.py_docs.md)

### `cache_params`

Occurrences: 61

Context: ... class and pass it to model's forward         >>> cache_params = MambaCache(config=model.config, max_batch_size=...

[View in documentation](modeling_mamba.py_docs.md)

### `cache_position`

Occurrences: 43

Context: ...vice=model.device, dtype=model.dtype)         >>> cache_position = torch.arange(len(inputs["input_ids"][0]), devic...

[View in documentation](modeling_mamba.py_docs.md)

### `configuration_mamba`

Occurrences: 1

Context: ..._ssm_available,     is_mambapy_available, ) from .configuration_mamba import MambaConfig   logger = logging.get_logger(...

[View in documentation](modeling_mamba.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_mamba.py_docs.md)

### `contextualized_states`

Occurrences: 6

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modeling_mamba.py_docs.md)

### `conv_kernel`

Occurrences: 7

Context: ...state_size         self.conv_kernel_size = config.conv_kernel          self.conv_states: list[torch.Tensor] = [...

[View in documentation](modeling_mamba.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...f.ssm_state_size = config.state_size         self.conv_kernel_size = config.conv_kernel          self.conv_states: l...

[View in documentation](modeling_mamba.py_docs.md)

### `conv_state`

Occurrences: 16

Context: ..._ in range(config.num_hidden_layers):             conv_state: torch.Tensor = torch.zeros(                 self...

[View in documentation](modeling_mamba.py_docs.md)

### `conv_states`

Occurrences: 16

Context: ...nv_kernel_size = config.conv_kernel          self.conv_states: list[torch.Tensor] = []         self.ssm_states:...

[View in documentation](modeling_mamba.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: .... Convolution sequence transformation             conv_weights = self.conv1d.weight.view(self.conv1d.weight.size...

[View in documentation](modeling_mamba.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...om/alxndrTL/mamba.py."                 )      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_mamba.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...eight, std=std)   @dataclass @auto_docstring(     custom_intro="""     Class for the MAMBA model outputs.     ""...

[View in documentation](modeling_mamba.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...BA model."""  import math from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_mamba.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...nse. """PyTorch MAMBA model."""  import math from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_mamba.py_docs.md)

### `delta_bias`

Occurrences: 1

Context: ...C                 self.D.float(),                 delta_bias=self.dt_proj.bias.float(),                 delta_...

[View in documentation](modeling_mamba.py_docs.md)

### `delta_softplus`

Occurrences: 2

Context: ...a_bias=self.dt_proj.bias.float(),                 delta_softplus=True,             )          else:             ca...

[View in documentation](modeling_mamba.py_docs.md)

### `discrete_time_step`

Occurrences: 8

Context: ...ssm_state_size], dim=-1             )             discrete_time_step = self.dt_proj.weight @ time_step.transpose(1, 2)...

[View in documentation](modeling_mamba.py_docs.md)

### `dt_init_std`

Occurrences: 4

Context: ...A))             init.ones_(module.D)              dt_init_std = self.config.time_step_rank**-0.5 * self.config....

[View in documentation](modeling_mamba.py_docs.md)

### `dt_proj`

Occurrences: 10

Context: ...ime step projection (discretization)         self.dt_proj = nn.Linear(self.time_step_rank, self.intermediat...

[View in documentation](modeling_mamba.py_docs.md)

### `dt_softplus`

Occurrences: 1

Context: ...              time_proj_bias,                     dt_softplus=True,                 ).unsqueeze(-1)            ...

[View in documentation](modeling_mamba.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{self.weight.shape[0]}, e...

[View in documentation](modeling_mamba.py_docs.md)

### `forward`

Occurrences: 10

Context: ...>> # Prepare a cache class and pass it to model's forward         >>> cache_params = MambaCache(config=mode...

[View in documentation](modeling_mamba.py_docs.md)

### `from`

Occurrences: 18

Context: ... License. """PyTorch MAMBA model."""  import math from dataclasses import dataclass from typing import A...

[View in documentation](modeling_mamba.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... MambaCache          >>> model = MambaForCausalLM.from_pretrained("state-spaces/mamba-130m-hf")         >>> tokeniz...

[View in documentation](modeling_mamba.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ... state_dict.pop(k)                 break      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_mamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_mamba import MambaConfig   logger = logging.get_logger(__name__)  if is_mambapy_available():     from ma...

[View in documentation](modeling_mamba.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py                 # Special Scaled Initializatio...

[View in documentation](modeling_mamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...n range(config.num_hidden_layers)])          self.gradient_checkpointing = False         self.norm_f = MambaRMSNorm(config...

[View in documentation](modeling_mamba.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ... - 1,         )          self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modeling_mamba.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.ssm_state_size ...

[View in documentation](modeling_mamba.py_docs.md)

### `hidden_states`

Occurrences: 76

Context: ...  def cuda_kernels_forward(         self,         hidden_states: torch.Tensor,         cache_params: Optional[Mam...

[View in documentation](modeling_mamba.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ...ation import GenerationMixin from ...integrations.hub_kernels import lazy_load_kernel from ...modeling_layers i...

[View in documentation](modeling_mamba.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...     auto_docstring,     logging, ) from ...utils.import_utils import (     is_mamba_ssm_available,     is_mamba...

[View in documentation](modeling_mamba.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...bias         self.conv1d = nn.Conv1d(             in_channels=self.intermediate_size,             out_channels=...

[View in documentation](modeling_mamba.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ...rojection of the input hidden states         self.in_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_mamba.py_docs.md)

### `initialization`

Occurrences: 6

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mamba.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...tialize the weights."""         std = self.config.initializer_range         if isinstance(module, MambaMixer):       ...

[View in documentation](modeling_mamba.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_mamba.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...    >>> cache_position = torch.arange(len(inputs["input_ids"][0]), device=model.device)  # sequence length   ...

[View in documentation](modeling_mamba.py_docs.md)

### `input_states`

Occurrences: 4

Context: ...states      # fmt: off     def slow_forward(self, input_states, cache_params: Optional[MambaCache]=None, cache_p...

[View in documentation](modeling_mamba.py_docs.md)

### `inputs_embeds`

Occurrences: 21

Context: ...t_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modeling_mamba.py_docs.md)

### `intermediate_size`

Occurrences: 33

Context: ...tch_size         self._dtype = dtype         self.intermediate_size = config.intermediate_size         self.ssm_state...

[View in documentation](modeling_mamba.py_docs.md)

### `inv_dt`

Occurrences: 2

Context: ...thub.com/pytorch/pytorch/issues/72759             inv_dt = dt + torch.log(-torch.expm1(-dt))             i...

[View in documentation](modeling_mamba.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...>>> outputs.cache_params         ```     """      is_compileable = True      # TODO (joao): add layer_device_map a...

[View in documentation](modeling_mamba.py_docs.md)

### `is_compiling`

Occurrences: 1

Context: ...f.x_proj.weight.device.type and not torch._dynamo.is_compiling():             return self.cuda_kernels_forward(h...

[View in documentation](modeling_mamba.py_docs.md)

### `is_fast_path_available`

Occurrences: 4

Context: ...e             else (None, None)         )         is_fast_path_available = all(             (selective_state_update, selec...

[View in documentation](modeling_mamba.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ...ogging, ) from ...utils.import_utils import (     is_mamba_ssm_available,     is_mambapy_available, ) from .configuration_...

[View in documentation](modeling_mamba.py_docs.md)

### `is_mambapy_available`

Occurrences: 3

Context: ...rt_utils import (     is_mamba_ssm_available,     is_mambapy_available, ) from .configuration_mamba import MambaConfig  ...

[View in documentation](modeling_mamba.py_docs.md)

### `kaiming_uniform_`

Occurrences: 2

Context: ...y_(module.dt_proj.bias, inv_dt)              init.kaiming_uniform_(module.conv1d.weight, a=math.sqrt(5))            ...

[View in documentation](modeling_mamba.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...           bias=config.use_conv_bias,             kernel_size=config.conv_kernel,             groups=self.inter...

[View in documentation](modeling_mamba.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...e scan, and the Convolutional states     """      last_hidden_state: Optional[torch.FloatTensor] = None     cache_par...

[View in documentation](modeling_mamba.py_docs.md)

### `layer_device_map`

Occurrences: 2

Context: ...    is_compileable = True      # TODO (joao): add layer_device_map arg and update code in `generate` accordingly    ...

[View in documentation](modeling_mamba.py_docs.md)

### `layer_idx`

Occurrences: 33

Context: ..._state)      def update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_positio...

[View in documentation](modeling_mamba.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...orm = MambaRMSNorm(config.hidden_size, eps=config.layer_norm_epsilon)         self.mixer = MambaMixer(config, layer_id...

[View in documentation](modeling_mamba.py_docs.md)

### `lazy_load_kernel`

Occurrences: 4

Context: ...tionMixin from ...integrations.hub_kernels import lazy_load_kernel from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mamba.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "backbone.embeddings.weight"}      def _...

[View in documentation](modeling_mamba.py_docs.md)

### `load_hook`

Occurrences: 2

Context: ...     self._register_load_state_dict_pre_hook(self.load_hook)         self.post_init()      def load_hook(self...

[View in documentation](modeling_mamba.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_mamba.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_mamba.py_docs.md)

### `mamba_inner_fn`

Occurrences: 7

Context: ...rom mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton....

[View in documentation](modeling_mamba.py_docs.md)

### `mamba_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          mamba_outputs = self.backbone(             input_ids,          ...

[View in documentation](modeling_mamba.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...can = None  if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_f...

[View in documentation](modeling_mamba.py_docs.md)

### `mamba_ssm.ops.selective_scan_interface`

Occurrences: 1

Context: ...can = None  if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from...

[View in documentation](modeling_mamba.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update else:     selective...

[View in documentation](modeling_mamba.py_docs.md)

### `mambapy.pscan`

Occurrences: 1

Context: ...er(__name__)  if is_mambapy_available():     from mambapy.pscan import pscan else:     pscan = None  if is_mamba_...

[View in documentation](modeling_mamba.py_docs.md)

### `mark_static_address`

Occurrences: 2

Context: ...._dtype,             )              torch._dynamo.mark_static_address(conv_state)             torch._dynamo.mark_static...

[View in documentation](modeling_mamba.py_docs.md)

### `math`

Occurrences: 7

Context: ...r the License. """PyTorch MAMBA model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_mamba.py_docs.md)

### `max_batch_size`

Occurrences: 10

Context: ... required to initialize the static cache.         max_batch_size (`int`):             The maximum batch size with ...

[View in documentation](modeling_mamba.py_docs.md)

### `mixer_block`

Occurrences: 2

Context: ... () if output_hidden_states else None         for mixer_block in self.layers:             hidden_states = mixer...

[View in documentation](modeling_mamba.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...e_params` as opposed to `past_key_values`         model_inputs = {"input_ids": input_ids.contiguous()}         i...

[View in documentation](modeling_mamba.py_docs.md)

### `model_kwargs`

Occurrences: 11

Context: ...r_generation(         self, outputs: ModelOutput, model_kwargs: dict[str, Any], num_new_tokens: int = 1, **kwarg...

[View in documentation](modeling_mamba.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tions.hub_kernels import lazy_load_kernel from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mamba.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_mamba.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...ollowing Pytorch init, except scale by 1/sqrt(2 * n_layer)                 # We need to reinit p since this...

[View in documentation](modeling_mamba.py_docs.md)

### `new_conv_state`

Occurrences: 4

Context: ... update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_position: torch.LongTensor  ...

[View in documentation](modeling_mamba.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...lf.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = new_embeddings      @...

[View in documentation](modeling_mamba.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...(                 [attention_mask, attention_mask.new_ones((attention_mask.shape[0], 1))], dim=-1           ...

[View in documentation](modeling_mamba.py_docs.md)

### `new_ssm_state`

Occurrences: 2

Context: ...]      def update_ssm_state(self, layer_idx: int, new_ssm_state: torch.Tensor):         self.ssm_states[layer_idx...

[View in documentation](modeling_mamba.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...inting = True     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mamba.py_docs.md)

### `norm_f`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.norm_f = MambaRMSNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_mamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ... not None else None         for _ in range(config.num_hidden_layers):             conv_state: torch.Tensor = torch.ze...

[View in documentation](modeling_mamba.py_docs.md)

### `num_new_tokens`

Occurrences: 2

Context: ...tputs: ModelOutput, model_kwargs: dict[str, Any], num_new_tokens: int = 1, **kwargs     ) -> dict[str, Any]:      ...

[View in documentation](modeling_mamba.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...  in_channels=self.intermediate_size,             out_channels=self.intermediate_size,             bias=config.u...

[View in documentation](modeling_mamba.py_docs.md)

### `out_proj`

Occurrences: 7

Context: ...(torch.ones(self.intermediate_size))         self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_mamba.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...        use_cache: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mamba.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...Overwritten -- uses `cache_params` as opposed to `past_key_values`         model_inputs = {"input_ids": input_ids.c...

[View in documentation](modeling_mamba.py_docs.md)

### `post_init`

Occurrences: 2

Context: ..._state_dict_pre_hook(self.load_hook)         self.post_init()      def load_hook(self, state_dict, prefix, *a...

[View in documentation](modeling_mamba.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...          )          return model_kwargs      def prepare_inputs_for_generation(         self,         input_ids,         inputs_...

[View in documentation](modeling_mamba.py_docs.md)

### `projected_states`

Occurrences: 5

Context: ...       # 1. Gated MLP's linear projection         projected_states = self.in_proj(hidden_states).transpose(1, 2)    ...

[View in documentation](modeling_mamba.py_docs.md)

### `pscan`

Occurrences: 4

Context: ...e__)  if is_mambapy_available():     from mambapy.pscan import pscan else:     pscan = None  if is_mamba_...

[View in documentation](modeling_mamba.py_docs.md)

### `rescale_prenorm_residual`

Occurrences: 1

Context: ...ight, a=math.sqrt(5))              if self.config.rescale_prenorm_residual:                 # Reinitialize selected weights ...

[View in documentation](modeling_mamba.py_docs.md)

### `reset`

Occurrences: 1

Context: ...       return self.ssm_states[layer_idx]      def reset(self):         for layer_idx in range(len(self.co...

[View in documentation](modeling_mamba.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_mamba.py_docs.md)

### `return_last_state`

Occurrences: 1

Context: ...         delta_softplus=True,                     return_last_state=True,                 )                 if ssm_st...

[View in documentation](modeling_mamba.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer(text="My name is Mamba", return_tensors="pt")          >>> # Prepare a cache class and pa...

[View in documentation](modeling_mamba.py_docs.md)

### `scan_output`

Occurrences: 13

Context: ..., intermediate_size, ssm_state_size]              scan_output = (hs @ C.unsqueeze(-1)).squeeze(3).transpose(1, ...

[View in documentation](modeling_mamba.py_docs.md)

### `scan_outputs`

Occurrences: 6

Context: ...t None and cache_position[0] > 0:                 scan_outputs = selective_state_update(                     cac...

[View in documentation](modeling_mamba.py_docs.md)

### `selective_scan_fn`

Occurrences: 7

Context: ...s.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton.selective_state_upd...

[View in documentation](modeling_mamba.py_docs.md)

### `selective_scan_interface`

Occurrences: 1

Context: ... is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from...

[View in documentation](modeling_mamba.py_docs.md)

### `selective_state_update`

Occurrences: 8

Context: ..., selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update else:     selective...

[View in documentation](modeling_mamba.py_docs.md)

### `seq_len`

Occurrences: 17

Context: ...al[torch.LongTensor] = None):         batch_size, seq_len, _ = input_states.shape         dtype = input_sta...

[View in documentation](modeling_mamba.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_mamba.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = ...

[View in documentation](modeling_mamba.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_mamba.py_docs.md)

### `shift_logits`

Occurrences: 3

Context: ... # Shift so that tokens < n predict n             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modeling_mamba.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_mamba.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...urn contextualized_states      # fmt: off     def slow_forward(self, input_states, cache_params: Optional[MambaC...

[View in documentation](modeling_mamba.py_docs.md)

### `ssm_parameters`

Occurrences: 4

Context: ... initialization of time_step, B and C             ssm_parameters = self.x_proj(hidden_states.transpose(1, 2))     ...

[View in documentation](modeling_mamba.py_docs.md)

### `ssm_state`

Occurrences: 15

Context: ...     dtype=self._dtype,             )             ssm_state: torch.Tensor = torch.zeros(                 self...

[View in documentation](modeling_mamba.py_docs.md)

### `ssm_state_size`

Occurrences: 17

Context: ...iate_size = config.intermediate_size         self.ssm_state_size = config.state_size         self.conv_kernel_size...

[View in documentation](modeling_mamba.py_docs.md)

### `ssm_states`

Occurrences: 10

Context: ...conv_states: list[torch.Tensor] = []         self.ssm_states: list[torch.Tensor] = []         device = torch.d...

[View in documentation](modeling_mamba.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...        self.post_init()      def load_hook(self, state_dict, prefix, *args):         for k in state_dict:    ...

[View in documentation](modeling_mamba.py_docs.md)

### `state_input_ids`

Occurrences: 2

Context: ...        `input_ids` provided as if the model add `state_input_ids + input_ids` as context).         use_cache (`boo...

[View in documentation](modeling_mamba.py_docs.md)

### `state_size`

Occurrences: 2

Context: ...mediate_size         self.ssm_state_size = config.state_size         self.conv_kernel_size = config.conv_kerne...

[View in documentation](modeling_mamba.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..._split_modules = ["MambaBlock", "MambaMixer"]     supports_gradient_checkpointing = True     _is_stateful = True      @torch.no_gra...

[View in documentation](modeling_mamba.py_docs.md)

### `time_proj_bias`

Occurrences: 3

Context: ...rm the recurrence y ← SSM(A, B, C)(x)             time_proj_bias = self.dt_proj.bias.float() if hasattr(self.dt_pr...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step`

Occurrences: 5

Context: ...           # 3.a. input varying initialization of time_step, B and C             ssm_parameters = self.x_proj...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step_floor`

Occurrences: 1

Context: ...ime_step_min)             ).clamp(min=self.config.time_step_floor)             # # Inverse of softplus: https://git...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step_init_scheme`

Occurrences: 2

Context: ...config.time_step_scale             if self.config.time_step_init_scheme == "constant":                 init.constant_(mod...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step_max`

Occurrences: 1

Context: ...ate_size)                 * (math.log(self.config.time_step_max) - math.log(self.config.time_step_min))          ...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step_min`

Occurrences: 2

Context: ...self.config.time_step_max) - math.log(self.config.time_step_min))                 + math.log(self.config.time_ste...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step_rank`

Occurrences: 8

Context: ...iate_size = config.intermediate_size         self.time_step_rank = int(config.time_step_rank)         self.layer_i...

[View in documentation](modeling_mamba.py_docs.md)

### `time_step_scale`

Occurrences: 1

Context: ... = self.config.time_step_rank**-0.5 * self.config.time_step_scale             if self.config.time_step_init_scheme ...

[View in documentation](modeling_mamba.py_docs.md)

### `torch`

Occurrences: 83

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_mamba.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_mamba.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from transformers import AutoTokenizer, MambaForCausalLM, MambaCach...

[View in documentation](modeling_mamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_mamba.py_docs.md)

### `update_conv_state`

Occurrences: 4

Context: ...       self.ssm_states.append(ssm_state)      def update_conv_state(         self, layer_idx: int, new_conv_state: to...

[View in documentation](modeling_mamba.py_docs.md)

### `update_ssm_state`

Occurrences: 2

Context: ...      return self.conv_states[layer_idx]      def update_ssm_state(self, layer_idx: int, new_ssm_state: torch.Tensor...

[View in documentation](modeling_mamba.py_docs.md)

### `use_bias`

Occurrences: 5

Context: ...den_size, self.intermediate_size * 2, bias=config.use_bias)         # selective projection used to make dt, ...

[View in documentation](modeling_mamba.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...rams=cache_params, cache_position=cache_position, use_cache=True)         >>> outputs.cache_params         ``...

[View in documentation](modeling_mamba.py_docs.md)

### `use_conv_bias`

Occurrences: 5

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.use_conv_bias         self.conv1d = nn.C...

[View in documentation](modeling_mamba.py_docs.md)

### `use_mambapy`

Occurrences: 6

Context: ...elf.act = ACT2FN[config.hidden_act]          self.use_mambapy = config.use_mambapy          # projection of the...

[View in documentation](modeling_mamba.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_mamba.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_mamba.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_mamba.py_docs.md)

### `warn_slow_implementation`

Occurrences: 2

Context: ...    self.use_bias = config.use_bias          self.warn_slow_implementation()      def warn_slow_implementation(self):       ...

[View in documentation](modeling_mamba.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...s_mambapy_available():                     logger.warning_once(                         "The fast path is not av...

[View in documentation](modeling_mamba.py_docs.md)

### `x_proj`

Occurrences: 5

Context: ... to make dt, B and C input dependent         self.x_proj = nn.Linear(self.intermediate_size, self.time_ste...

[View in documentation](modeling_mamba.py_docs.md)

