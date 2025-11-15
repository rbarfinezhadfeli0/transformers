# Keywords: modeling_dbrx.py

**File**: `src/transformers/models/dbrx/modeling_dbrx.py`
**Keywords extracted**: 229

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_dbrx.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_dbrx.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...    ```python         >> from transformers import AutoTokenizer, DbrxForCausalLM          >> model = DbrxForCausa...

[View in documentation](modeling_dbrx.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_dbrx.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class DbrxAttention(nn.Module):     """Modular DBRX attention compone...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxBlock`

Occurrences: 5

Context: ...    return residual_states, hidden_states   class DbrxBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxConfig`

Occurrences: 9

Context: ...heck_model_inputs from .configuration_dbrx import DbrxConfig   class DbrxRotaryEmbedding(nn.Module):     inv_f...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxExpertGLU`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class DbrxExpertGLU(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxExperts`

Occurrences: 2

Context: ...l(expert_w2.t())         return down_proj   class DbrxExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxFFN`

Occurrences: 2

Context: ...dden_states)         return router_logits   class DbrxFFN(nn.Module):     """Modular DBRX MLP/FFN component...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxForCausalLM`

Occurrences: 4

Context: ...0))     return overall_loss * num_experts   class DbrxForCausalLM(DbrxPreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxModel`

Occurrences: 5

Context: ...le.w2, mean=0.0, std=std)   @auto_docstring class DbrxModel(DbrxPreTrainedModel):     """Transformer decoder ...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxNormAttentionNorm`

Occurrences: 2

Context: ...dex, top_k_weights)         return output   class DbrxNormAttentionNorm(nn.Module):     def __init__(self, config: DbrxCo...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxPreTrainedModel`

Occurrences: 4

