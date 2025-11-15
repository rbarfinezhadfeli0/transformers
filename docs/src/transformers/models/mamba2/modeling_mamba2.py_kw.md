# Keywords: modeling_mamba2.py

**File**: `src/transformers/models/mamba2/modeling_mamba2.py`
**Keywords extracted**: 189

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...generation import GenerationMixin from .....

[View in documentation](modeling_mamba2.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...es     """      last_hidden_state: Optional[torch.FloatTensor] = None     cache_params: Optional[Mamba2Cache] =...

[View in documentation](modeling_mamba2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...tivations import ACT2FN from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mamba2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_mamba2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2024 state-spaces/mamba2 org and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_mamba2.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2Block`

Occurrences: 3

Context: ...lf.weight * hidden_states.to(input_dtype)   class Mamba2Block(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2Cache`

Occurrences: 16

Context: ...one]).to(dtype)      return hidden_states   class Mamba2Cache:     """     Arguments:         config: Mamba2Con...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2CausalLMOutput`

Occurrences: 3

Context: ...amba.MambaCausalLMOutput with Mamba->Mamba2 class Mamba2CausalLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2Config`

Occurrences: 5

Context: ...2_ssm_available from .configuration_mamba2 import Mamba2Config   logger = logging.get_logger(__name__)   if is_m...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2ForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class Mamba2ForCausalLM(Mamba2PreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2Mixer`

Occurrences: 3

Context: ...lf.weight * hidden_states.to(input_dtype)   class Mamba2Mixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2Model`

Occurrences: 3

Context: ...orch.FloatTensor]] = None   @auto_docstring class Mamba2Model(Mamba2PreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2Output`

Occurrences: 3

Context: ...ambaOutput with MAMBA->MAMBA2,Mamba->Mamba2 class Mamba2Output(ModelOutput):     r"""     cache_params (`Mamba2C...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2PreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class Mamba2PreTrainedModel(PreTrainedModel):     config: Mamba2Config     ba...

[View in documentation](modeling_mamba2.py_docs.md)

### `Mamba2RMSNorm`

Occurrences: 5

Context: ...e_params, cache_position, attention_mask)   class Mamba2RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_mamba2.py_docs.md)

### `MambaOutput`

Occurrences: 1

Context: ...ied from transformers.models.mamba.modeling_mamba.MambaOutput with MAMBA->MAMBA2,Mamba->Mamba2 class Mamba2Outp...

[View in documentation](modeling_mamba2.py_docs.md)

### `MambaRMSNormGated`

Occurrences: 3

