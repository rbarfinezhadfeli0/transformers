# Keywords: modular_falcon_mamba.py

**File**: `src/transformers/models/falcon_mamba/modular_falcon_mamba.py`
**Keywords extracted**: 144

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...k(self, state_dict, prefix, *args):         raise AttributeError("Not needed for FalconMamba")   class FalconMamba...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoTokenizer, FalconMambaForCausalLM, FalconMambaCache        ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMamba`

Occurrences: 3

Context: ...onfig, FalconMambaModel      >>> # Initializing a FalconMamba configuration     >>> configuration = FalconMamba...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaBlock`

Occurrences: 2

Context: ...e_epsilon=self.variance_epsilon         )   class FalconMambaBlock(MambaBlock):     pass   @auto_docstring class Fal...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaCache`

Occurrences: 7

Context: ...kwargs.get("intermediate_size")         )   class FalconMambaCache(MambaCache):     """     Cache for falcon_mamba m...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaCausalLMOutput`

Occurrences: 1

Context: ... FalconMambaOutput(MambaOutput):     pass   class FalconMambaCausalLMOutput(MambaCausalLMOutput):     pass   class FalconMamb...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaConfig`

Occurrences: 5

Context: ...can_fn, mamba_inner_fn = None, None, None   class FalconMambaConfig(MambaConfig):     """     This is the configurati...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaForCausalLM`

Occurrences: 4

Context: ...      >>> from transformers import AutoTokenizer, FalconMambaForCausalLM, FalconMambaCache          >>> model = FalconMamb...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaMixer`

Occurrences: 1

Context: ...     return hidden_states.to(input_dtype)   class FalconMambaMixer(MambaMixer):     def warn_slow_implementation(sel...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`FalconMambaModel`]. It is used to instantiate a FALCON_MAMBA     m...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaOutput`

Occurrences: 1

Context: ...inedModel(MambaPreTrainedModel):     pass   class FalconMambaOutput(MambaOutput):     pass   class FalconMambaCausalL...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaPreTrainedModel`

Occurrences: 4

Context: ...ock(MambaBlock):     pass   @auto_docstring class FalconMambaPreTrainedModel(MambaPreTrainedModel):     pass   class FalconMam...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `FalconMambaRMSNorm`

Occurrences: 2

Context: ...e_params, cache_position, attention_mask)   class FalconMambaRMSNorm(MambaRMSNorm):     def forward(self, hidden_state...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...Albert Gu, Technological Innovation Institute and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...)                 else:                     raise ImportError(                         "use_mambapy is set to T...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.L...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaBlock`

Occurrences: 2

