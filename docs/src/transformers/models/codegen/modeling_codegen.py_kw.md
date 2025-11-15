# Keywords: modeling_codegen.py

**File**: `src/transformers/models/codegen/modeling_codegen.py`
**Keywords extracted**: 178

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_codegen.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_codegen.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_utils im...

[View in documentation](modeling_codegen.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_codegen.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGen`

Occurrences: 5

Context: ...s and # limitations under the License. """PyTorch CodeGen model."""  from typing import Optional, Union  im...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenAttention`

Occurrences: 2

Context: ...* cos) + (rotate_every_two(tensor) * sin)   class CodeGenAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenBlock`

Occurrences: 3

Context: ....modeling_gptj.GPTJBlock with GPTJ->CodeGen class CodeGenBlock(GradientCheckpointingLayer):     # Ignore copy   ...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenConfig`

Occurrences: 2

Context: ...    logging, ) from .configuration_codegen import CodeGenConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenForCausalLM`

Occurrences: 2

Context: ... a language modeling head on top.     """ ) class CodeGenForCausalLM(CodeGenPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenMLP`

Occurrences: 2

Context: ...tj.modeling_gptj.GPTJMLP with GPTJ->CodeGen class CodeGenMLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenModel`

Occurrences: 3

Context: ..._compile_fullgraph = True   @auto_docstring class CodeGenModel(CodeGenPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_codegen.py_docs.md)

### `CodeGenPreTrainedModel`

Occurrences: 4

Context: ...dden_states, attn_weights   @auto_docstring class CodeGenPreTrainedModel(PreTrainedModel):     config: CodeGenConfig     b...

[View in documentation](modeling_codegen.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_codegen.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...      self,         hidden_states: Optional[torch.FloatTensor],         layer_past: Optional[Cache] = None,    ...

[View in documentation](modeling_codegen.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_codegen.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_codegen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2022 Salesforce authors, The EleutherAI, and HuggingFace Teams. All rights reserved. # # Licensed under th...

[View in documentation](modeling_codegen.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...one else 4 * config.n_embd         self.ln_1 = nn.LayerNorm(config.n_embd, eps=config.layer_norm_epsilon)    ...

[View in documentation](modeling_codegen.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = Fals...

[View in documentation](modeling_codegen.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([CodeGenBlock(config, layer_idx=i) for i in range...

[View in documentation](modeling_codegen.py_docs.md)

### `Optional`

Occurrences: 41

Context: ... """PyTorch CodeGen model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_codegen.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     is...

[View in documentation](modeling_codegen.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CodeGen model."""  from typing import Optional, U...

[View in documentation](modeling_codegen.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ention_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_codegen.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...sin)   class CodeGenAttention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__...

[View in documentation](modeling_codegen.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...,)         return tensor.view(new_shape)      def _attn(         self,         query,         key,       ...

[View in documentation](modeling_codegen.py_docs.md)

### `_merge_heads`

Occurrences: 2

Context: ...aped.shape[-1:])         return reshaped      def _merge_heads(self, tensor, num_attention_heads, attn_head_size...

[View in documentation](modeling_codegen.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_codegen.py_docs.md)

### `_split_heads`

Occurrences: 4

Context: ...l_positions(max_positions, pos_embd_dim)      def _split_heads(self, x, n_head, dim_head, mp_num):         resha...

[View in documentation](modeling_codegen.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_codegen.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ize, embed_dim)          self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(config.resid_p...

[View in documentation](modeling_codegen.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_codegen.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...(-1, seq_length, hidden_states.size(-1))          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_codegen.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 6

Context: ...opied from transformers.models.gptj.modeling_gptj.apply_rotary_pos_emb def apply_rotary_pos_emb(tensor: torch.Tensor, si...

[View in documentation](modeling_codegen.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ...       query,         key,         value,         attention_mask=None,     ):         # Keep the attention weights...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...ons = config.max_position_embeddings         self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resi...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_head_size`

Occurrences: 3