Context: ...idden_states         return hidden_states   class DbrxPreTrainedModel(PreTrainedModel):     config: DbrxConfig     base...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxRotaryEmbedding`

Occurrences: 2

Context: ...rom .configuration_dbrx import DbrxConfig   class DbrxRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_dbrx.py_docs.md)

### `DbrxRouter`

Occurrences: 2

Context: ...n_hidden_size)         return next_states   class DbrxRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dbrx.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_dbrx.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_dbrx.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_dbrx.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modeling_dbrx.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...Copyright 2024 Databricks Mosaic Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dbrx.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...rop = config.resid_pdrop         self.norm_1 = nn.LayerNorm(config.d_model, bias=False)         self.attn = D...

[View in documentation](modeling_dbrx.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...None,         position_embeddings: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_dbrx.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...model, self.padding_idx)         self.blocks = nn.ModuleList([DbrxBlock(config, layer_idx) for layer_idx in ra...

[View in documentation](modeling_dbrx.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_dbrx.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_dbrx.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_dbrx.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_dbrx.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_dbrx.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_dbrx.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_dbrx.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_dbrx.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: DbrxConfig, device=None):         s...

[View in documentation](modeling_dbrx.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...brxAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module):         super()._init_w...

[View in documentation](modeling_dbrx.py_docs.md)

### `act_fn_name`

Occurrences: 2

Context: ...self.ffn_hidden_size, self.hidden_size))          act_fn_name = config.ffn_act_fn.get("name", "silu")         s...

[View in documentation](modeling_dbrx.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...onfig.ffn_act_fn.get("name", "silu")         self.activation_fn = ACT2FN[act_fn_name]      def forward(         s...

[View in documentation](modeling_dbrx.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_dbrx.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...    attn_config = config.attn_config         self.attention_dropout = attn_config.attn_pdrop         self.clip_qkv = ...

[View in documentation](modeling_dbrx.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_dbrx.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_dbrx.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_dbrx.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_dbrx.py_docs.md)

### `attn_config`

Occurrences: 6

Context: ...q_len         self.layer_idx = layer_idx          attn_config = config.attn_config         self.attention_dropo...

[View in documentation](modeling_dbrx.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_dbrx.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...nfig         self.attention_dropout = attn_config.attn_pdrop         self.clip_qkv = attn_config.clip_qkv     ...

[View in documentation](modeling_dbrx.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_dbrx.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_dbrx.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_dbrx.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: DbrxConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_dbrx.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ts.input_ids, max_length=30)         >> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_dbrx.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_dbrx.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_dbrx.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_dbrx.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_dbrx.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_dbrx.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_dbrx.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from .configuration_dbrx import DbrxConfig   clas...

[View in documentation](modeling_dbrx.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_dbrx.py_docs.md)

### `clip_qkv`

Occurrences: 5

Context: ...ion_dropout = attn_config.attn_pdrop         self.clip_qkv = attn_config.clip_qkv         self.num_key_value...

[View in documentation](modeling_dbrx.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modeling_dbrx.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...nsformer.wte.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_dbrx.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_dbrx.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_dbrx.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_dbrx.py_docs.md)

### `configuration_dbrx`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_dbrx import DbrxConfig   class DbrxRotaryEmbedding(nn....

[View in documentation](modeling_dbrx.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_dbrx.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...config = config         self.hidden_size = config.d_model         self.num_heads = config.n_heads         s...

[View in documentation](modeling_dbrx.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.t...

[View in documentation](modeling_dbrx.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_dbrx.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_dbrx.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.blocks[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_dbrx.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_dbrx.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...intermediate_states = gate_proj * up_proj         down_proj = intermediate_states.matmul(expert_w2.t())      ...

[View in documentation](modeling_dbrx.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_dbrx.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_dbrx.py_docs.md)

### `emb_pdrop`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.emb_pdrop = config.emb_pdrop         self.rotary_emb = Dbrx...

[View in documentation](modeling_dbrx.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...s is not None:             hidden_states *= torch.empty_like(hidden_states).uniform_(                 1.0 - se...

[View in documentation](modeling_dbrx.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_dbrx.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_dbrx.py_docs.md)

### `expert_idx`

Occurrences: 7

Context: ...lf.ffn_hidden_size, self.hidden_size)         for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_dbrx.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...device)         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_dbrx.py_docs.md)

### `ffn_act_fn`

Occurrences: 1

Context: ... self.hidden_size))          act_fn_name = config.ffn_act_fn.get("name", "silu")         self.activation_fn = ...

[View in documentation](modeling_dbrx.py_docs.md)

### `ffn_config`

Occurrences: 7

Context: ..._init__()         self.router = DbrxRouter(config.ffn_config)         self.experts = DbrxExperts(config.ffn_co...

[View in documentation](modeling_dbrx.py_docs.md)

### `ffn_hidden_size`

Occurrences: 12

Context: ...elf.hidden_size = config.hidden_size         self.ffn_hidden_size = config.ffn_hidden_size         self.moe_num_exp...

[View in documentation](modeling_dbrx.py_docs.md)

### `forward`

Occurrences: 11

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_dbrx.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights.     """      ...

[View in documentation](modeling_dbrx.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_dbrx.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...t_w2: torch.Tensor     ) -> torch.Tensor:         gate_proj = x.matmul(expert_w1)         up_proj = x.matmul(...

[View in documentation](modeling_dbrx.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...n_tensors="pt")          >> # Generate         >> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_dbrx.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...del):         self.transformer = decoder      def get_decoder(self) -> DbrxModel:         return self.transform...

[View in documentation](modeling_dbrx.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Embedding:         return self.wte   ...

[View in documentation](modeling_dbrx.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ....transformer.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Linear:         return self.lm_head  ...

[View in documentation](modeling_dbrx.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_dbrx.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ayerNorm(config.d_model, bias=False)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_dbrx.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_dbrx.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          qkv_...

[View in documentation](modeling_dbrx.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads          attention_...

[View in documentation](modeling_dbrx.py_docs.md)

### `hidden_states`

Occurrences: 68

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_dbrx.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...hts[token_idx, idx, None]             next_states.index_add_(0, token_idx, states)          next_states = next...

[View in documentation](modeling_dbrx.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_dbrx.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, DbrxExpertGLU):    ...

[View in documentation](modeling_dbrx.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_dbrx.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_dbrx.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_dbrx.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_dbrx.py_docs.md)

### `intermediate_states`

Occurrences: 2

Context: ...gate_proj = self.activation_fn(gate_proj)         intermediate_states = gate_proj * up_proj         down_proj = interme...

[View in documentation](modeling_dbrx.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...onfig   class DbrxRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_dbrx.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_dbrx.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ....rope_theta = attn_config.rope_theta         self.is_causal = True          self.Wqkv = nn.Linear(           ...

[View in documentation](modeling_dbrx.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_dbrx.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_dbrx.py_docs.md)

### `kv_n_heads`

Occurrences: 1

Context: ...kv         self.num_key_value_heads = attn_config.kv_n_heads         self.num_key_value_groups = self.num_head...

[View in documentation](modeling_dbrx.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_dbrx.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_dbrx.py_docs.md)

### `layer_idx`

Occurrences: 16

Context: ...f __init__(         self,         config,         layer_idx: Optional[int] = None,         **kwargs,     ):  ...

[View in documentation](modeling_dbrx.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_dbrx.py_docs.md)

### `lm_head`

Occurrences: 7

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}     _tp_plan =...

[View in documentation](modeling_dbrx.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_dbrx.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_dbrx.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_dbrx.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_dbrx.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >> tokenizer.batch_decode(generate_id...

[View in documentation](modeling_dbrx.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_dbrx.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...ads         self.max_position_embeddings = config.max_seq_len         self.layer_idx = layer_idx          attn_...

[View in documentation](modeling_dbrx.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_dbrx.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...    qkv_states = self.Wqkv(hidden_states)         min_val = -self.clip_qkv if self.clip_qkv is not None els...

[View in documentation](modeling_dbrx.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dbrx.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_dbrx.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_dbrx.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_dbrx.py_docs.md)

### `modular_dbrx`

Occurrences: 2

Context: ...cally generated from src/transformers/models/dbrx/modular_dbrx.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_dbrx.py_docs.md)

### `moe_jitter_eps`

Occurrences: 5

Context: ...hidden_size = config.ffn_hidden_size         self.moe_jitter_eps = config.moe_jitter_eps         self.layer = nn.L...

[View in documentation](modeling_dbrx.py_docs.md)

### `moe_loss_weight`

Occurrences: 1

Context: ...    self.router_aux_loss_coef = config.ffn_config.moe_loss_weight         self.num_experts = config.ffn_config.moe_...

[View in documentation](modeling_dbrx.py_docs.md)

### `moe_normalize_expert_weights`

Occurrences: 4

Context: ...ts = DbrxExperts(config.ffn_config)          self.moe_normalize_expert_weights = config.ffn_config.moe_normalize_expert_weights ...

[View in documentation](modeling_dbrx.py_docs.md)

### `moe_num_experts`

Occurrences: 8

Context: ...hidden_size = config.ffn_hidden_size         self.moe_num_experts = config.moe_num_experts          self.w1 = nn.Pa...

[View in documentation](modeling_dbrx.py_docs.md)

### `moe_top_k`

Occurrences: 2

Context: ...rt_weights         self.top_k = config.ffn_config.moe_top_k      def route_tokens_to_experts(self, router_log...

[View in documentation](modeling_dbrx.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ... = config.d_model         self.num_heads = config.n_heads         self.head_dim = self.hidden_size // self....

[View in documentation](modeling_dbrx.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.n_layers)])         self.norm_f = nn.LayerNorm(config.d_mo...

[View in documentation](modeling_dbrx.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_dbrx.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...self.lm_head      def set_output_embeddings(self, new_embeddings: nn.Linear):         self.lm_head = new_embedding...

[View in documentation](modeling_dbrx.py_docs.md)

### `next_states`

Occurrences: 5

Context: ...states.reshape(-1, self.ffn_hidden_size)          next_states = torch.zeros_like(hidden_states, dtype=hidden_st...

[View in documentation](modeling_dbrx.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_dbrx.py_docs.md)

### `norm_attn_norm`

Occurrences: 2

Context: ...p         self.layer_idx = layer_idx         self.norm_attn_norm = DbrxNormAttentionNorm(             config=confi...

[View in documentation](modeling_dbrx.py_docs.md)

### `norm_f`

Occurrences: 2

Context: ...ayer_idx in range(config.n_layers)])         self.norm_f = nn.LayerNorm(config.d_model, bias=False)       ...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=self.num_experts)             expert_mask = exper...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_experts`