Context: ...s.zero_()         self.ssm_states.zero_()   class MambaRMSNormGated(torch.nn.Module):     def __init__(self, hidden_s...

[View in documentation](modeling_mamba2.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modeling_mamba2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList([Mamba2Block(config, layer_idx=idx) for idx in ra...

[View in documentation](modeling_mamba2.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_mamba2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_mamba2.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modeling_mamba2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MAMBA2 model."""  import math from dataclasses im...

[View in documentation](modeling_mamba2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     cache_params (`Mamba2Cache`):         The s...

[View in documentation](modeling_mamba2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...t None):  # ^ is python for xor             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_mamba2.py_docs.md)

### `__init__`

Occurrences: 13

Context: ...te_size]` that holds ssm states.     """      def __init__(         self, config: Mamba2Config, batch_size: ...

[View in documentation](modeling_mamba2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_mamba2.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ne          hidden_states = inputs_embeds         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_mamba2.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 5

Context: ...~mask, -torch.inf)     return tensor_segsum   def apply_mask_to_padding_states(hidden_states, attention_mask):     """     Tunes...

[View in documentation](modeling_mamba2.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...  def apply_mask_to_padding_states(hidden_states, attention_mask):     """     Tunes out the hidden states for pad...

[View in documentation](modeling_mamba2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils.import_utils import...

[View in documentation](modeling_mamba2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: Mamba2Config     base_model_prefix = "backbone"     _no_split_modules = ["Mamba2Bloc...

[View in documentation](modeling_mamba2.py_docs.md)

### `batch_size`

Occurrences: 37

Context: ...  Arguments:         config: Mamba2Config         batch_size: int         dtype: torch.dtype         device: t...

[View in documentation](modeling_mamba2.py_docs.md)

### `cache_device`

Occurrences: 3

Context: ...rding the cache is on the same device             cache_device = cache_params.ssm_states.device              # N...

[View in documentation](modeling_mamba2.py_docs.md)

### `cache_init`

Occurrences: 5

Context: ...lf, layer_idx: int, new_conv_state: torch.Tensor, cache_init: bool = False     ) -> torch.Tensor:         if c...

[View in documentation](modeling_mamba2.py_docs.md)

### `cache_params`

Occurrences: 65

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[Mamba2Cache] = None,         cache_posi...

[View in documentation](modeling_mamba2.py_docs.md)

### `cache_position`

Occurrences: 36

Context: ...che_params: Optional[Mamba2Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_mamba2.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ..., None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modeling_mamba2.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 5

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modeling_mamba2.py_docs.md)

### `chunk_size`

Occurrences: 30

Context: ...  def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     Padding input_tensor with `pad_size...

[View in documentation](modeling_mamba2.py_docs.md)

### `config.`

Occurrences: 62

Context: ...elf.dtype = dtype         self.conv_kernel_size = config.conv_kernel         self.n_groups = config.n_group...

[View in documentation](modeling_mamba2.py_docs.md)

### `contextualized_states`

Occurrences: 3

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modeling_mamba2.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...ime_step_max = config.time_step_max          self.conv_dim = self.intermediate_size + 2 * self.n_groups * se...

[View in documentation](modeling_mamba2.py_docs.md)

### `conv_kernel`

Occurrences: 7

Context: ...pe = dtype         self.conv_kernel_size = config.conv_kernel         self.n_groups = config.n_groups         s...

[View in documentation](modeling_mamba2.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...t `dtype` used to initializing the cache.         conv_kernel_size: (`int`):             Model's convolution kernel ...

[View in documentation](modeling_mamba2.py_docs.md)

### `conv_states`

Occurrences: 20

Context: ...sed on (expand * hidden_dim) from config.         conv_states: (`torch.Tensor`):             A tensor of shape ...

[View in documentation](modeling_mamba2.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...m/Dao-AILab/causal-conv1d"             )      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_mamba2.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...eight, std=std)   @dataclass @auto_docstring(     custom_intro="""     Class for the MAMBA2 model outputs.     "...

[View in documentation](modeling_mamba2.py_docs.md)

### `d_mlp`

Occurrences: 8

Context: ...ize = self.n_groups * self.ssm_state_size         d_mlp = (             projected_states.shape[-1]       ...

[View in documentation](modeling_mamba2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...A2 model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_mamba2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...se. """PyTorch MAMBA2 model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_mamba2.py_docs.md)

### `decay_chunk`

Occurrences: 4

Context: ...cat([previous_states, states], dim=1)             decay_chunk = torch.exp(segment_sum(nn.functional.pad(A_cumsu...

[View in documentation](modeling_mamba2.py_docs.md)

### `decay_states`

Occurrences: 2

Context: ...tion of off-diagonal blocks; B terms)             decay_states = torch.exp(A_cumsum[:, :, :, -1:] - A_cumsum)   ...

[View in documentation](modeling_mamba2.py_docs.md)

### `dt_bias`

Occurrences: 14

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_heads))       ...

[View in documentation](modeling_mamba2.py_docs.md)

### `dt_limit`

Occurrences: 1

Context: ...elf.time_step_limit == (0.0, float("inf")) else {"dt_limit": self.time_step_limit}              # 2-4. Fused...

[View in documentation](modeling_mamba2.py_docs.md)

### `dt_limit_kwargs`

Occurrences: 3

Context: ...s) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_step_limit == (0.0, float("inf"...

[View in documentation](modeling_mamba2.py_docs.md)

### `dt_softplus`

Occurrences: 2

Context: ...                 dt_bias=dt_bias,                 dt_softplus=True,             )             hidden_states = h...

[View in documentation](modeling_mamba2.py_docs.md)

### `forward`

Occurrences: 9

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states, gate=None):         input_dt...

[View in documentation](modeling_mamba2.py_docs.md)

### `from`

Occurrences: 20

Context: ...License. """PyTorch MAMBA2 model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_mamba2.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ... state_dict.pop(k)                 break      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_mamba2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_mamba2 import Mamba2Config   logger = logging.get_logger(__name__)   if is_mamba_2_ssm_available():     fr...

[View in documentation](modeling_mamba2.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py                 # Special Scaled Initializatio...

[View in documentation](modeling_mamba2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...n range(config.num_hidden_layers)])          self.gradient_checkpointing = False         self.norm_f = Mamba2RMSNorm(confi...

[View in documentation](modeling_mamba2.py_docs.md)

### `groups_time_state_size`

Occurrences: 5

Context: ...ch_size, seq_len, _ = hidden_states.shape         groups_time_state_size = self.n_groups * self.ssm_state_size         d_m...

[View in documentation](modeling_mamba2.py_docs.md)

### `head_dim`

Occurrences: 35

Context: ... [bsz, seq_len multiple of chunk_size, num_heads, head_dim or state_size] -> [bsz, -1, chunk_size, num_heads...

[View in documentation](modeling_mamba2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...ig.use_conv_bias         self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modeling_mamba2.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...     Model's intermediate_size based on (expand * hidden_dim) from config.         conv_states: (`torch.Tensor...

[View in documentation](modeling_mamba2.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...lf.intermediate_size = int(config.expand * config.hidden_size)          self.conv_states = torch.zeros(        ...

[View in documentation](modeling_mamba2.py_docs.md)

### `hidden_states`

Occurrences: 87

Context: ... tensor_segsum   def apply_mask_to_padding_states(hidden_states, attention_mask):     """     Tunes out the hidde...

[View in documentation](modeling_mamba2.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 2

Context: ..._groups, C.shape[1] // self.n_groups)             hidden_states_reshaped = hidden_states.view(batch_size, self.num_heads, ...

[View in documentation](modeling_mamba2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...     auto_docstring,     logging, ) from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm...

[View in documentation](modeling_mamba2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...size         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modeling_mamba2.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...ize + self.conv_dim + self.num_heads         self.in_proj = nn.Linear(             self.hidden_size,       ...

[View in documentation](modeling_mamba2.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modeling_mamba2.py_docs.md)

### `initialization`

Occurrences: 5

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mamba2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...tialize the weights."""         std = self.config.initializer_range         if isinstance(module, Mamba2Mixer):      ...

[View in documentation](modeling_mamba2.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ... forward(self, hidden_states, gate=None):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_mamba2.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ...p. Can be used in a forward method with the next `input_ids` to         avoid providing the old `input_ids`. ...

[View in documentation](modeling_mamba2.py_docs.md)

### `input_tensor`

Occurrences: 25

Context: ... segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Paddin...

[View in documentation](modeling_mamba2.py_docs.md)

### `inputs_embeds`

Occurrences: 21

Context: ...t_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modeling_mamba2.py_docs.md)

### `intermediate_size`

Occurrences: 21

Context: ...heads used in the linear attention / SSM.         intermediate_size: (`int`):             Model's intermediate_size b...

[View in documentation](modeling_mamba2.py_docs.md)

### `inv_dt`

Occurrences: 3

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modeling_mamba2.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...     logging, ) from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm_available from .configuration_mam...

[View in documentation](modeling_mamba2.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ...sal_conv1d_update, causal_conv1d_fn = None, None  is_fast_path_available = all(     (         selective_state_update,     ...

[View in documentation](modeling_mamba2.py_docs.md)

### `kaiming_uniform_`

Occurrences: 2

Context: ...t.copy_(module.dt_bias, inv_dt)              init.kaiming_uniform_(module.conv1d.weight, a=math.sqrt(5))            ...

[View in documentation](modeling_mamba2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...           bias=config.use_conv_bias,             kernel_size=config.conv_kernel,             groups=self.conv_...

[View in documentation](modeling_mamba2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...e scan, and the Convolutional states     """      last_hidden_state: Optional[torch.FloatTensor] = None     cache_par...

[View in documentation](modeling_mamba2.py_docs.md)

### `layer_idx`

Occurrences: 36

Context: ...      )      def update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_init: b...

[View in documentation](modeling_mamba2.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 5

Context: ...elf.act = ACT2FN[config.hidden_act]          self.layer_norm_epsilon = config.layer_norm_epsilon         self.rms_norm...

[View in documentation](modeling_mamba2.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ... self.backbone = Mamba2Model(config)         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modeling_mamba2.py_docs.md)

### `load_hook`

Occurrences: 2

Context: ...     self._register_load_state_dict_pre_hook(self.load_hook)         self.post_init()      def load_hook(self...

[View in documentation](modeling_mamba2.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_mamba2.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...wargs,  # for now we need this for generation and loss_function     ) -> Union[tuple, Mamba2CausalLMOutput]:     ...

[View in documentation](modeling_mamba2.py_docs.md)

### `mamba_chunk_scan_combined`

Occurrences: 4

Context: ...    from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_conv1d_scan_combined else:     mamba...

[View in documentation](modeling_mamba2.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...name__)   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selectiv...

[View in documentation](modeling_mamba2.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...name__)   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_mamba2.py_docs.md)

### `mamba_ssm.ops.triton.ssd_combined`

Occurrences: 1

Context: ...ate_update import selective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_mamba2.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ol), diagonal=-1)     input_tensor = input_tensor.masked_fill(~mask, 0)     # 3. compute actual cumsum     tens...

[View in documentation](modeling_mamba2.py_docs.md)

### `math`

Occurrences: 7

Context: ... the License. """PyTorch MAMBA2 model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_mamba2.py_docs.md)

### `max_batch_size`

Occurrences: 3

Context: ... {"inputs_embeds": inputs_embeds}                 max_batch_size = inputs_embeds.size(0)             else:        ...

[View in documentation](modeling_mamba2.py_docs.md)

### `mixer_block`

Occurrences: 2

Context: ... () if output_hidden_states else None         for mixer_block in self.layers:             hidden_states = mixer...

[View in documentation](modeling_mamba2.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...e_params` as opposed to `past_key_values`         model_inputs = {"input_ids": input_ids.contiguous()}         i...

[View in documentation](modeling_mamba2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mamba2.py_docs.md)

### `modeling_mamba`

Occurrences: 2

Context: ...    """ ) # Copied from transformers.models.mamba.modeling_mamba.MambaOutput with MAMBA->MAMBA2,Mamba->Mamba2 clas...

[View in documentation](modeling_mamba2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_mamba2.py_docs.md)

### `n_groups`

Occurrences: 32

Context: ...onvolution kernel size taken from config.         n_groups: (`int`):             Model's number of groups ta...

[View in documentation](modeling_mamba2.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...ollowing Pytorch init, except scale by 1/sqrt(2 * n_layer)                 # We need to reinit p since this...

[View in documentation](modeling_mamba2.py_docs.md)

### `new_conv_state`

Occurrences: 6

Context: ... update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_init: bool = False     ) -> ...

[View in documentation](modeling_mamba2.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...lf.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = new_embeddings      @...

[View in documentation](modeling_mamba2.py_docs.md)

### `new_ssm_state`

Occurrences: 5

Context: ...]      def update_ssm_state(self, layer_idx: int, new_ssm_state: torch.Tensor):         self.ssm_states[layer_idx...

[View in documentation](modeling_mamba2.py_docs.md)

### `new_states`

Occurrences: 3

Context: ...y_chunk = decay_chunk.transpose(1, 3)             new_states = (decay_chunk[..., None, None] * states[:, :, No...

[View in documentation](modeling_mamba2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...inting = True     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mamba2.py_docs.md)

### `norm_before_gate`

Occurrences: 1

Context: ...       ngroups=self.n_groups,                     norm_before_gate=False,                     return_final_states=Fa...

[View in documentation](modeling_mamba2.py_docs.md)

### `norm_f`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.norm_f = Mamba2RMSNorm(config.hidden_size, eps=config.la...

[View in documentation](modeling_mamba2.py_docs.md)

### `num_heads`

Occurrences: 52

Context: ...:         # [bsz, seq_len multiple of chunk_size, num_heads] -> [bsz, -1, chunk_size, num_heads]         retu...

[View in documentation](modeling_mamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...elf.conv_states = torch.zeros(             config.num_hidden_layers,             batch_size,             self.interme...

[View in documentation](modeling_mamba2.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...(`torch.Tensor`):             A tensor of shape `[num_layers, batch_size, conv_kernel_size, intermediate_size ...

[View in documentation](modeling_mamba2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=config.use_conv_b...

[View in documentation](modeling_mamba2.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...rameter(torch.ones(self.num_heads))          self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_mamba2.py_docs.md)

### `outproj_bias`

Occurrences: 1

Context: ..._weight=self.out_proj.weight,                     outproj_bias=self.out_proj.bias,                     headdim=s...

[View in documentation](modeling_mamba2.py_docs.md)

### `outproj_weight`

Occurrences: 1

Context: ...s=self.norm.variance_epsilon,                     outproj_weight=self.out_proj.weight,                     outproj...

[View in documentation](modeling_mamba2.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...        use_cache: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mamba2.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...nterleave(self.num_heads // self.n_groups, dim=2, output_size=self.num_heads)             C = C.repeat_interlea...

[View in documentation](modeling_mamba2.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...ly have tensors of either size 4 or 3     """     pad_shape = (0, 0, 0, 0, 0, pad_size, 0, 0) if len(input_te...

[View in documentation](modeling_mamba2.py_docs.md)

### `pad_size`

Occurrences: 11

Context: ...ef pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Padding x tensor with `pad_siz...

[View in documentation](modeling_mamba2.py_docs.md)

### `pad_tensor_by_size`

Occurrences: 3

Context: ... Helper methods for segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     "...

[View in documentation](modeling_mamba2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...Overwritten -- uses `cache_params` as opposed to `past_key_values`         model_inputs = {"input_ids": input_ids.c...

[View in documentation](modeling_mamba2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ..._state_dict_pre_hook(self.load_hook)         self.post_init()      def load_hook(self, state_dict, prefix, *a...

[View in documentation](modeling_mamba2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...one.set_input_embeddings(new_embeddings)      def prepare_inputs_for_generation(         self,         input_ids,         inputs_...

[View in documentation](modeling_mamba2.py_docs.md)

### `previous_states`

Occurrences: 3

Context: ...t None and cache_position[0] > 0:                 previous_states = cache_params.ssm_states[self.layer_idx][:, None...

[View in documentation](modeling_mamba2.py_docs.md)

### `projected_states`

Occurrences: 8

Context: ...ing_states(hidden_states, attention_mask)         projected_states = self.in_proj(hidden_states)          # Set up d...

[View in documentation](modeling_mamba2.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size = self.intermediate_size + self.conv_dim + self.n...

[View in documentation](modeling_mamba2.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...1, self.ssm_state_size).float()             B = B.repeat_interleave(self.num_heads // self.n_groups, dim=2, output_si...

[View in documentation](modeling_mamba2.py_docs.md)

### `rescale_prenorm_residual`

Occurrences: 1

Context: ...ight, a=math.sqrt(5))              if self.config.rescale_prenorm_residual:                 # Reinitialize selected weights ...

[View in documentation](modeling_mamba2.py_docs.md)

### `reset`

Occurrences: 1

Context: ...       return self.ssm_states[layer_idx]      def reset(self):         self.conv_states.zero_()         s...

[View in documentation](modeling_mamba2.py_docs.md)

### `reshape_into_chunks`

Occurrences: 2

Context: ...ensor, pad_shape, mode="constant", value=0)   def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     ...

[View in documentation](modeling_mamba2.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_mamba2.py_docs.md)

### `return_final_states`

Occurrences: 2

Context: ...      norm_before_gate=False,                     return_final_states=False,                     **dt_limit_kwargs,    ...

[View in documentation](modeling_mamba2.py_docs.md)

### `rms_norm`

Occurrences: 2

Context: ..._epsilon = config.layer_norm_epsilon         self.rms_norm = config.rms_norm          self.n_groups = config...

[View in documentation](modeling_mamba2.py_docs.md)

### `rmsnorm_eps`

Occurrences: 1

Context: ...norm_weight=self.norm.weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     o...

[View in documentation](modeling_mamba2.py_docs.md)

### `rmsnorm_weight`

Occurrences: 1

Context: ...  activation=self.activation,                     rmsnorm_weight=self.norm.weight,                     rmsnorm_eps...

[View in documentation](modeling_mamba2.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...          # 3. SSM transformation                 scan_output, ssm_state = mamba_chunk_scan_combined(          ...

[View in documentation](modeling_mamba2.py_docs.md)

### `segment_sum`

Occurrences: 3

Context: ...r.shape[2], input_tensor.shape[3]         )   def segment_sum(input_tensor):     """     More stable segment su...

[View in documentation](modeling_mamba2.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ..._2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_mamba2.py_docs.md)

### `seq_idx`

Occurrences: 3

Context: ...  chunk_size=self.chunk_size,                     seq_idx=None,  # was seq_idx                     activati...

[View in documentation](modeling_mamba2.py_docs.md)

### `seq_len`

Occurrences: 22

Context: ...  """     Padding x tensor with `pad_size` on the seq_len dim (dim=1)      Assumes that we only have tensor...

[View in documentation](modeling_mamba2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_mamba2.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = ...

[View in documentation](modeling_mamba2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_mamba2.py_docs.md)

### `ssd_combined`

Occurrences: 1

Context: ...ective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_mamba2.py_docs.md)

### `ssm_state`

Occurrences: 6

Context: .... SSM transformation                 scan_output, ssm_state = mamba_chunk_scan_combined(                     ...

[View in documentation](modeling_mamba2.py_docs.md)

### `ssm_state_size`

Occurrences: 13

Context: ...elf.hidden_size = config.hidden_size         self.ssm_state_size = config.state_size         self.conv_kernel_size...

[View in documentation](modeling_mamba2.py_docs.md)

### `ssm_states`

Occurrences: 14

Context: ...e_size]` that holds convolutional states.         ssm_states: (`torch.Tensor`):             A tensor of shape ...

[View in documentation](modeling_mamba2.py_docs.md)

### `ssm_states_reshaped`

Occurrences: 2

Context: ...tes to merge the first two dimensions             ssm_states_reshaped = ssm_states.view(batch_size * self.num_heads, se...

[View in documentation](modeling_mamba2.py_docs.md)

### `state_decay_out`

Occurrences: 2

Context: ...tion of off-diagonal blocks; C terms)             state_decay_out = torch.exp(A_cumsum)             C_times_states ...

[View in documentation](modeling_mamba2.py_docs.md)

### `state_decay_out_permuted`

Occurrences: 2

Context: ..., None, :] * states[:, :, None, ...])             state_decay_out_permuted = state_decay_out.permute(0, 2, 3, 1)            ...

[View in documentation](modeling_mamba2.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...        self.post_init()      def load_hook(self, state_dict, prefix, *args):         for k in state_dict:    ...

[View in documentation](modeling_mamba2.py_docs.md)

### `state_input_ids`

Occurrences: 2

Context: ...        `input_ids` provided as if the model add `state_input_ids + input_ids` as context).         use_cache (`boo...

[View in documentation](modeling_mamba2.py_docs.md)

### `state_size`

Occurrences: 19

Context: ...en multiple of chunk_size, num_heads, head_dim or state_size] -> [bsz, -1, chunk_size, num_heads, head_dim or ...

[View in documentation](modeling_mamba2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...bone"     _no_split_modules = ["Mamba2Block"]     supports_gradient_checkpointing = True     _is_stateful = True      @torch.no_gra...

[View in documentation](modeling_mamba2.py_docs.md)

### `tensor_segsum`

Occurrences: 4

Context: ...fill(~mask, 0)     # 3. compute actual cumsum     tensor_segsum = torch.cumsum(input_tensor, dim=-2)      # 4. ap...

[View in documentation](modeling_mamba2.py_docs.md)

### `time_step_floor`

Occurrences: 1

Context: ...ime_step_min)             ).clamp(min=self.config.time_step_floor)              # # Inverse of softplus: https://gi...

[View in documentation](modeling_mamba2.py_docs.md)

### `time_step_limit`

Occurrences: 8

Context: ...self.chunk_size = config.chunk_size          self.time_step_limit = config.time_step_limit         self.time_step_m...

[View in documentation](modeling_mamba2.py_docs.md)

### `time_step_max`

Occurrences: 3

Context: ...time_step_min = config.time_step_min         self.time_step_max = config.time_step_max          self.conv_dim = s...

[View in documentation](modeling_mamba2.py_docs.md)

### `time_step_min`

Occurrences: 4

Context: ..._step_limit = config.time_step_limit         self.time_step_min = config.time_step_min         self.time_step_max...

[View in documentation](modeling_mamba2.py_docs.md)

### `time_step_rank`

Occurrences: 2

Context: ...nt(config.expand * self.hidden_size)         self.time_step_rank = int(config.time_step_rank)         self.layer_i...

[View in documentation](modeling_mamba2.py_docs.md)

### `torch`

Occurrences: 99

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_mamba2.py_docs.md)

### `torch_forward`

Occurrences: 2

Context: ...utput)         return out      # fmt: off     def torch_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_mamba2.py_docs.md)

### `transformers.models.mamba.modeling_mamba.MambaCausalLMOutput`

Occurrences: 1

Context: ... autoregressive) outputs.     """ ) # Copied from transformers.models.mamba.modeling_mamba.MambaCausalLMOutput with Mamba->Mamba2 class Mamba2CausalLMOutput(Mod...

[View in documentation](modeling_mamba2.py_docs.md)

### `transformers.models.mamba.modeling_mamba.MambaOutput`

Occurrences: 1

Context: ...the MAMBA2 model outputs.     """ ) # Copied from transformers.models.mamba.modeling_mamba.MambaOutput with MAMBA->MAMBA2,Mamba->Mamba2 class Mamba2Outp...

[View in documentation](modeling_mamba2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mamba2.py_docs.md)

### `update_conv_state`

Occurrences: 4

Context: ...vice,             dtype=dtype,         )      def update_conv_state(         self, layer_idx: int, new_conv_state: to...

[View in documentation](modeling_mamba2.py_docs.md)

### `update_ssm_state`

Occurrences: 4

Context: ...      return self.conv_states[layer_idx]      def update_ssm_state(self, layer_idx: int, new_ssm_state: torch.Tensor...

[View in documentation](modeling_mamba2.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...         projection_size,             bias=config.use_bias,         )         # selective projection used to...

[View in documentation](modeling_mamba2.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...che_params: Optional[Mamba2Cache] = None,         use_cache: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_mamba2.py_docs.md)

### `use_conv_bias`

Occurrences: 4

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.use_conv_bias         self.activation = ...

[View in documentation](modeling_mamba2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_mamba2.py_docs.md)

### `variance_epsilon`

Occurrences: 5

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states, gate=...

[View in documentation](modeling_mamba2.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_mamba2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modeling_mamba2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:                 previous_states = torch.zeros_like(states[:, :1])             states = torch.cat([pr...

[View in documentation](modeling_mamba2.py_docs.md)