Context: ...baConfig from ..mamba.modeling_mamba import (     MambaBlock,     MambaCache,     MambaCausalLMOutput,     Mam...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaCache`

Occurrences: 2

Context: ...mamba.modeling_mamba import (     MambaBlock,     MambaCache,     MambaCausalLMOutput,     MambaForCausalLM,  ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaConfig`

Occurrences: 3

Context: ...ilable, ) from ..mamba.configuration_mamba import MambaConfig from ..mamba.modeling_mamba import (     MambaBlo...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaMixer`

Occurrences: 2

Context: ...   MambaCausalLMOutput,     MambaForCausalLM,     MambaMixer,     MambaModel,     MambaOutput,     MambaPreTra...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaModel`

Occurrences: 2

Context: ...Output,     MambaForCausalLM,     MambaMixer,     MambaModel,     MambaOutput,     MambaPreTrainedModel,     M...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaOutput`

Occurrences: 2

Context: ...aForCausalLM,     MambaMixer,     MambaModel,     MambaOutput,     MambaPreTrainedModel,     MambaRMSNorm, )   ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `MambaPreTrainedModel`

Occurrences: 2

Context: ... MambaMixer,     MambaModel,     MambaOutput,     MambaPreTrainedModel,     MambaRMSNorm, )   logger = logging.get_logge...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList(             [FalconMambaBlock(config, layer_idx=...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...PyTorch FALCONMAMBA model."""  from typing import Optional  import torch from torch import nn  from ...integ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch FALCONMAMBA model."""  from typing import Optiona...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... configuration = model.config     ```"""      def __init__(         self,         vocab_size=50280,         ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...ition: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...nels import lazy_load_kernel from ...utils import auto_docstring, logging from ...utils.import_utils import (     ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `b_c_dt_rms_eps`

Occurrences: 1

Context: ...       dt_rms_weight=self.dt_rms,                 b_c_dt_rms_eps=self.rms_eps,             )          else:       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `b_c_rms`

Occurrences: 3

Context: ...s here         self.register_buffer(             "b_c_rms", torch.nn.Parameter(torch.ones(self.ssm_state_si...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `b_rms_weight`

Occurrences: 1

Context: ...             delta_softplus=True,                 b_rms_weight=self.b_c_rms,                 c_rms_weight=self.b...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...Optional[torch.LongTensor] = None,     ):         batch_size, seq_len, _ = input_states.shape         dtype = ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `c_rms_weight`

Occurrences: 1

Context: ...       b_rms_weight=self.b_c_rms,                 c_rms_weight=self.b_c_rms,                 dt_rms_weight=self....

[View in documentation](modular_falcon_mamba.py_docs.md)

### `cache_params`

Occurrences: 25

Context: ... class and pass it to model's forward         >>> cache_params = FalconMambaCache(config=model.config, max_batch...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ...vice=model.device, dtype=model.dtype)         >>> cache_position = torch.arange(len(inputs["input_ids"][0]), devic...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `configuration_mamba`

Occurrences: 1

Context: ...ailable,     is_mambapy_available, ) from ..mamba.configuration_mamba import MambaConfig from ..mamba.modeling_mamba im...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `contextualized_states`

Occurrences: 5

Context: ...tting the states -> used for training             contextualized_states = mamba_inner_fn(                 projected_state...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ... used to determine the intermediate size.         conv_kernel (`int`, *optional*, defaults to 4): Size of the c...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `conv_kernel_size`

Occurrences: 3

Context: ...pad(                         hidden_states, (self.conv_kernel_size - hidden_states.shape[-1], 0)                    ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `conv_state`

Occurrences: 6

Context: ...hape[0] == self.conv_kernel_size:                 conv_state = nn.functional.pad(hidden_states, (self.conv_ker...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `conv_states`

Occurrences: 3

Context: ...tes.squeeze(-1),                     cache_params.conv_states[self.layer_idx],                     conv_weights...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: .... Convolution sequence transformation             conv_weights = self.conv1d.weight.view(self.conv1d.weight.size...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...     self.rms_eps = config.mixer_rms_eps      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `delta_bias`

Occurrences: 1

Context: ...C                 self.D.float(),                 delta_bias=self.dt_proj.bias.float(),                 delta_...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `delta_softplus`

Occurrences: 2

Context: ...a_bias=self.dt_proj.bias.float(),                 delta_softplus=True,                 b_rms_weight=self.b_c_rms, ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `discrete_time_step`

Occurrences: 9

Context: ...nfig, "_pre_quantization_dtype"):                 discrete_time_step = (self.dt_proj(time_step) - self.dt_proj.bias).t...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `dt_proj`

Occurrences: 13

Context: ...ts to 1.0):             Scale used used to scale `dt_proj.bias`.         time_step_min (`float`, *optional*...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `dt_rms`

Occurrences: 2

Context: ...     )         self.register_buffer(             "dt_rms", torch.nn.Parameter(torch.ones(self.intermediate...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `dt_rms_weight`

Occurrences: 1

Context: ...       c_rms_weight=self.b_c_rms,                 dt_rms_weight=self.dt_rms,                 b_c_dt_rms_eps=self....

[View in documentation](modular_falcon_mamba.py_docs.md)

### `dt_softplus`

Occurrences: 1

Context: ...              time_proj_bias,                     dt_softplus=True,                 ).unsqueeze(-1)            ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ning of sentence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `falcon_mamba`

Occurrences: 2

Context: ...mport selective_state_update      from ...kernels.falcon_mamba import mamba_inner_fn else:     selective_state_u...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `forward`

Occurrences: 3

Context: ...>> # Prepare a cache class and pass it to model's forward         >>> cache_params = FalconMambaCache(confi...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...Cache          >>> model = FalconMambaForCausalLM.from_pretrained("tiiuae/falcon-mamba-7b")         >>> tokenizer =...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...inedModel,     MambaRMSNorm, )   logger = logging.get_logger(__name__)  if is_mambapy_available():     from ma...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...onfig.num_hidden_layers)]         )          self.gradient_checkpointing = False         self.norm_f = FalconMambaRMSNorm(...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...the convolution layer of the mixer block.         hidden_act (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...passed when calling [`FalconMambaModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `hidden_states`

Occurrences: 55

Context: ...ache_params         ```     """   def rms_forward(hidden_states, variance_epsilon=1e-6):     """     Calculates s...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ... torch from torch import nn  from ...integrations.hub_kernels import lazy_load_kernel from ...utils import auto...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.import_utils import (     is_mamba_ssm_available,     is_mamba...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ...se`):             Whether or not to use bias in ["in_proj", "out_proj"] of the mixer block         use_conv...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...add in the square root scaling factor     """     input_dtype = hidden_states.dtype     hidden_states = hidden_...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...    >>> cache_position = torch.arange(len(inputs["input_ids"][0]), device=model.device)  # sequence length   ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `input_states`

Occurrences: 4

Context: ...ates      def slow_forward(         self,         input_states,         cache_params: Optional[FalconMambaCache]...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`FalconMambaModel`].       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `intermediate_size`

Occurrences: 21

Context: ...       # This is needed since mamba overrides the intermediate_size attribute         self.intermediate_size = (     ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `is_compiling`

Occurrences: 1

Context: ...f.x_proj.weight.device.type and not torch._dynamo.is_compiling():             return self.cuda_kernels_forward(h...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `is_fast_path_available`

Occurrences: 4

Context: ...e             else (None, None)         )         is_fast_path_available = all(             (selective_state_update, selec...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ..., logging from ...utils.import_utils import (     is_mamba_ssm_available,     is_mambapy_available, ) from ..mamba.configu...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `is_mambapy_available`

Occurrences: 3

Context: ...rt_utils import (     is_mamba_ssm_available,     is_mambapy_available, ) from ..mamba.configuration_mamba import MambaC...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...    def __init__(self, config: FalconMambaConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 5

Context: ...    Number of hidden layers in the model.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `lazy_load_kernel`

Occurrences: 4

Context: ...mport nn  from ...integrations.hub_kernels import lazy_load_kernel from ...utils import auto_docstring, logging from...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `load_hook`

Occurrences: 1

Context: ...inal processing         self.post_init()      def load_hook(self, state_dict, prefix, *args):         raise A...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `mamba_inner_fn`

Occurrences: 7

Context: ...e_update      from ...kernels.falcon_mamba import mamba_inner_fn else:     selective_state_update, selective_scan_...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...can = None  if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import selective_sca...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `mamba_ssm.ops.selective_scan_interface`

Occurrences: 1

Context: ...can = None  if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import selective_scan_fn     from mamba_ssm.ops.t...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ..._scan_interface import selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update      from ...kernel...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `mambapy.pscan`

Occurrences: 1

Context: ...er(__name__)  if is_mambapy_available():     from mambapy.pscan import pscan else:     pscan = None  if is_mamba_...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `max_batch_size`

Occurrences: 2

Context: ... required to initialize the static cache.         max_batch_size (`int`):             The maximum batch size with ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `mixer_rms_eps`

Occurrences: 5

Context: ...o the naive version if memory is limited.         mixer_rms_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `modeling_mamba`

Occurrences: 1

Context: ...nfiguration_mamba import MambaConfig from ..mamba.modeling_mamba import (     MambaBlock,     MambaCache,     Mamb...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `norm_f`

Occurrences: 1

Context: ... self.gradient_checkpointing = False         self.norm_f = FalconMambaRMSNorm(config.hidden_size, eps=conf...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...to 16): shape of the state space latents.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...       Whether or not to use bias in ["in_proj", "out_proj"] of the mixer block         use_conv_bias (`bool...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...to use in the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def load_hook(self, state_dict, prefix, *a...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `projected_states`

Occurrences: 5

Context: ...       # 1. Gated MLP's linear projection         projected_states = self.in_proj(hidden_states).transpose(1, 2)    ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `pscan`

Occurrences: 4

Context: ...e__)  if is_mambapy_available():     from mambapy.pscan import pscan else:     pscan = None  if is_mamba_...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...we need to create these weights here         self.register_buffer(             "b_c_rms", torch.nn.Parameter(torch....

[View in documentation](modular_falcon_mamba.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...rch.nn.Parameter(torch.ones(self.ssm_state_size), requires_grad=False), persistent=False         )         self.r...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `rescale_prenorm_residual`

Occurrences: 4

Context: ... the `dt_proj.bias` layer initialization.         rescale_prenorm_residual (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `return_last_state`

Occurrences: 1

Context: ...         delta_softplus=True,                     return_last_state=True,                 )                 if ssm_st...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...inputs = tokenizer(text="My name is FalconMamba", return_tensors="pt")          >>> # Prepare a cache class and pa...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `rms_eps`

Occurrences: 8

Context: ...d=False), persistent=False         )         self.rms_eps = config.mixer_rms_eps      def cuda_kernels_forw...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `rms_forward`

Occurrences: 8

Context: ...>> outputs.cache_params         ```     """   def rms_forward(hidden_states, variance_epsilon=1e-6):     """   ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `scan_output`

Occurrences: 13

Context: ...n, intermediate_size, ssm_state_size]             scan_output = (hs @ C.unsqueeze(-1)).squeeze(3).transpose(1, ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `scan_outputs`

Occurrences: 6

Context: ...t None and cache_position[0] > 0:                 scan_outputs = selective_state_update(                     cac...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `selective_scan_fn`

Occurrences: 7

Context: ...rom mamba_ssm.ops.selective_scan_interface import selective_scan_fn     from mamba_ssm.ops.triton.selective_state_upd...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `selective_scan_interface`

Occurrences: 1

Context: ... is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import selective_scan_fn     from mamba_ssm.ops.t...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `selective_state_update`

Occurrences: 8

Context: ...t selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update      from ...kernel...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `seq_len`

Occurrences: 17

Context: ...ch.LongTensor] = None,     ):         batch_size, seq_len, _ = input_states.shape         dtype = input_sta...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...2))         return contextualized_states      def slow_forward(         self,         input_states,         cach...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `ssm_parameters`

Occurrences: 4

Context: ... initialization of time_step, B and C             ssm_parameters = self.x_proj(hidden_states.transpose(1, 2))     ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `ssm_state`

Occurrences: 12

Context: ...)             else:                 scan_outputs, ssm_state = selective_scan_fn(                     hidden_s...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `ssm_state_size`

Occurrences: 12

Context: ...    "b_c_rms", torch.nn.Parameter(torch.ones(self.ssm_state_size), requires_grad=False), persistent=False         ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `ssm_states`

Occurrences: 2

Context: ...ve_state_update(                     cache_params.ssm_states[self.layer_idx],                     hidden_state...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...        self.post_init()      def load_hook(self, state_dict, prefix, *args):         raise AttributeError("No...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `state_size`

Occurrences: 4

Context: ...lity of the embeddings and hidden states.         state_size (`int`, *optional*, defaults to 16): shape of the...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_proj_bias`

Occurrences: 3

Context: ...rm the recurrence y ← SSM(A, B, C)(x)             time_proj_bias = self.dt_proj.bias.float() if hasattr(self.dt_pr...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step`

Occurrences: 12

Context: ...tional*, defaults to 0.001):             Minimum `time_step` used to bound `dt_proj.bias`.         time_step_...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step_floor`

Occurrences: 4

Context: .... Should be one of `["random","uniform"]`         time_step_floor (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step_init_scheme`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj.bias`.         time_step_init_scheme (`float`, *optional*, defaults to `"random"`):   ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step_max`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj.bias`.         time_step_max (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step_min`

Occurrences: 4

Context: ... Scale used used to scale `dt_proj.bias`.         time_step_min (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step_rank`

Occurrences: 7

Context: ...the same `dtype` as the rest of the model         time_step_rank (`Union[int,str]`, *optional*, defaults to `"auto...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `time_step_scale`

Occurrences: 4

Context: ...ult to `math.ceil(self.hidden_size / 16)`         time_step_scale (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `torch`

Occurrences: 32

Context: ...BA model."""  from typing import Optional  import torch from torch import nn  from ...integrations.hub_ke...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tates.       Example:      ```python     >>> from transformers import FalconMambaConfig, FalconMambaModel      >...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ...o 0.1):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         res...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """PyTorch FALCONMAMBA model."""  from typing import Optional  import torch from torch import n...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `update_conv_state`

Occurrences: 3

Context: ...               )                     cache_params.update_conv_state(self.layer_idx, conv_states, cache_position)     ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `update_ssm_state`

Occurrences: 2

Context: ...ams is not None:                     cache_params.update_ssm_state(self.layer_idx, ssm_state)              # 4. Fina...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `use_bias`

Occurrences: 5

Context: ...ts to 4): Size of the convolution kernel.         use_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...ale `out_proj` weights when initializing.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `use_conv_bias`

Occurrences: 6

Context: ..."in_proj", "out_proj"] of the mixer block         use_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `use_falcon_mambapy`

Occurrences: 6

Context: ... Whether or not the cache should be used.         use_falcon_mambapy (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `use_mambapy`

Occurrences: 3

Context: ...alse`):             This argument corresponds to `use_mambapy` in MambaConfig.             Determines the fallb...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `variance_epsilon`

Occurrences: 11

Context: ...     ```     """   def rms_forward(hidden_states, variance_epsilon=1e-6):     """     Calculates simple RMSNorm with...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50280):          ...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `warn_slow_implementation`

Occurrences: 1

Context: ...pe)   class FalconMambaMixer(MambaMixer):     def warn_slow_implementation(self):         causal_conv1d = lazy_load_kernel("...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...s_mambapy_available():                     logger.warning_once(                         "The fast path is not av...

[View in documentation](modular_falcon_mamba.py_docs.md)

### `x_proj`

Occurrences: 4

Context: ...elf.use_conv_bias else None,                 self.x_proj.weight,                 self.dt_proj.weight,     ...

[View in documentation](modular_falcon_mamba.py_docs.md)

