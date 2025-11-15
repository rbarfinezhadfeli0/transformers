# Keywords: modeling_zamba.py

**File**: `src/transformers/models/zamba/modeling_zamba.py`
**Keywords extracted**: 292

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_zamba.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ifierOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_zamba.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_zamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, ZambaForCausalLM          >>> model = ZambaForCa...

[View in documentation](modeling_zamba.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_zamba.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modeling_zamba.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_zamba.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modeling_zamba.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_zamba.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_zamba.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_zamba.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_zamba.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_zamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2024 Zyphra Technologies and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_zamba.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 3

Context: ...ied from transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.update     def update(         self,         key_...

[View in documentation](modeling_zamba.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...cache     def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modeling_zamba.py_docs.md)

### `MambaMixer`

Occurrences: 2

Context: ...rs from `transformers.models.mamba.modeling_mamba.MambaMixer` in two ways:     - Added multi-head: the output ...

[View in documentation](modeling_zamba.py_docs.md)

### `MistralAttention`

Occurrences: 1

Context: ...from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is attention_hidden...

[View in documentation](modeling_zamba.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    layers.append(mamba)         self.layers = nn.ModuleList(layers)          self._attn_implementation = conf...

[View in documentation](modeling_zamba.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_zamba.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Zamba model."""  import math from collections.abc...

[View in documentation](modeling_zamba.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_zamba.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modeling_zamba.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ....x_proj_weight.device.type:                 raise ValueError(                     "Fast Mamba kernels are not ...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class ZambaAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaAttentionDecoderLayer`

Occurrences: 4

Context: ...self.up_proj(x))         return down_proj   class ZambaAttentionDecoderLayer(nn.Module):     def __init__(self, config: ZambaC...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaConfig`

Occurrences: 9

Context: ...ba_ssm_available from .configuration_zamba import ZambaConfig   if is_mamba_ssm_available():     from mamba_ssm...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaDecoderLayer`

Occurrences: 1

Context: ...nfig.num_hidden_layers* layers. Each layer is a [`ZambaDecoderLayer`]      Args:         config: ZambaConfig     """ ...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaForCausalLM`

Occurrences: 4

Context: ...ForCausalLM with Jamba->Zamba, JAMBA->ZAMBA class ZambaForCausalLM(ZambaPreTrainedModel, GenerationMixin):     _tied...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`ZambaForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaHybridDynamicCache`

Occurrences: 18

Context: ..._key_value_heads * n_rep, slen, head_dim)   class ZambaHybridDynamicCache:     """     A dynamic cache that can handle both...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaHybridLayer`

Occurrences: 2

Context: ...past_key_values,)          return outputs   class ZambaHybridLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaMLP`

Occurrences: 2

Context: ...ling_mistral.MistralMLP with Mistral->Zamba class ZambaMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaMambaDecoderLayer`

Occurrences: 4

Context: ...lf_attn_weights,)          return outputs   class ZambaMambaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaMambaMixer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class ZambaMambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaModel`

Occurrences: 4

Context: ...     init.ones_(module.D)   @auto_docstring class ZambaModel(ZambaPreTrainedModel):     """     Transformer de...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaPreTrainedModel`

Occurrences: 5

Context: ...     return layer_outputs   @auto_docstring class ZambaPreTrainedModel(PreTrainedModel):     config: ZambaConfig     bas...

[View in documentation](modeling_zamba.py_docs.md)

### `ZambaRMSNorm`

Occurrences: 6

Context: ...deling_llama.LlamaRMSNorm with Llama->Zamba class ZambaRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_zamba.py_docs.md)

### `__init__`

Occurrences: 21

Context: ...ama->Zamba class ZambaRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_zamba.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...or _ in range(config.num_hidden_layers)]      def __len__(self):         return len(self.key_cache)      # ...