Context: ...f _merge_heads(self, tensor, num_attention_heads, attn_head_size):         """         Merges attn_head_size dim a...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights = self.attn_dropout(attn_weights)          attn_output = torch.matmul(attn_weights, value)          retu...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ... hidden_states = self.ln_1(hidden_states)         attn_outputs, attn_weights = self.attn(             hidden_sta...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...ngs         self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.r...

[View in documentation](modeling_codegen.py_docs.md)

### `attn_weights`

Occurrences: 16

Context: ...t32)         key = key.to(torch.float32)          attn_weights = torch.matmul(query, key.transpose(-1, -2))     ...

[View in documentation](modeling_codegen.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     is_torch_flex_attn_available,     logging, )...

[View in documentation](modeling_codegen.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: CodeGenConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_codegen.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...    inputs_embeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_dim)`, *optional*):     ...

[View in documentation](modeling_codegen.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...38         if layer_past is not None:             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modeling_codegen.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_codegen.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_codegen.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...       if attention_mask is not None:             causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_codegen.py_docs.md)

### `configuration_codegen`

Occurrences: 1

Context: ...s_torch_flex_attn_available,     logging, ) from .configuration_codegen import CodeGenConfig   if is_torch_flex_attn_avai...

[View in documentation](modeling_codegen.py_docs.md)

### `create_sinusoidal_positions`

Occurrences: 3

Context: ...opied from transformers.models.gptj.modeling_gptj.create_sinusoidal_positions def create_sinusoidal_positions(num_pos: int, dim...

[View in documentation](modeling_codegen.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     The CodeGen Model transformer with a lang...

[View in documentation](modeling_codegen.py_docs.md)

### `dim_head`

Occurrences: 2

Context: ..._embd_dim)      def _split_heads(self, x, n_head, dim_head, mp_num):         reshaped = x.reshape(x.shape[:-...

[View in documentation](modeling_codegen.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ....embed_dim)         self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([CodeGenBlock(con...

[View in documentation](modeling_codegen.py_docs.md)

### `embed_dim`

Occurrences: 18

Context: ...creating this class."             )          self.embed_dim = config.hidden_size         self.num_attention_h...

[View in documentation](modeling_codegen.py_docs.md)

### `embed_positions`

Occurrences: 9

Context: ... = self.rotary_dim or self.embed_dim         self.embed_positions = create_sinusoidal_positions(max_positions, pos_...

[View in documentation](modeling_codegen.py_docs.md)

### `fc_in`

Occurrences: 2

Context: ...)         embed_dim = config.n_embd          self.fc_in = nn.Linear(embed_dim, intermediate_size)        ...

[View in documentation](modeling_codegen.py_docs.md)

### `fc_out`

Occurrences: 2

Context: ...Linear(embed_dim, intermediate_size)         self.fc_out = nn.Linear(intermediate_size, embed_dim)        ...

[View in documentation](modeling_codegen.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... cache_position=cache_position,         )         feed_forward_hidden_states = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modeling_codegen.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_codegen.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_codegen.py_docs.md)

### `forward`

Occurrences: 9

Context: ...will "                 "lead to errors during the forward call if caching is used. Please make sure to prov...

[View in documentation](modeling_codegen.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...sor(self.head_dim, dtype=torch.float32)).to(torch.get_default_dtype())         self.qkv_proj = nn.Linear(self.embed_d...

[View in documentation](modeling_codegen.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_codegen.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # Copied from transformers.models.gpt...

[View in documentation](modeling_codegen.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_codegen.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_codegen.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._ctx // config.num_attention_heads)          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_codegen.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...n_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_attention_heads     ...

[View in documentation](modeling_codegen.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_dim)`, *optional*):             Optionally, instead o...

[View in documentation](modeling_codegen.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...."             )          self.embed_dim = config.hidden_size         self.num_attention_heads = config.num_att...

[View in documentation](modeling_codegen.py_docs.md)

### `hidden_states`

Occurrences: 43

Context: ...n_weights      def forward(         self,         hidden_states: Optional[torch.FloatTensor],         layer_past:...

[View in documentation](modeling_codegen.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...yer_idx=None):         super().__init__()         inner_dim = config.n_inner if config.n_inner is not None el...

[View in documentation](modeling_codegen.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_codegen.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_codegen.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_codegen.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...ass CodeGenMLP(nn.Module):     def __init__(self, intermediate_size, config):  # in MLP: intermediate_size= 4 * embed...

[View in documentation](modeling_codegen.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...ions(num_pos: int, dim: int) -> torch.Tensor:     inv_freq = 1.0 / (10000 ** (torch.arange(0, dim, 2, dtype=...

[View in documentation](modeling_codegen.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_codegen.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_codegen.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...el from ...utils import (     auto_docstring,     is_torch_flex_attn_available,     logging, ) from .configuration_codegen impor...

[View in documentation](modeling_codegen.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_codegen.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ...rot = key[:, :, :, : self.rotary_dim]             k_pass = key[:, :, :, self.rotary_dim :]              q_...

[View in documentation](modeling_codegen.py_docs.md)

### `k_rot`

Occurrences: 5

Context: ...      if self.rotary_dim is not None:             k_rot = key[:, :, :, : self.rotary_dim]             k_p...

[View in documentation](modeling_codegen.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_codegen.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_codegen.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()          max_po...

[View in documentation](modeling_codegen.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...elf.ln_1 = nn.LayerNorm(config.n_embd, eps=config.layer_norm_epsilon)         self.attn = CodeGenAttention(config, lay...

[View in documentation](modeling_codegen.py_docs.md)

### `layer_past`

Occurrences: 7

Context: ...dden_states: Optional[torch.FloatTensor],         layer_past: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_codegen.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_codegen.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...=i) for i in range(config.n_layer)])         self.ln_f = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_codegen.py_docs.md)

### `local_dim`

Occurrences: 2

Context: ...v.reshape(qkv.shape[:-1] + (mp_num, -1))          local_dim = self.head_dim * self.num_attention_heads // mp_...

[View in documentation](modeling_codegen.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_codegen.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_codegen.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_codegen.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_codegen.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_codegen.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...uper().__init__()          max_positions = config.max_position_embeddings         self.attn_dropout = nn.Dropout(config.att...

[View in documentation](modeling_codegen.py_docs.md)

### `max_positions`

Occurrences: 2

Context: ...er_idx=None):         super().__init__()          max_positions = config.max_position_embeddings         self.att...

[View in documentation](modeling_codegen.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_codegen.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_codegen.py_docs.md)

### `modeling_codegen`

Occurrences: 1

Context: ...cd4132c0fdeabf4bfc2/codegen1/jaxformer/hf/codegen/modeling_codegen.py#L38         if layer_past is not None:        ...

[View in documentation](modeling_codegen.py_docs.md)

### `modeling_gptj`

Occurrences: 7

Context: ..._name__)   # Copied from transformers.models.gptj.modeling_gptj.create_sinusoidal_positions def create_sinusoidal...

[View in documentation](modeling_codegen.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_codegen.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_codegen.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_codegen.py_docs.md)

### `mp_num`

Occurrences: 11

Context: ...      def _split_heads(self, x, n_head, dim_head, mp_num):         reshaped = x.reshape(x.shape[:-1] + (n_...

[View in documentation](modeling_codegen.py_docs.md)

### `n_ctx`

Occurrences: 2

Context: ...es attn_head_size dim and num_attn_heads dim into n_ctx         """         if len(tensor.shape) == 5:   ...