Occurrences: 13

Context: ...hidden_size = config.ffn_hidden_size         self.num_experts = config.moe_num_experts      def forward(       ...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ... = config.ffn_config.moe_num_experts         self.num_experts_per_tok = config.ffn_config.moe_top_k         self.post_i...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...   self.hidden_size = config.d_model         self.num_heads = config.n_heads         self.head_dim = self.hid...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...     """Transformer decoder consisting of *config.num_hidden_layers*. Each layer is a [`DbrxBlock`] layer.      Args:...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_dbrx.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_dbrx.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=self.num_experts)       ...

[View in documentation](modeling_dbrx.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_dbrx.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_dbrx.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ... self.head_dim, bias=False         )         self.out_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_dbrx.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_dbrx.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_dbrx.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_dbrx.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_dbrx.py_docs.md)

### `past_key_values`

Occurrences: 26

Context: ...dings: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_dbrx.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_dbrx.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_embeddings: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_dbrx.py_docs.md)

### `position_ids`

Occurrences: 22

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_dbrx.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_dbrx.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Embed...

[View in documentation](modeling_dbrx.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_dbrx.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_dbrx.py_docs.md)

### `qkv_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          qkv_states = self.Wqkv(hidden_states)         min_val = -sel...

[View in documentation](modeling_dbrx.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...es.clamp(min=min_val, max=self.clip_qkv)          query_states, key_states, value_states = qkv_states.split(    ...

[View in documentation](modeling_dbrx.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: DbrxConfig, devi...

[View in documentation](modeling_dbrx.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_dbrx.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_dbrx.py_docs.md)

### `resid_pdrop`

Occurrences: 6

Context: ...)         self.layer_idx = layer_idx         self.resid_pdrop = config.resid_pdrop         self.norm_1 = nn.Lay...

[View in documentation](modeling_dbrx.py_docs.md)

### `resid_states`

Occurrences: 2

Context: ...or] = None,         **kwargs: Any,     ):         resid_states, hidden_states = self.norm_attn_norm(            ...

[View in documentation](modeling_dbrx.py_docs.md)

### `residual_states`

Occurrences: 4

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         residual_states = hidden_states         hidden_states = self.norm...

[View in documentation](modeling_dbrx.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...alk to me?"         >> inputs = tokenizer(prompt, return_tensors="pt")          >> # Generate         >> generate_...

[View in documentation](modeling_dbrx.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_dbrx.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_dbrx.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_dbrx.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_dbrx.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...   self.emb_pdrop = config.emb_pdrop         self.rotary_emb = DbrxRotaryEmbedding(config)         self.wte = ...

[View in documentation](modeling_dbrx.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_dbrx.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...self.top_k = config.ffn_config.moe_top_k      def route_tokens_to_experts(self, router_logits):         router_logits = tor...

[View in documentation](modeling_dbrx.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 2

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.ffn_config.moe_loss_weight         self....

[View in documentation](modeling_dbrx.py_docs.md)

### `router_indices`

Occurrences: 2

Context: ...pe=router_logits.dtype)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=-1)  ...

[View in documentation](modeling_dbrx.py_docs.md)

### `router_logits`

Occurrences: 12

Context: ..._states.view(-1, hidden_states.shape[-1])         router_logits = self.layer(hidden_states)         return router...

[View in documentation](modeling_dbrx.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_dbrx.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_dbrx.py_docs.md)

### `router_top_value`

Occurrences: 5

Context: ...logits, dim=1, dtype=router_logits.dtype)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_dbrx.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modeling_dbrx.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_dbrx.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_dbrx.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...layers tensors of             shape [batch_size X sequence_length, num_experts].         num_experts:             N...

[View in documentation](modeling_dbrx.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ...):         self.lm_head = new_embeddings      def set_decoder(self, decoder: DbrxModel):         self.transform...

[View in documentation](modeling_dbrx.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...-> nn.Embedding:         return self.wte      def set_input_embeddings(self, value: nn.Embedding):         self.wte = va...

[View in documentation](modeling_dbrx.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...> nn.Linear:         return self.lm_head      def set_output_embeddings(self, new_embeddings: nn.Linear):         self.lm...

[View in documentation](modeling_dbrx.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...)         >> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_dbrx.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_dbrx.py_docs.md)

### `split_expert_shape`

Occurrences: 4

Context: ...ert_mask.sum(dim=(-1, -2)), 0).nonzero()          split_expert_shape = (-1, self.ffn_hidden_size, self.hidden_size)   ...

[View in documentation](modeling_dbrx.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...xConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["DbrxBlock"]     ...

[View in documentation](modeling_dbrx.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ...       with torch.no_grad():                 idx, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_dbrx.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_dbrx.py_docs.md)

### `top_k`

Occurrences: 7

Context: ..._config.moe_normalize_expert_weights         self.top_k = config.ffn_config.moe_top_k      def route_toke...

[View in documentation](modeling_dbrx.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_dbrx.py_docs.md)

### `top_k_weights`

Occurrences: 4

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         bat...

[View in documentation](modeling_dbrx.py_docs.md)

### `torch`

Occurrences: 108

Context: ...e from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_dbrx.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/dbrx/modular_dbrx.py. #               Do N...

[View in documentation](modeling_dbrx.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_dbrx.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_dbrx.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...:         gate_proj = x.matmul(expert_w1)         up_proj = x.matmul(expert_v1)         gate_proj = self.ac...

[View in documentation](modeling_dbrx.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_dbrx.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_dbrx.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size         self.emb_pdrop = conf...

[View in documentation](modeling_dbrx.py_docs.md)

### `with`

Occurrences: 15

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_dbrx.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...elf.ffn_hidden_size)          next_states = torch.zeros_like(hidden_states, dtype=hidden_states.dtype, device=...

[View in documentation](modeling_dbrx.py_docs.md)