[View in documentation](modeling_zamba.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         std = self.config.initiali...

[View in documentation](modeling_zamba.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(attention_mask, inputs_embeds, cache_position)   ...

[View in documentation](modeling_zamba.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_zamba.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...ion_mask, inputs_embeds, cache_position)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_zamba.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_zamba.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...* -0.5         self.is_causal = True         self.attention_dropout = config.attention_dropout          self.q_proj =...

[View in documentation](modeling_zamba.py_docs.md)

### `attention_head_dim`

Occurrences: 1

Context: ...ention_hidden_size         self.head_dim = config.attention_head_dim         self.num_key_value_groups = config.num_at...

[View in documentation](modeling_zamba.py_docs.md)

### `attention_hidden_size`

Occurrences: 8

Context: ...MistralAttention:     The input dimension here is attention_hidden_size = 2 * hidden_size, and head_dim = attention_hidde...

[View in documentation](modeling_zamba.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ate(key_states, value_states, layer_idx)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_zamba.py_docs.md)

### `attention_mask`

Occurrences: 68

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_zamba.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_zamba.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_zamba.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from ...utils.import_utils import is_cau...

[View in documentation](modeling_zamba.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: ZambaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_zamba.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_zamba.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modeling_zamba.py_docs.md)

### `beam_idx`

Occurrences: 5

Context: ...icCache.reorder_cache     def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modeling_zamba.py_docs.md)

### `cache_kwargs`

Occurrences: 1

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modeling_zamba.py_docs.md)

### `cache_params`

Occurrences: 24

Context: ...rward(         self, hidden_states: torch.Tensor, cache_params: ZambaHybridDynamicCache = None, attention_mask=N...

[View in documentation](modeling_zamba.py_docs.md)

### `cache_position`

Occurrences: 33

Context: ...             (see `past_key_values`).             cache_position (`torch.LongTensor` of shape `(sequence_length)`,...

[View in documentation](modeling_zamba.py_docs.md)

### `cache_shape`

Occurrences: 2

Context: ...ce=device, dtype=dtype)             ]             cache_shape = (                 batch_size,                 s...

[View in documentation](modeling_zamba.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_zamba.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ..., None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modeling_zamba.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 5

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modeling_zamba.py_docs.md)

### `causal_mask`

Occurrences: 22

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_zamba.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_zamba.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nse. """PyTorch Zamba model."""  import math from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modeling_zamba.py_docs.md)

### `configuration_zamba`

Occurrences: 1

Context: ...al_conv1d_available, is_mamba_ssm_available from .configuration_zamba import ZambaConfig   if is_mamba_ssm_available():...

[View in documentation](modeling_zamba.py_docs.md)

### `contextualized_states`

Occurrences: 5

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modeling_zamba.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...sm_state_size = config.mamba_d_state         self.conv_kernel_size = config.mamba_d_conv         self.n_mamba_heads ...

[View in documentation](modeling_zamba.py_docs.md)

### `conv_state`

Occurrences: 8

Context: ...e[0] == batch_size             ):                 conv_state = cache_params.conv_states[self.layer_idx]       ...

[View in documentation](modeling_zamba.py_docs.md)

### `conv_states`

Occurrences: 16

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modeling_zamba.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: ... # 2. Convolution sequence transformation         conv_weights = self.conv1d.weight.view(self.conv1d.weight.size...

[View in documentation](modeling_zamba.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...alse` in the model config"             )      def cuda_kernels_forward(         self, hidden_states: torch.Tensor, cache...

[View in documentation](modeling_zamba.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...       return model_inputs   @auto_docstring(     custom_intro="""     The Zamba Model with a sequence classific...

[View in documentation](modeling_zamba.py_docs.md)

### `d_conv`

Occurrences: 1

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modeling_zamba.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modeling_zamba.py_docs.md)

### `d_state`

Occurrences: 1

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def _...

[View in documentation](modeling_zamba.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_zamba.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_zamba.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_zamba.py_docs.md)

### `delta_softplus`

Occurrences: 1

Context: ...           time_proj_bias[n],                     delta_softplus=True,                     return_last_state=True,...

[View in documentation](modeling_zamba.py_docs.md)

### `different`

Occurrences: 1

Context: ...`self.out_proj`. The pre-activations, coming from different mamba heads, are then concatenated and fed into `...

[View in documentation](modeling_zamba.py_docs.md)

### `discrete_time_step`

Occurrences: 8

Context: ..., self.ssm_state_size], dim=-1         )          discrete_time_step = self.dt_proj_weight[:, None] @ time_step.transp...