[View in documentation](modeling_codegen.py_docs.md)

### `n_embd`

Occurrences: 5

Context: ...    super().__init__()         embed_dim = config.n_embd          self.fc_in = nn.Linear(embed_dim, interm...

[View in documentation](modeling_codegen.py_docs.md)

### `n_head`

Occurrences: 2

Context: ...ons, pos_embd_dim)      def _split_heads(self, x, n_head, dim_head, mp_num):         reshaped = x.reshape(...

[View in documentation](modeling_codegen.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...    super().__init__()         inner_dim = config.n_inner if config.n_inner is not None else 4 * config.n_e...

[View in documentation](modeling_codegen.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...nBlock(config, layer_idx=i) for i in range(config.n_layer)])         self.ln_f = nn.LayerNorm(self.embed_di...

[View in documentation](modeling_codegen.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      @auto_do...

[View in documentation](modeling_codegen.py_docs.md)

### `new_shape`

Occurrences: 2

Context: ... of [4, 5], but is: {len(tensor.shape)}")         new_shape = tensor.size()[:-2] + (num_attention_heads * att...

[View in documentation](modeling_codegen.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ... self.embed_dim = config.hidden_size         self.num_attention_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_codegen.py_docs.md)

### `num_attn_heads`

Occurrences: 1

Context: ...        """         Merges attn_head_size dim and num_attn_heads dim into n_ctx         """         if len(tensor....

[View in documentation](modeling_codegen.py_docs.md)

### `num_pos`

Occurrences: 2

Context: ...usoidal_positions def create_sinusoidal_positions(num_pos: int, dim: int) -> torch.Tensor:     inv_freq = 1...

[View in documentation](modeling_codegen.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...im, self.embed_dim * 3, bias=False)          self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_codegen.py_docs.md)

### `output_attentions`

Occurrences: 20

Context: ...       use_cache: Optional[bool] = False,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_codegen.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_codegen.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ... hidden_states = self.drop(hidden_states)         output_shape = (-1, seq_length, hidden_states.size(-1))       ...

[View in documentation](modeling_codegen.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_codegen.py_docs.md)

### `partial_rotation_size`

Occurrences: 1

Context: ...sin,                 "cos": cos,                 "partial_rotation_size": self.rotary_dim,                 "cache_positio...

[View in documentation](modeling_codegen.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ...CodeGenBlock"]     _skip_keys_device_placement = "past_key_values"     _can_compile_fullgraph = True   @auto_docstr...

[View in documentation](modeling_codegen.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_codegen.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...1]         if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_codegen.py_docs.md)

### `pos_embd_dim`

Occurrences: 2

Context: ...      self.rotary_dim = config.rotary_dim         pos_embd_dim = self.rotary_dim or self.embed_dim         self....

[View in documentation](modeling_codegen.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...mask: Optional[torch.FloatTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modeling_codegen.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_codegen.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...t = query[:, :, :, : self.rotary_dim]             q_pass = query[:, :, :, self.rotary_dim :]              ...

[View in documentation](modeling_codegen.py_docs.md)

### `q_rot`

Occurrences: 4

Context: ...ss = key[:, :, :, self.rotary_dim :]              q_rot = query[:, :, :, : self.rotary_dim]             q...

[View in documentation](modeling_codegen.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...at32)).to(torch.get_default_dtype())         self.qkv_proj = nn.Linear(self.embed_dim, self.embed_dim * 3, b...

[View in documentation](modeling_codegen.py_docs.md)

### `qkv_split`

Occurrences: 2

Context: ... forward pass agnostic         mp_num = 4         qkv_split = qkv.reshape(qkv.shape[:-1] + (mp_num, -1))     ...

[View in documentation](modeling_codegen.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_codegen.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...s: torch.Tensor) -> torch.Tensor:     sin = torch.repeat_interleave(sin[:, :, None, :], 2, 3)     cos = torch.repeat_...

[View in documentation](modeling_codegen.py_docs.md)

### `resid_dropout`

Occurrences: 2

Context: ...pout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.resid_pdrop)         self.lay...

[View in documentation](modeling_codegen.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...p)         self.resid_dropout = nn.Dropout(config.resid_pdrop)         self.layer_idx = layer_idx         if la...

[View in documentation](modeling_codegen.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_codegen.py_docs.md)

### `rotary_dim`

Occurrences: 11

Context: ...bed_dim, self.embed_dim, bias=False)         self.rotary_dim = config.rotary_dim         pos_embd_dim = self.r...

[View in documentation](modeling_codegen.py_docs.md)

### `rotate_every_two`

Occurrences: 3

Context: ...opied from transformers.models.gptj.modeling_gptj.rotate_every_two def rotate_every_two(x: torch.Tensor) -> torch.Te...

[View in documentation](modeling_codegen.py_docs.md)

### `scale_attn`

Occurrences: 2

Context: ...um_attention_heads})."             )         self.scale_attn = torch.sqrt(torch.tensor(self.head_dim, dtype=to...

[View in documentation](modeling_codegen.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_codegen.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...alues = DynamicCache(config=self.config)          seq_length = inputs_embeds.shape[1]         if cache_positio...

[View in documentation](modeling_codegen.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_dim)`, *optional*):             Optionall...

[View in documentation](modeling_codegen.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_codegen.py_docs.md)

### `sinusoid_inp`

Occurrences: 3

Context: ....arange(0, dim, 2, dtype=torch.int64) / dim))     sinusoid_inp = torch.einsum("i , j -> i j", torch.arange(num_p...

[View in documentation](modeling_codegen.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_codegen.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["CodeGenBlock"]  ...

[View in documentation](modeling_codegen.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_codegen.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...= token_type_ids.view(-1, seq_length)             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_codegen.py_docs.md)

### `token_type_ids`

Occurrences: 8

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_codegen.py_docs.md)

### `torch`

Occurrences: 86

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_codegen.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_codegen.py_docs.md)

### `transformer_outputs`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJBlock`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.gptj.modeling_gptj.GPTJBlock with GPTJ->CodeGen class CodeGenBlock(GradientChe...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.gptj.modeling_gptj.GPTJMLP with GPTJ->CodeGen class CodeGenMLP(nn.Module):  ...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...all_self_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.apply_rotary_pos_emb`

Occurrences: 1

Context: ...rrange(x, '... d j -> ... (d j)')   # Copied from transformers.models.gptj.modeling_gptj.apply_rotary_pos_emb def apply_rotary_pos_emb(tensor: torch.Tensor, si...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.create_sinusoidal_positions`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.gptj.modeling_gptj.create_sinusoidal_positions def create_sinusoidal_positions(num_pos: int, dim...

[View in documentation](modeling_codegen.py_docs.md)

### `transformers.models.gptj.modeling_gptj.rotate_every_two`

Occurrences: 1

Context: ... torch.cos(sinusoid_inp)), dim=1)   # Copied from transformers.models.gptj.modeling_gptj.rotate_every_two def rotate_every_two(x: torch.Tensor) -> torch.Te...

[View in documentation](modeling_codegen.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch CodeGen model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_codegen.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ...n_ids: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_codegen.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_codegen.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_codegen.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...      self.embed_dim = config.n_embd         self.vocab_size = config.vocab_size         self.wte = nn.Embeddi...

[View in documentation](modeling_codegen.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_codegen.py_docs.md)

