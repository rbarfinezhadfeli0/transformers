# Keywords: modular_jamba.py

**File**: `src/transformers/models/jamba/modular_jamba.py`
**Keywords extracted**: 230

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...masking_utils import create_causal_mask f...

[View in documentation](modular_jamba.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_jamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, JambaForCausalLM          >>> model = JambaForCa...

[View in documentation](modular_jamba.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modular_jamba.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...wargs: Unpack[TransformersKwargs],     ) -> torch.FloatTensor:         residual = hidden_states         hidden_...

[View in documentation](modular_jamba.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modular_jamba.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modular_jamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2024 AI21 Labs Ltd. and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_jamba.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 11

Context: ...lass JambaRMSNorm(LlamaRMSNorm):     pass   class HybridMambaAttentionDynamicCache:     """     A dynamic cache that can handle both...

[View in documentation](modular_jamba.py_docs.md)

### `JambaAttention`

Occurrences: 3

Context: ...eturn self.key_cache[layer_idx].shape[-2]   class JambaAttention(LlamaAttention):     def __init__(self, config: J...

[View in documentation](modular_jamba.py_docs.md)

### `JambaAttentionDecoderLayer`

Occurrences: 4

Context: ... hidden_dim)         return hidden_states   class JambaAttentionDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_jamba.py_docs.md)

### `JambaConfig`

Occurrences: 9

Context: ...xtralForCausalLM from .configuration_jamba import JambaConfig   if is_mamba_ssm_available():     from mamba_ssm...

[View in documentation](modular_jamba.py_docs.md)

### `JambaExperts`

Occurrences: 2

Context: ...k)   class JambaMLP(MistralMLP):     pass   class JambaExperts(MixtralExperts):     pass   class JambaSparseMoeB...

[View in documentation](modular_jamba.py_docs.md)

### `JambaForCausalLM`

Occurrences: 4

Context: ...mba_mask = None         return mamba_mask   class JambaForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_jamba.py_docs.md)

### `JambaForSequenceClassification`

Occurrences: 2

Context: ..._to_keep,             **kwargs,         )   class JambaForSequenceClassification(GenericForSequenceClassification, JambaPreTrained...

[View in documentation](modular_jamba.py_docs.md)

### `JambaMLP`

Occurrences: 3

Context: ...den_states, cache_params, attention_mask)   class JambaMLP(MistralMLP):     pass   class JambaExperts(Mixtra...

[View in documentation](modular_jamba.py_docs.md)

### `JambaMambaDecoderLayer`

Occurrences: 5

Context: ...idden_states         return hidden_states   class JambaMambaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_jamba.py_docs.md)

### `JambaMambaMixer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class JambaMambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modular_jamba.py_docs.md)

### `JambaModel`

Occurrences: 2

Context: ...     init.ones_(module.D)   @auto_docstring class JambaModel(JambaPreTrainedModel):     def __init__(self, con...

[View in documentation](modular_jamba.py_docs.md)

### `JambaPreTrainedModel`

Occurrences: 4

Context: ...erLayer, "mamba": JambaMambaDecoderLayer}   class JambaPreTrainedModel(PreTrainedModel):     config: JambaConfig     bas...

[View in documentation](modular_jamba.py_docs.md)

### `JambaRMSNorm`

Occurrences: 9

Context: ...)   logger = logging.get_logger(__name__)   class JambaRMSNorm(LlamaRMSNorm):     pass   class HybridMambaAttent...

[View in documentation](modular_jamba.py_docs.md)

### `JambaSparseMoeBlock`

Occurrences: 3

Context: ...ss JambaExperts(MixtralExperts):     pass   class JambaSparseMoeBlock(nn.Module):     """     This implementation is   ...

[View in documentation](modular_jamba.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ..._ssm_available from ..llama.modeling_llama import LlamaAttention, LlamaRMSNorm, eager_attention_forward from ..mis...

[View in documentation](modular_jamba.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ...idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modular_jamba.py_docs.md)

### `MistralMLP`

Occurrences: 2

Context: ...on_forward from ..mistral.modeling_mistral import MistralMLP from ..mixtral.modeling_mixtral import MixtralExp...

[View in documentation](modular_jamba.py_docs.md)

### `MixtralExperts`

Occurrences: 2

Context: ...MistralMLP from ..mixtral.modeling_mixtral import MixtralExperts, MixtralForCausalLM from .configuration_jamba imp...

[View in documentation](modular_jamba.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ss(config, layer_idx=i))         self.layers = nn.ModuleList(decoder_layers)          self.final_layernorm = J...

[View in documentation](modular_jamba.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils im...

[View in documentation](modular_jamba.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_jamba.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import OutputRecorder, check_model_inputs from ...utils.import_utils im...

[View in documentation](modular_jamba.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_jamba.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_jamba.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_jamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ....x_proj.weight.device.type:                 raise ValueError(                     "Fast Mamba kernels are not ...

[View in documentation](modular_jamba.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...elf):         return len(self.key_cache)      def __getitem__(self, layer_idx):         return self.key_cache[l...

[View in documentation](modular_jamba.py_docs.md)

### `__init__`

Occurrences: 15

Context: ...e)`.     """      is_compileable = False      def __init__(self, config, batch_size, dtype=torch.float16, de...

[View in documentation](modular_jamba.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...or _ in range(config.num_hidden_layers)]      def __len__(self):         return len(self.key_cache)      de...

[View in documentation](modular_jamba.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...me="router"),     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_jamba.py_docs.md)

### `_update_mamba_mask`

Occurrences: 2

Context: ...position_ids,         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_position)         hidden_st...

[View in documentation](modular_jamba.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_jamba.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...position": cache_position}             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_jamba.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_jamba.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_jamba.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_jamba.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_jamba.py_docs.md)

### `b_layernorm`

Occurrences: 3

Context: ..._step_rank, eps=config.rms_norm_eps)         self.b_layernorm = JambaRMSNorm(self.ssm_state_size, eps=config.rm...

[View in documentation](modular_jamba.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: JambaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_jamba.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_jamba.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modular_jamba.py_docs.md)

### `beam_idx`

Occurrences: 5

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modular_jamba.py_docs.md)

### `c_layernorm`

Occurrences: 3

Context: ...state_size, eps=config.rms_norm_eps)         self.c_layernorm = JambaRMSNorm(self.ssm_state_size, eps=config.rm...

[View in documentation](modular_jamba.py_docs.md)

### `cache_kwargs`

Occurrences: 1

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modular_jamba.py_docs.md)

### `cache_params`

Occurrences: 26

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[HybridMambaAttentionDynamicCache] = Non...

[View in documentation](modular_jamba.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ...eam_idx.to(device))      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: int) -> tuple[int, int]...

[View in documentation](modular_jamba.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ..., None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modular_jamba.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 5

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modular_jamba.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_jamba.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ...utils.import_utils import is_causal_conv1...

[View in documentation](modular_jamba.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_jamba.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modular_jamba.py_docs.md)

### `configuration_jamba`

Occurrences: 1

Context: ...l import MixtralExperts, MixtralForCausalLM from .configuration_jamba import JambaConfig   if is_mamba_ssm_available():...

[View in documentation](modular_jamba.py_docs.md)

### `contextualized_states`

Occurrences: 5

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modular_jamba.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...    ssm_state_size = config.mamba_d_state         conv_kernel_size = config.mamba_d_conv         self.conv_states = ...

[View in documentation](modular_jamba.py_docs.md)

### `conv_state`

Occurrences: 8

Context: ...ayer_idx].shape[0] == batch_size:                 conv_state = cache_params.conv_states[self.layer_idx]       ...

[View in documentation](modular_jamba.py_docs.md)

### `conv_states`

Occurrences: 18

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modular_jamba.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: ... # 2. Convolution sequence transformation         conv_weights = self.conv1d.weight.view(self.conv1d.weight.size...

[View in documentation](modular_jamba.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ations import ACT2FN from ...masking_utils import create_causal_mask from ...modeling_layers import GenericForSequence...

[View in documentation](modular_jamba.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...alse` in the model config"             )      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_jamba.py_docs.md)

### `d_conv`

Occurrences: 1

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modular_jamba.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modular_jamba.py_docs.md)

### `d_state`

Occurrences: 1

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def _...

[View in documentation](modular_jamba.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...        hidden_states = inputs_embeds         for decoder_layer in self.layers:             layer_mask = mamba_ma...

[View in documentation](modular_jamba.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...ze, config.hidden_size, self.padding_idx)         decoder_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modular_jamba.py_docs.md)

### `delta_softplus`

Occurrences: 1

Context: ...,                 time_proj_bias,                 delta_softplus=True,                 return_last_state=True,    ...

[View in documentation](modular_jamba.py_docs.md)

### `discrete_time_step`

Occurrences: 9

Context: ...l can't work with the original code:         # ```discrete_time_step = self.dt_proj.weight @ time_step.transpose(1, 2)...

[View in documentation](modular_jamba.py_docs.md)

### `dt_layernorm`

Occurrences: 3

Context: ...lf.hidden_size, bias=self.use_bias)          self.dt_layernorm = JambaRMSNorm(self.time_step_rank, eps=config.rm...

[View in documentation](modular_jamba.py_docs.md)

### `dt_proj`

Occurrences: 10

Context: ...ime step projection (discretization)         self.dt_proj = nn.Linear(self.time_step_rank, self.intermediat...

[View in documentation](modular_jamba.py_docs.md)

### `dt_softplus`

Occurrences: 1

Context: ...,                 time_proj_bias,                 dt_softplus=True,             ).unsqueeze(-1)         else:  ...

[View in documentation](modular_jamba.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...deling_llama import LlamaAttention, LlamaRMSNorm, eager_attention_forward from ..mistral.modeling_mistral import MistralMLP...

[View in documentation](modular_jamba.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_jamba.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ...ock if num_experts > 1 else JambaMLP         self.feed_forward = ffn_layer_class(config)         self.input_laye...

[View in documentation](modular_jamba.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...self.hidden_dim = config.hidden_size         self.ffn_dim = config.intermediate_size         self.num_exper...

[View in documentation](modular_jamba.py_docs.md)

### `ffn_layer_class`

Occurrences: 4

Context: ...attn = JambaAttention(config, layer_idx)          ffn_layer_class = JambaSparseMoeBlock if num_experts > 1 else Jam...

[View in documentation](modular_jamba.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...ers = nn.ModuleList(decoder_layers)          self.final_layernorm = JambaRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_jamba.py_docs.md)

### `forward`

Occurrences: 11

Context: ...ead_dim, config.hidden_size, bias=False)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_jamba.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = JambaForCausalLM.from_pretrained("ai21labs/Jamba-v0.1")         >>> tokenizer = Au...

[View in documentation](modular_jamba.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_jamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nv1d_update, mamba_inner_fn) )   logger = logging.get_logger(__name__)   class JambaRMSNorm(LlamaRMSNorm):    ...

[View in documentation](modular_jamba.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...dx].index_select(0, beam_idx.to(device))      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: in...

[View in documentation](modular_jamba.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...ven the selected beam indices."""         if self.get_seq_length() > 0:             for layer_idx in range(len(sel...

[View in documentation](modular_jamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...dden_size, eps=config.rms_norm_eps)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modular_jamba.py_docs.md)

### `has_previous_state`

Occurrences: 5

Context: ...lock_type = config.layers_block_type         self.has_previous_state = False  # only used by mamba         intermediat...

[View in documentation](modular_jamba.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and `ssm_states` have ...

[View in documentation](modular_jamba.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ... - 1,         )          self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modular_jamba.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...aConfig):         super().__init__()         self.hidden_dim = config.hidden_size         self.ffn_dim = confi...

[View in documentation](modular_jamba.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_jamba.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ... intermediate_size = config.mamba_expand * config.hidden_size         ssm_state_size = config.mamba_d_state    ...

[View in documentation](modular_jamba.py_docs.md)

### `hidden_states`

Occurrences: 102

Context: ...as=False)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_jamba.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... OutputRecorder, check_model_inputs from ...utils.import_utils import is_causal_conv1d_available, is_mamba_ssm_a...

[View in documentation](modular_jamba.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...bias         self.conv1d = nn.Conv1d(             in_channels=self.intermediate_size,             out_channels=...

[View in documentation](modular_jamba.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ...rojection of the input hidden states         self.in_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_jamba.py_docs.md)

### `index_select`

Occurrences: 4

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modular_jamba.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_jamba.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_jamba.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_jamba.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...ed_forward = ffn_layer_class(config)         self.input_layernorm = JambaRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_jamba.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_jamba.py_docs.md)

### `input_states`

Occurrences: 4

Context: ...states      # fmt: off     def slow_forward(self, input_states, cache_params: Optional[HybridMambaAttentionDynam...

[View in documentation](modular_jamba.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ...HybridMambaAttentionDynamicCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_jamba.py_docs.md)

### `intermediate_size`

Occurrences: 17

Context: ...vious_state = False  # only used by mamba         intermediate_size = config.mamba_expand * config.hidden_size       ...

[View in documentation](modular_jamba.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...ck_model_inputs from ...utils.import_utils import is_causal_conv1d_available, is_mamba_ssm_available from ..llama.modeling_lla...

[View in documentation](modular_jamba.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def __init__(self, config, batch_siz...

[View in documentation](modular_jamba.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ...sal_conv1d_update, causal_conv1d_fn = None, None  is_fast_path_available = all(     (selective_state_update, selective_sca...

[View in documentation](modular_jamba.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ...s.import_utils import is_causal_conv1d_available, is_mamba_ssm_available from ..llama.modeling_llama import LlamaAttention...

[View in documentation](modular_jamba.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_jamba.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...             bias=self.use_conv_bias,             kernel_size=self.conv_kernel_size,             groups=self.in...

[View in documentation](modular_jamba.py_docs.md)

### `key_cache`

Occurrences: 18

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modular_jamba.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...layer_idx]      def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modular_jamba.py_docs.md)

### `kv_length`

Occurrences: 2

Context: ...   query_length = cache_position.shape[0]         kv_length = self.get_seq_length(layer_idx) + query_length  ...

[View in documentation](modular_jamba.py_docs.md)

### `kv_offset`

Occurrences: 2

Context: ...f the cache, used to generate the mask"""         kv_offset = 0         query_length = cache_position.shape[0...

[View in documentation](modular_jamba.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_jamba.py_docs.md)

### `layer_class`

Occurrences: 2

Context: ...i in range(config.num_hidden_layers):             layer_class = ALL_DECODER_LAYER_TYPES[config.layers_block_typ...

[View in documentation](modular_jamba.py_docs.md)

### `layer_idx`

Occurrences: 63

Context: ...rn len(self.key_cache)      def __getitem__(self, layer_idx):         return self.key_cache[layer_idx], self....

[View in documentation](modular_jamba.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...    for decoder_layer in self.layers:             layer_mask = mamba_mask if isinstance(decoder_layer, JambaMa...

[View in documentation](modular_jamba.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...       "router_logits": OutputRecorder(nn.Linear, layer_name="router"),     }      @torch.no_grad()     def _i...

[View in documentation](modular_jamba.py_docs.md)

### `layers_block_type`

Occurrences: 4

Context: ...ce=None):         self.dtype = dtype         self.layers_block_type = config.layers_block_type         self.has_previ...

[View in documentation](modular_jamba.py_docs.md)

### `layers_num_experts`

Occurrences: 4

Context: ...  super().__init__()         num_experts = config.layers_num_experts[layer_idx] if config.layers_num_experts else 1   ...

[View in documentation](modular_jamba.py_docs.md)

### `logits_to_keep`

Occurrences: 2

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_conv_bias`

Occurrences: 1

Context: ...mamba_dt_rank         self.use_conv_bias = config.mamba_conv_bias         self.use_bias = config.mamba_proj_bias   ...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 2

Context: ...g.mamba_d_state         conv_kernel_size = config.mamba_d_conv         self.conv_states = []         self.ssm_st...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_d_state`

Occurrences: 2

Context: ...onfig.hidden_size         ssm_state_size = config.mamba_d_state         conv_kernel_size = config.mamba_d_conv   ...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_dt_rank`

Occurrences: 1

Context: ....hidden_size         self.time_step_rank = config.mamba_dt_rank         self.use_conv_bias = config.mamba_conv_bi...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_expand`

Occurrences: 2

Context: ... used by mamba         intermediate_size = config.mamba_expand * config.hidden_size         ssm_state_size = con...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_inner_fn`

Occurrences: 5

Context: ...rom mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton....

[View in documentation](modular_jamba.py_docs.md)

### `mamba_mask`

Occurrences: 5

Context: ...     position_ids=position_ids,         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_p...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_proj_bias`

Occurrences: 1

Context: ...ig.mamba_conv_bias         self.use_bias = config.mamba_proj_bias         self.conv1d = nn.Conv1d(             in_c...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...mbaConfig   if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_f...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_ssm.ops.selective_scan_interface`

Occurrences: 1

Context: ...mbaConfig   if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from...

[View in documentation](modular_jamba.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update else:     selective...

[View in documentation](modular_jamba.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modular_jamba.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_jamba.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modular_jamba.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...1d_available, is_mamba_ssm_available from ..llama.modeling_llama import LlamaAttention, LlamaRMSNorm, eager_attent...

[View in documentation](modular_jamba.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...maRMSNorm, eager_attention_forward from ..mistral.modeling_mistral import MistralMLP from ..mixtral.modeling_mixtral...

[View in documentation](modular_jamba.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...modeling_mistral import MistralMLP from ..mixtral.modeling_mixtral import MixtralExperts, MixtralForCausalLM from .c...

[View in documentation](modular_jamba.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_jamba.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_jamba.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ..._bias = self.dt_proj.bias.data         with torch.no_grad():             self.dt_proj.bias.data = torch.zer...

[View in documentation](modular_jamba.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=False)         self.k_proj ...

[View in documentation](modular_jamba.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ...f.ffn_dim = config.intermediate_size         self.num_experts = config.num_experts         self.top_k = config....

[View in documentation](modular_jamba.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ... = config.num_experts         self.top_k = config.num_experts_per_tok          self.router = nn.Linear(self.hidden_dim,...

[View in documentation](modular_jamba.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modular_jamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...sformer_layers = []         for i in range(config.num_hidden_layers):             if self.layers_block_type[i] == "ma...

[View in documentation](modular_jamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=False)         self.v_proj ...

[View in documentation](modular_jamba.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modular_jamba.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_jamba.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...  in_channels=self.intermediate_size,             out_channels=self.intermediate_size,             bias=self.use...

[View in documentation](modular_jamba.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...(torch.ones(self.intermediate_size))         self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_jamba.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_jamba.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modular_jamba.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_jamba.py_docs.md)

### `past_key_values`

Occurrences: 25

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[HybridMambaAttentionDynamicCache] = Non...

[View in documentation](modular_jamba.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_jamba.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_jamba.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modular_jamba.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.pre_ff_layernorm = JambaRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_jamba.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_jamba.py_docs.md)

### `projected_states`

Occurrences: 4

Context: ...       # 1. Gated MLP's linear projection         projected_states = self.in_proj(hidden_states).transpose(1, 2)    ...

[View in documentation](modular_jamba.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_jamba.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...enerate the mask"""         kv_offset = 0         query_length = cache_position.shape[0]         kv_length = sel...

[View in documentation](modular_jamba.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_jamba.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modular_jamba.py_docs.md)

### `return_last_state`

Occurrences: 1

Context: ...             delta_softplus=True,                 return_last_state=True,             )             if ssm_state is n...

[View in documentation](modular_jamba.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_jamba.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...rm = JambaRMSNorm(self.time_step_rank, eps=config.rms_norm_eps)         self.b_layernorm = JambaRMSNorm(self.ssm...

[View in documentation](modular_jamba.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...     self.experts = JambaExperts(config)      def route_tokens_to_experts(self, hidden_states, router_logits):         rout...

[View in documentation](modular_jamba.py_docs.md)

### `router_logits`

Occurrences: 5

Context: ... def route_tokens_to_experts(self, hidden_states, router_logits):         routing_weights = torch.nn.functional.s...

[View in documentation](modular_jamba.py_docs.md)

### `routing_weights`

Occurrences: 2

Context: ...erts(self, hidden_states, router_logits):         routing_weights = torch.nn.functional.softmax(router_logits, dim=...

[View in documentation](modular_jamba.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...:] * ssm_state + deltaB_u[:, :, i, :]             scan_output = torch.matmul(ssm_state.to(dtype), C[:, i, :].un...

[View in documentation](modular_jamba.py_docs.md)

### `scan_outputs`

Occurrences: 6

Context: ...ne         if use_precomputed_states:             scan_outputs = selective_state_update(                 cache_p...

[View in documentation](modular_jamba.py_docs.md)

### `selective_scan_fn`

Occurrences: 5

Context: ...s.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton.selective_state_upd...

[View in documentation](modular_jamba.py_docs.md)

### `selective_scan_interface`

Occurrences: 1

Context: ... is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from...

[View in documentation](modular_jamba.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ..., selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update else:     selective...

[View in documentation](modular_jamba.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... if config.layers_num_experts else 1         self.self_attn = JambaAttention(config, layer_idx)          ffn_...

[View in documentation](modular_jamba.py_docs.md)

### `seq_len`

Occurrences: 12

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modular_jamba.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modular_jamba.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_jamba.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...urn contextualized_states      # fmt: off     def slow_forward(self, input_states, cache_params: Optional[Hybrid...

[View in documentation](modular_jamba.py_docs.md)

### `ssm_parameters`

Occurrences: 4

Context: ...ying initialization of time_step, B and C         ssm_parameters = self.x_proj(hidden_states.transpose(1, 2))     ...

[View in documentation](modular_jamba.py_docs.md)

### `ssm_state`

Occurrences: 13

Context: ...ueeze(-1)         else:             scan_outputs, ssm_state = selective_scan_fn(                 hidden_state...

[View in documentation](modular_jamba.py_docs.md)

### `ssm_state_size`

Occurrences: 15

Context: ... config.mamba_expand * config.hidden_size         ssm_state_size = config.mamba_d_state         conv_kernel_size =...

[View in documentation](modular_jamba.py_docs.md)

### `ssm_states`

Occurrences: 16

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modular_jamba.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: JambaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["JambaAttentionDe...

[View in documentation](modular_jamba.py_docs.md)

### `time_proj_bias`

Occurrences: 7

Context: ...roj.weight @ time_step.transpose(1, 2)```         time_proj_bias = self.dt_proj.bias.data         with torch.no_gr...

[View in documentation](modular_jamba.py_docs.md)

### `time_step`

Occurrences: 10

Context: ...on         # 3.a. input varying initialization of time_step, B and C         ssm_parameters = self.x_proj(hid...

[View in documentation](modular_jamba.py_docs.md)

### `time_step_rank`

Occurrences: 7

Context: ...ig.mamba_expand * config.hidden_size         self.time_step_rank = config.mamba_dt_rank         self.use_conv_bias...

[View in documentation](modular_jamba.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...elf.num_experts = config.num_experts         self.top_k = config.num_experts_per_tok          self.router...

[View in documentation](modular_jamba.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...dim=-1, dtype=torch.float)         top_k_weights, top_k_index = torch.topk(routing_weights, self.top_k, dim=-1)...

[View in documentation](modular_jamba.py_docs.md)

### `top_k_weights`

Occurrences: 4

Context: ...router_logits, dim=-1, dtype=torch.float)         top_k_weights, top_k_index = torch.topk(routing_weights, self.t...

[View in documentation](modular_jamba.py_docs.md)

### `torch`

Occurrences: 76

Context: ...e from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_jamba.py_docs.md)

### `transformer_layers`

Occurrences: 4

Context: ...es = []         self.ssm_states = []         self.transformer_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modular_jamba.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, JambaForCausalLM          >...

[View in documentation](modular_jamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Any, Optional, Union  import torch from to...

[View in documentation](modular_jamba.py_docs.md)

### `update`

Occurrences: 2

Context: ...[layer_idx], self.value_cache[layer_idx]      def update(         self,         key_states: torch.Tensor, ...

[View in documentation](modular_jamba.py_docs.md)

### `use_bias`

Occurrences: 3

Context: ...e_conv_bias = config.mamba_conv_bias         self.use_bias = config.mamba_proj_bias         self.conv1d = nn...

[View in documentation](modular_jamba.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...den_states * attention_mask.unsqueeze(1)          use_cache = isinstance(cache_params, HybridMambaAttentionDy...

[View in documentation](modular_jamba.py_docs.md)

### `use_conv_bias`

Occurrences: 3

Context: ...ime_step_rank = config.mamba_dt_rank         self.use_conv_bias = config.mamba_conv_bias         self.use_bias = ...

[View in documentation](modular_jamba.py_docs.md)

### `use_fast_kernels`

Occurrences: 2

Context: ...elf.act = ACT2FN[config.hidden_act]          self.use_fast_kernels = config.use_mamba_kernels          # projection ...

[View in documentation](modular_jamba.py_docs.md)

### `use_mamba_kernels`

Occurrences: 2

Context: ...dden_act]          self.use_fast_kernels = config.use_mamba_kernels          # projection of the input hidden states ...

[View in documentation](modular_jamba.py_docs.md)

### `use_precomputed_states`

Occurrences: 3

Context: ...ch_size, seq_len, _ = hidden_states.shape         use_precomputed_states = (             cache_params is not None         ...

[View in documentation](modular_jamba.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_jamba.py_docs.md)

### `value_cache`

Occurrences: 12

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modular_jamba.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modular_jamba.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modular_jamba.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modular_jamba.py_docs.md)

### `x_proj`

Occurrences: 4

Context: ... to make dt, B and C input dependent         self.x_proj = nn.Linear(self.intermediate_size, self.time_ste...

[View in documentation](modular_jamba.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...rad():             self.dt_proj.bias.data = torch.zeros_like(self.dt_proj.bias.data)         discrete_time_ste...

[View in documentation](modular_jamba.py_docs.md)