[View in documentation](modeling_zamba.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_zamba.py_docs.md)

### `dt_init_std`

Occurrences: 3

Context: ...ule.x_proj_weight, mean=0.0, std=std)             dt_init_std = self.config.mamba_dt_rank**-0.5             ini...

[View in documentation](modeling_zamba.py_docs.md)

### `dt_proj_bias`

Occurrences: 5

Context: .../ self.time_step_rank**0.5         )         self.dt_proj_bias = nn.Parameter(torch.zeros(self.n_mamba_heads, se...

[View in documentation](modeling_zamba.py_docs.md)

### `dt_proj_weight`

Occurrences: 4

Context: ...ime step projection (discretization)         self.dt_proj_weight = nn.Parameter(             (torch.zeros(self.n_m...

[View in documentation](modeling_zamba.py_docs.md)

### `dt_softplus`

Occurrences: 1

Context: ...           time_proj_bias[n],                     dt_softplus=True,                 ).unsqueeze(-1)            ...

[View in documentation](modeling_zamba.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ... return self.key_cache[layer_idx].shape[-2]   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_zamba.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...f previous Mamba layer of shape `(batch, seq_len, embed_dim)`             original_hidden_states (`torch.Floa...

[View in documentation](modeling_zamba.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_zamba.py_docs.md)

### `empty_past_kv`

Occurrences: 4

Context: ...ue cache type, `ZambaHybridDynamicCache`          empty_past_kv = past_key_values is None          # Omit tokens ...

[View in documentation](modeling_zamba.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_zamba.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...= ZambaAttention(config, layer_idx)          self.feed_forward = ZambaMLP(config)         self.input_layernorm =...

[View in documentation](modeling_zamba.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...sk = torch.full((sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=device)         if...

[View in documentation](modeling_zamba.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...tation = config._attn_implementation         self.final_layernorm = ZambaRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_zamba.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_zamba.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = ZambaForCausalLM.from_pretrained("Zyphra/Zamba-7B-v1")         >>> tokenizer = Aut...

[View in documentation](modeling_zamba.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_zamba.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_zamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nv1d_update, mamba_inner_fn) )   logger = logging.get_logger(__name__)   # Copied from transformers.models.lla...

[View in documentation](modeling_zamba.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...ven the selected beam indices."""         if self.get_seq_length() > 0:             for layer_idx in range(len(sel...

[View in documentation](modeling_zamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dden_size, eps=config.rms_norm_eps)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_zamba.py_docs.md)

### `has_previous_state`

Occurrences: 5

Context: ...lock_type = config.layers_block_type         self.has_previous_state = False  # only used by mamba         self.interm...

[View in documentation](modeling_zamba.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_zamba.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_zamba.py_docs.md)

### `hidden_mamba_act`

Occurrences: 2

Context: ... - 1,         )          self.activation = config.hidden_mamba_act         self.act = ACT2FN[config.hidden_mamba_act...

[View in documentation](modeling_zamba.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_zamba.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...s ZambaRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         ZambaRMSNorm is e...

[View in documentation](modeling_zamba.py_docs.md)

### `hidden_states`

Occurrences: 132

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_zamba.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.import_utils import is_causal_conv1d_available, is_mamba_ssm_a...

[View in documentation](modeling_zamba.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...bias         self.conv1d = nn.Conv1d(             in_channels=self.intermediate_size,             out_channels=...

[View in documentation](modeling_zamba.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...ways:     - Added multi-head: the output of `self.in_proj` is split into `self.n_mamba_heads` heads, and ea...

[View in documentation](modeling_zamba.py_docs.md)

### `index_select`

Occurrences: 4

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modeling_zamba.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_zamba.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.initializer_range         super()._init_weights(module)         if ...

[View in documentation](modeling_zamba.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_zamba.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...ed tokens             # Exception 1: when passing input_embeds, input_ids may be missing entries             # E...

[View in documentation](modeling_zamba.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_zamba.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...self.feed_forward = ZambaMLP(config)         self.input_layernorm = ZambaRMSNorm(config.attention_hidden_size, eps=...

[View in documentation](modeling_zamba.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_zamba.py_docs.md)

### `input_states`

Occurrences: 4

Context: ...contextualized_states      def slow_forward(self, input_states, cache_params: ZambaHybridDynamicCache = None, at...

[View in documentation](modeling_zamba.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...    def _update_causal_mask(self, attention_mask, input_tensor, cache_position):         if self.config._attn_im...

[View in documentation](modeling_zamba.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ...Optional[ZambaHybridDynamicCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_zamba.py_docs.md)

### `intermediate_size`

Occurrences: 18

Context: ..._state = False  # only used by mamba         self.intermediate_size = config.mamba_expand * config.hidden_size       ...

[View in documentation](modeling_zamba.py_docs.md)

### `inv_dt`

Occurrences: 2

Context: ...thub.com/pytorch/pytorch/issues/72759             inv_dt = dt + torch.log(-torch.expm1(-dt))             i...

[View in documentation](modeling_zamba.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...caling = (self.head_dim / 2) ** -0.5         self.is_causal = True         self.attention_dropout = config.at...

[View in documentation](modeling_zamba.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...string, logging from ...utils.import_utils import is_causal_conv1d_available, is_mamba_ssm_available from .configuration_zamba...

[View in documentation](modeling_zamba.py_docs.md)

### `is_compileable`

Occurrences: 2

Context: ...of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def __init__(self, config, batch_siz...

[View in documentation](modeling_zamba.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ...sal_conv1d_update, causal_conv1d_fn = None, None  is_fast_path_available = all(     (selective_state_update, selective_sca...

[View in documentation](modeling_zamba.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ...s.import_utils import is_causal_conv1d_available, is_mamba_ssm_available from .configuration_zamba import ZambaConfig   if...

[View in documentation](modeling_zamba.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.attention_hidden_size, config....

[View in documentation](modeling_zamba.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...             bias=self.use_conv_bias,             kernel_size=self.conv_kernel_size,             groups=self.in...

[View in documentation](modeling_zamba.py_docs.md)

### `key_cache`

Occurrences: 17

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modeling_zamba.py_docs.md)

### `key_states`

Occurrences: 12

Context: ...ache.update     def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modeling_zamba.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...    output = BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_zamba.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_zamba.py_docs.md)

### `layer_id`

Occurrences: 4

Context: ...       self._tied_weights_keys = None         for layer_id, layer_type in enumerate(self.layers_block_type):...

[View in documentation](modeling_zamba.py_docs.md)

### `layer_idx`

Occurrences: 70

Context: ...nsor,         value_states: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, An...

[View in documentation](modeling_zamba.py_docs.md)

### `layer_outputs`

Occurrences: 12

Context: ...ence tokens in the sequence.         """          layer_outputs = self.shared_transf(             hidden_states, ...

[View in documentation](modeling_zamba.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_zamba.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...f._tied_weights_keys = None         for layer_id, layer_type in enumerate(self.layers_block_type):            ...

[View in documentation](modeling_zamba.py_docs.md)

### `layers_block_type`

Occurrences: 6

Context: ...         self.is_compileable = False         self.layers_block_type = config.layers_block_type         self.has_previ...

[View in documentation](modeling_zamba.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_zamba.py_docs.md)

### `logits_to_keep`

Occurrences: 5

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_zamba.py_docs.md)

### `loss_fct`

Occurrences: 7

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_zamba.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_conv_bias`

Occurrences: 1

Context: ...n_mamba_heads         self.use_conv_bias = config.mamba_conv_bias         self.use_bias = config.mamba_proj_bias   ...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 2

Context: ...ba_d_state         self.conv_kernel_size = config.mamba_d_conv         self.n_mamba_heads = config.n_mamba_heads...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_d_state`

Occurrences: 2

Context: ....hidden_size         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_size = config.mamba_d_co...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_decoder`

Occurrences: 2

Context: ..._transf         self.linear = linear         self.mamba_decoder = mamba      def forward(         self,         h...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_dt_rank`

Occurrences: 2

Context: ....hidden_size         self.time_step_rank = config.mamba_dt_rank         self.n_mamba_heads = config.n_mamba_heads...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_expand`

Occurrences: 3

Context: ... by mamba         self.intermediate_size = config.mamba_expand * config.hidden_size         self.ssm_state_size ...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_head_dim`

Occurrences: 13

Context: ...n_mamba_heads = config.n_mamba_heads         self.mamba_head_dim = self.intermediate_size // self.n_mamba_heads   ...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_inner_fn`

Occurrences: 4

Context: ...rom mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton....

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_proj_bias`

Occurrences: 1

Context: ...ig.mamba_conv_bias         self.use_bias = config.mamba_proj_bias         self.conv1d = nn.Conv1d(             in_c...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...mbaConfig   if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_f...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_ssm.ops.selective_scan_interface`

Occurrences: 1

Context: ...mbaConfig   if is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from...

[View in documentation](modeling_zamba.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update else:     selective...

[View in documentation](modeling_zamba.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...    if attention_mask.dim() == 2:                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_zamba.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...., :mask_length] = causal_mask[..., :mask_length].masked_fill(padding_mask, min_dtype)          if (           ...

[View in documentation](modeling_zamba.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if not empty_...

[View in documentation](modeling_zamba.py_docs.md)

### `math`

Occurrences: 6

Context: ...r the License. """PyTorch Zamba model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_zamba.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_zamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ..._heads // config.num_key_value_heads         self.max_position_embeddings = config.max_position_embeddings         self.sca...

[View in documentation](modeling_zamba.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...= input_tensor.dtype, input_tensor.device         min_dtype = torch.finfo(dtype).min         sequence_length ...

[View in documentation](modeling_zamba.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...embeds is not None and empty_past_kv:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_jamba`

Occurrences: 4

Context: ...che)      # Copied from transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.update     def u...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ...name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Zamba class ZambaRMSNorm...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_mamba`

Occurrences: 1

Context: ...is module differs from `transformers.models.mamba.modeling_mamba.MambaMixer` in two ways:     - Added multi-head: ...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_mistral`

Occurrences: 2

Context: ...s".      Adapted from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_zamba.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ithPast, SequenceClassifierOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_zamba.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_zamba.py_docs.md)

### `n_mamba_heads`

Occurrences: 23

Context: ...nv_kernel_size = config.mamba_d_conv         self.n_mamba_heads = config.n_mamba_heads         self.conv_states =...

[View in documentation](modeling_zamba.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_zamba.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...dDynamicCache     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_zamba.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_zamba.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_zamba.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modeling_zamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... self._buffers = {}         for i in range(config.num_hidden_layers):             self.conv_states += [              ...

[View in documentation](modeling_zamba.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_zamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_zamba.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = ZambaMod...

[View in documentation](modeling_zamba.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modeling_zamba.py_docs.md)

### `num_logits_to_keep`

Occurrences: 1

Context: ...sk,                 "logits_to_keep": self.config.num_logits_to_keep,                 "cache_position": cache_position...

[View in documentation](modeling_zamba.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_zamba.py_docs.md)

### `original_hidden_states`

Occurrences: 12

Context: ...2 comes from the input being the concatenation of original_hidden_states with the output of the previous (mamba) layer    ...

[View in documentation](modeling_zamba.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...  in_channels=self.intermediate_size,             out_channels=self.intermediate_size,             bias=self.use...

[View in documentation](modeling_zamba.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...Mixer`, up until the pre-activations of     `self.out_proj`. The pre-activations, coming from different mamb...

[View in documentation](modeling_zamba.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...Optional[ZambaHybridDynamicCache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modeling_zamba.py_docs.md)

### `output_hidden_states`

Occurrences: 18

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_zamba.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_zamba.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_zamba.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[..., :mask_length].eq(0.0) * attent...

[View in documentation](modeling_zamba.py_docs.md)

### `past_key_values`

Occurrences: 49

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[ZambaHybridDynamicCache] = None,       ...

[View in documentation](modeling_zamba.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_zamba.py_docs.md)

### `position_ids`

Occurrences: 19

Context: ...ition: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         trans...

[View in documentation](modeling_zamba.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_zamba.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.pre_ff_layernorm = ZambaRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_zamba.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_zamba.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_zamba.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_zamba.py_docs.md)

### `projected_states`

Occurrences: 4

Context: ...= 1          # 1. Gated linear projection         projected_states = self.in_proj(hidden_states).transpose(1, 2)    ...

[View in documentation](modeling_zamba.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ..._dropout = config.attention_dropout          self.q_proj = nn.Linear(config.attention_hidden_size, config....

[View in documentation](modeling_zamba.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ionally, replaced     attn_weights = torch.matmul(query_states, key_states.transpose(2, 3)) / math.sqrt(self.hea...

[View in documentation](modeling_zamba.py_docs.md)

### `reorder_cache`

Occurrences: 2

Context: ...a.modeling_jamba.HybridMambaAttentionDynamicCache.reorder_cache     def reorder_cache(self, beam_idx: torch.LongT...

[View in documentation](modeling_zamba.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_zamba.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_zamba.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_zamba.py_docs.md)

### `return_last_state`

Occurrences: 1

Context: ...         delta_softplus=True,                     return_last_state=True,                 )                 scan_outp...

[View in documentation](modeling_zamba.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_zamba.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...aRMSNorm(config.attention_hidden_size, eps=config.rms_norm_eps)         self.pre_ff_layernorm = ZambaRMSNorm(con...

[View in documentation](modeling_zamba.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_zamba.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...ltaB_u[:, :, :, i, :].transpose(0, 1)             scan_output = torch.matmul(ssm_state.transpose(0, 1).to(dtype...

[View in documentation](modeling_zamba.py_docs.md)

### `scan_outputs`

Occurrences: 9

Context: ...f self.dt_proj_bias is not None else None         scan_outputs = torch.empty((batch_size, 0, seq_len), device=hi...

[View in documentation](modeling_zamba.py_docs.md)

### `scan_outputs_`

Occurrences: 4

Context: ...r n in range(self.n_mamba_heads):                 scan_outputs_ = selective_state_update(                     cac...

[View in documentation](modeling_zamba.py_docs.md)

### `selective_scan_fn`

Occurrences: 5

Context: ...s.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from mamba_ssm.ops.triton.selective_state_upd...

[View in documentation](modeling_zamba.py_docs.md)

### `selective_scan_interface`

Occurrences: 1

Context: ... is_mamba_ssm_available():     from mamba_ssm.ops.selective_scan_interface import mamba_inner_fn, selective_scan_fn     from...

[View in documentation](modeling_zamba.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ..., selective_scan_fn     from mamba_ssm.ops.triton.selective_state_update import selective_state_update else:     selective...

[View in documentation](modeling_zamba.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... = None):         super().__init__()         self.self_attn = ZambaAttention(config, layer_idx)          self...

[View in documentation](modeling_zamba.py_docs.md)

### `self_attn_weights`

Occurrences: 6

Context: ...t_layernorm(hidden_states)         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_zamba.py_docs.md)

### `seq_len`

Occurrences: 24

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modeling_zamba.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...: attention mask of size                 `(batch, sequence_length)` where padding elements are indicated by 0.     ...

[View in documentation](modeling_zamba.py_docs.md)

### `shared`

Occurrences: 3

Context: ... # `transformer_hidden_states` is the output from shared transformer + linear layer (see fig. 2 in https:/...

[View in documentation](modeling_zamba.py_docs.md)

### `shared_transf`

Occurrences: 6

Context: ...adientCheckpointingLayer):     def __init__(self, shared_transf: ZambaAttentionDecoderLayer, linear: nn.Linear, m...

[View in documentation](modeling_zamba.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_zamba.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_zamba.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_zamba.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...2))         return contextualized_states      def slow_forward(self, input_states, cache_params: ZambaHybridDyna...

[View in documentation](modeling_zamba.py_docs.md)

### `ssm_parameters`

Occurrences: 4

Context: ....mamba_head_dim, seq_len).transpose(0, 1)         ssm_parameters = (self.x_proj_weight[:, None, :, :] @ hidden_sta...

[View in documentation](modeling_zamba.py_docs.md)

### `ssm_state`

Occurrences: 15

Context: ...scan_outputs_), dim=1)          else:             ssm_state = torch.empty(                 (batch_size, 0, se...

[View in documentation](modeling_zamba.py_docs.md)

### `ssm_state_`

Occurrences: 2

Context: ...lf.n_mamba_heads):                 scan_outputs_, ssm_state_ = selective_scan_fn(                     hidden_s...

[View in documentation](modeling_zamba.py_docs.md)

### `ssm_state_size`

Occurrences: 14

Context: ...ig.mamba_expand * config.hidden_size         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_s...

[View in documentation](modeling_zamba.py_docs.md)

### `ssm_states`

Occurrences: 14

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modeling_zamba.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: ZambaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["ZambaAttentionDe...

[View in documentation](modeling_zamba.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...1]         if cache_position is None:             target_length = sequence_length         else:             targe...

[View in documentation](modeling_zamba.py_docs.md)

### `time_proj_bias`

Occurrences: 3

Context: ...erform the recurrence y ← SSM(A, B, C)(x)         time_proj_bias = self.dt_proj_bias.float() if self.dt_proj_bias ...

[View in documentation](modeling_zamba.py_docs.md)

### `time_step`

Occurrences: 5

Context: ...on         # 3.a. input varying initialization of time_step, B and C          hidden_states = hidden_states.r...

[View in documentation](modeling_zamba.py_docs.md)

### `time_step_floor`

Occurrences: 1

Context: ...ime_step_min)             ).clamp(min=self.config.time_step_floor)             # # Inverse of softplus: https://git...

[View in documentation](modeling_zamba.py_docs.md)

### `time_step_max`

Occurrences: 1

Context: ...head_dim)                 * (math.log(self.config.time_step_max) - math.log(self.config.time_step_min))          ...

[View in documentation](modeling_zamba.py_docs.md)

### `time_step_min`

Occurrences: 2

Context: ...self.config.time_step_max) - math.log(self.config.time_step_min))                 + math.log(self.config.time_ste...

[View in documentation](modeling_zamba.py_docs.md)

### `time_step_rank`

Occurrences: 7

Context: ...ig.mamba_expand * config.hidden_size         self.time_step_rank = config.mamba_dt_rank         self.n_mamba_heads...

[View in documentation](modeling_zamba.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()      def _update_causal_mask(self, attention_ma...

[View in documentation](modeling_zamba.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_zamba.py_docs.md)

### `torch`

Occurrences: 140

Context: ...e from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_zamba.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_zamba.py_docs.md)

### `transformer_hidden_states`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         transformer_hidden_states: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_zamba.py_docs.md)

### `transformer_layers`

Occurrences: 4

Context: ...es = []         self.ssm_states = []         self.transformer_layers = []         self._modules = {}         self._par...

[View in documentation](modeling_zamba.py_docs.md)

### `transformer_outputs`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Lla...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.get_seq_length`

Occurrences: 1

Context: ...select(0, beam_idx.to(device))      # Copied from transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.get_seq_length     def get_seq_length(self, layer_idx: Optional[...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.reorder_cache`

Occurrences: 1

Context: ...], self.value_cache[layer_idx]      # Copied from transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.reorder_cache     def reorder_cache(self, beam_idx: torch.LongT...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.update`

Occurrences: 1

Context: ...    return len(self.key_cache)      # Copied from transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache.update     def update(         self,         key_states:...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.jamba.modeling_jamba.JambaForCausalLM`

Occurrences: 1

Context: ...ype)          return causal_mask   # Adapted from transformers.models.jamba.modeling_jamba.JambaForCausalLM with Jamba->Zamba, JAMBA->ZAMBA class ZambaForCau...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRMSNorm`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Zamba class ZambaRMSNorm(nn.Module): ...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...e)}, eps={self.variance_epsilon}"   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.mistral.modeling_mistral.MistralAttention`

Occurrences: 1

Context: ...nces with Sparse Transformers".      Adapted from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is attention_hidden...

[View in documentation](modeling_zamba.py_docs.md)

### `transformers.models.mistral.modeling_mistral.MistralMLP`

Occurrences: 1

Context: ...s, attention_mask=attention_mask)   # Copied from transformers.models.mistral.modeling_mistral.MistralMLP with Mistral->Zamba class ZambaMLP(nn.Module):   ...

[View in documentation](modeling_zamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_zamba.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_zamba.py_docs.md)

### `update`

Occurrences: 4

Context: ...a.modeling_jamba.HybridMambaAttentionDynamicCache.update     def update(         self,         key_states:...

[View in documentation](modeling_zamba.py_docs.md)

### `use_bias`

Occurrences: 3

Context: ...e_conv_bias = config.mamba_conv_bias         self.use_bias = config.mamba_proj_bias         self.conv1d = nn...

[View in documentation](modeling_zamba.py_docs.md)

### `use_cache`

Occurrences: 39

Context: ...amba_heads, -1, seq_len).transpose(0, 1)          use_cache = isinstance(cache_params, ZambaHybridDynamicCach...

[View in documentation](modeling_zamba.py_docs.md)

### `use_conv_bias`

Occurrences: 3

Context: ...ermediate_size // self.n_mamba_heads         self.use_conv_bias = config.mamba_conv_bias         self.use_bias = ...

[View in documentation](modeling_zamba.py_docs.md)

### `use_fast_kernels`

Occurrences: 2

Context: ...t = ACT2FN[config.hidden_mamba_act]          self.use_fast_kernels = config.use_mamba_kernels          # projection ...

[View in documentation](modeling_zamba.py_docs.md)

### `use_mamba_kernels`

Occurrences: 3

Context: ...amba_act]          self.use_fast_kernels = config.use_mamba_kernels          # projection of the input hidden states ...

[View in documentation](modeling_zamba.py_docs.md)

### `use_precomputed_states`

Occurrences: 3

Context: ...ch_size, seq_len, _ = hidden_states.shape         use_precomputed_states = cache_params is not None and cache_params.has_p...

[View in documentation](modeling_zamba.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_zamba.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.attention_hidden_size, config....

[View in documentation](modeling_zamba.py_docs.md)

### `value_cache`

Occurrences: 11

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modeling_zamba.py_docs.md)

### `value_states`

Occurrences: 9

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modeling_zamba.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_zamba.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_zamba.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modeling_zamba.py_docs.md)

### `x_proj_weight`

Occurrences: 5

Context: ...amba head is processed independently         self.x_proj_weight = nn.Parameter(             torch.zeros(         ...

[View in documentation](modeling_zamba.py_docs.md)

