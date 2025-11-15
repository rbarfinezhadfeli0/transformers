# Keywords: modeling_gptj.py

**File**: `src/transformers/models/gptj/modeling_gptj.py`
**Keywords extracted**: 216

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_gptj.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import fla...

[View in documentation](modeling_gptj.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_gptj.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast,     QuestionAnswerin...

[View in documentation](modeling_gptj.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_gptj.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_gptj.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_gptj.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_gptj.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...rward(         self,         hidden_states: torch.FloatTensor,         layer_past: Optional[Cache] = None,     ...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJAttention`

Occurrences: 4

Context: ...* cos) + (rotate_every_two(tensor) * sin)   class GPTJAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class GPTJBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJConfig`

Occurrences: 2

Context: ...vailable, logging from .configuration_gptj import GPTJConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJFlashAttention2`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class GPTJFlashAttention2(GPTJAttention):     """     GPTJ flash attention ...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJForCausalLM`

Occurrences: 2

Context: ... a language modeling head on top.     """ ) class GPTJForCausalLM(GPTJPreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPTJForQuestionAnswering(GPTJPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`GPTJForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJMLP`

Occurrences: 2

Context: ...lash_attention_2": GPTJFlashAttention2, }   class GPTJMLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJModel`

Occurrences: 5

Context: ...buffer_assignment = False   @auto_docstring class GPTJModel(GPTJPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_gptj.py_docs.md)

### `GPTJPreTrainedModel`

Occurrences: 6

Context: ...dden_states, attn_weights   @auto_docstring class GPTJPreTrainedModel(PreTrainedModel):     config: GPTJConfig     base...

[View in documentation](modeling_gptj.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_gptj.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_gptj.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2021 The EleutherAI and HuggingFace Teams. All rights reserved. # # Licensed under th...

[View in documentation](modeling_gptj.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...one else 4 * config.n_embd         self.ln_1 = nn.LayerNorm(config.n_embd, eps=config.layer_norm_epsilon)    ...

[View in documentation](modeling_gptj.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (LlamaRMSNorm handles it corre...

[View in documentation](modeling_gptj.py_docs.md)

### `LongTensor`

Occurrences: 26

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = Fals...

[View in documentation](modeling_gptj.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([GPTJBlock(config, layer_idx=i) for i in range(co...

[View in documentation](modeling_gptj.py_docs.md)

### `Optional`

Occurrences: 68

Context: ...e. """PyTorch GPT-J model."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_gptj.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...erOutputWithPast, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_torch_fle...

[View in documentation](modeling_gptj.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GPT-J model."""  from typing import Optional, Uni...

[View in documentation](modeling_gptj.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...elOutputWithPast,     CausalLMOutputWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast, ) from ......

[View in documentation](modeling_gptj.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_gptj.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...utWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_gptj.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ention_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_gptj.py_docs.md)

### `__init__`

Occurrences: 16

Context: ... * sin)   class GPTJAttention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__...

[View in documentation](modeling_gptj.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...,)         return tensor.view(new_shape)      def _attn(         self,         query,         key,       ...

[View in documentation](modeling_gptj.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward   logger = logging.get_logger(__name__)   def cre...

[View in documentation](modeling_gptj.py_docs.md)

### `_get_embed_positions`

Occurrences: 3

Context: ...        return attn_output, attn_weights      def _get_embed_positions(self, position_ids):         embed_positions = se...

[View in documentation](modeling_gptj.py_docs.md)

### `_merge_heads`

Occurrences: 2

Context: ...of [4, 5], but is: {len(tensor.shape)}")      def _merge_heads(self, tensor, num_attention_heads, attn_head_size...

[View in documentation](modeling_gptj.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_gptj.py_docs.md)

### `_split_heads`

Occurrences: 7

Context: ...l_positions(max_positions, pos_embd_dim)      def _split_heads(self, tensor, num_attention_heads, attn_head_size...

[View in documentation](modeling_gptj.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_gptj.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ize, embed_dim)          self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(config.resid_p...

[View in documentation](modeling_gptj.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_gptj.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...(-1, seq_length, hidden_states.size(-1))          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_gptj.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 9

Context: ...ation: rearrange(x, '... d j -> ... (d j)')   def apply_rotary_pos_emb(tensor: torch.Tensor, sin: torch.Tensor, cos: tor...

[View in documentation](modeling_gptj.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...          value = value.to(target_dtype)          attention_dropout = self.config.attn_pdrop if self.training else 0....

[View in documentation](modeling_gptj.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ...       query,         key,         value,         attention_mask=None,     ):         # Keep the attention weights...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...ns = config.max_position_embeddings          self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resi...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_head_size`

Occurrences: 6

Context: ...f _split_heads(self, tensor, num_attention_heads, attn_head_size, rotary):         """         Splits hidden dim i...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...eights = self.attn_dropout(attn_weights)          attn_output = torch.matmul(attn_weights, value)          retu...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ... hidden_states = self.ln_1(hidden_states)         attn_outputs, attn_weights = self.attn(             hidden_sta...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_pdrop`

Occurrences: 3

Context: ...gs          self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.r...

[View in documentation](modeling_gptj.py_docs.md)

### `attn_weights`

Occurrences: 24

Context: ...t32)         key = key.to(torch.float32)          attn_weights = torch.matmul(query, key.transpose(-1, -2))     ...

[View in documentation](modeling_gptj.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_gptj.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: GPTJConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_gptj.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...ave the desired shape         # before transpose: batch_size x seq_length x num_attention_heads x head_dim    ...

[View in documentation](modeling_gptj.py_docs.md)

### `block_length`

Occurrences: 1

Context: ...r.permute(0, 1, 3, 2, 4)  # (batch, blocks, head, block_length, head_features)         elif len(tensor.shape) ==...

[View in documentation](modeling_gptj.py_docs.md)

### `cache_kwargs`

Occurrences: 4

Context: ...)          if layer_past is not None:             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modeling_gptj.py_docs.md)

### `cache_position`

Occurrences: 27

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_gptj.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_gptj.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_gptj.py_docs.md)

### `configuration_gptj`

Occurrences: 1

Context: ...ring, is_torch_flex_attn_available, logging from .configuration_gptj import GPTJConfig   if is_torch_flex_attn_availab...

[View in documentation](modeling_gptj.py_docs.md)

### `create_sinusoidal_positions`

Occurrences: 2

Context: ...ard   logger = logging.get_logger(__name__)   def create_sinusoidal_positions(num_pos: int, dim: int) -> torch.Tensor:     inv_...

[View in documentation](modeling_gptj.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     The GPT-J Model transformer with a langua...

[View in documentation](modeling_gptj.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...ectly)          input_dtype = query.dtype         device_type = query.device.type if query.device.type != "mps"...

[View in documentation](modeling_gptj.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ....embed_dim)         self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([GPTJBlock(config...

[View in documentation](modeling_gptj.py_docs.md)

### `embed_dim`

Occurrences: 22

Context: ...creating this class."             )          self.embed_dim = config.hidden_size         self.num_attention_h...

[View in documentation](modeling_gptj.py_docs.md)

### `embed_positions`

Occurrences: 17

Context: ...(sinusoid_inp)), dim=1)   def get_embed_positions(embed_positions, position_ids):     return embed_positions.to(pos...

[View in documentation](modeling_gptj.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_gptj.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_gptj.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_gptj.py_docs.md)

### `fc_in`

Occurrences: 2

Context: ...)         embed_dim = config.n_embd          self.fc_in = nn.Linear(embed_dim, intermediate_size)        ...

[View in documentation](modeling_gptj.py_docs.md)

### `fc_out`

Occurrences: 2

Context: ...Linear(embed_dim, intermediate_size)         self.fc_out = nn.Linear(intermediate_size, embed_dim)        ...

[View in documentation](modeling_gptj.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... cache_position=cache_position,         )         feed_forward_hidden_states = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modeling_gptj.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_gptj.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_gptj.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ...ter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_gptj.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_gptj.py_docs.md)

### `forward`

Occurrences: 12

Context: ...will "                 "lead to errors during the forward call if caching is used. Please make sure to prov...

[View in documentation](modeling_gptj.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_gptj.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_gptj.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...sor(self.head_dim, dtype=torch.float32)).to(torch.get_default_dtype())          self.k_proj = nn.Linear(self.embed_di...

[View in documentation](modeling_gptj.py_docs.md)

### `get_embed_positions`

Occurrences: 1

Context: ...soid_inp), torch.cos(sinusoid_inp)), dim=1)   def get_embed_positions(embed_positions, position_ids):     return embed_...

[View in documentation](modeling_gptj.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_gptj.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport _flash_attention_forward   logger = logging.get_logger(__name__)   def create_sinusoidal_positions(num_p...

[View in documentation](modeling_gptj.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_gptj.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_gptj.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dim, eps=config.layer_norm_epsilon)          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_gptj.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ...n_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_attention_heads     ...

[View in documentation](modeling_gptj.py_docs.md)

### `head_features`

Occurrences: 2

Context: ..., 3, 2, 4)  # (batch, blocks, head, block_length, head_features)         elif len(tensor.shape) == 4:            ...

[View in documentation](modeling_gptj.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we need to keep the original ...

[View in documentation](modeling_gptj.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...."             )          self.embed_dim = config.hidden_size         self.num_attention_heads = config.num_att...

[View in documentation](modeling_gptj.py_docs.md)

### `hidden_states`

Occurrences: 54

Context: ...0], 1, 1)      def forward(         self,         hidden_states: torch.FloatTensor,         layer_past: Optional[...

[View in documentation](modeling_gptj.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_gptj.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_gptj.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...yer_idx=None):         super().__init__()         inner_dim = config.n_inner if config.n_inner is not None el...

[View in documentation](modeling_gptj.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...p32. (LlamaRMSNorm handles it correctly)          input_dtype = query.dtype         device_type = query.device....

[View in documentation](modeling_gptj.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_gptj.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_gptj.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_gptj.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... class GPTJMLP(nn.Module):     def __init__(self, intermediate_size, config):  # in MLP: intermediate_size= 4 * embed...

[View in documentation](modeling_gptj.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...ions(num_pos: int, dim: int) -> torch.Tensor:     inv_freq = 1.0 / (10000 ** (torch.arange(0, dim, 2, dtype=...

[View in documentation](modeling_gptj.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_gptj.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...ut = nn.Dropout(config.resid_pdrop)          self.is_causal = True         self.layer_idx = layer_idx        ...

[View in documentation](modeling_gptj.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_gptj.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_gptj.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, logging from .configuration_gptj import GPTJConf...

[View in documentation](modeling_gptj.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_gptj.py_docs.md)

### `k_pass`

Occurrences: 4

Context: ...rot = key[:, :, :, : self.rotary_dim]             k_pass = key[:, :, :, self.rotary_dim :]              q_...

[View in documentation](modeling_gptj.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...t32)).to(torch.get_default_dtype())          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gptj.py_docs.md)

### `k_rot`

Occurrences: 8

Context: ...      if self.rotary_dim is not None:             k_rot = key[:, :, :, : self.rotary_dim]             k_p...

[View in documentation](modeling_gptj.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_gptj.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_gptj.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_gptj.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_gptj.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         self.co...

[View in documentation](modeling_gptj.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...elf.ln_1 = nn.LayerNorm(config.n_embd, eps=config.layer_norm_epsilon)         self.attn = GPTJ_ATTENTION_CLASSES[confi...

[View in documentation](modeling_gptj.py_docs.md)

### `layer_past`

Occurrences: 10

Context: ...        hidden_states: torch.FloatTensor,         layer_past: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_gptj.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_gptj.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...=i) for i in range(config.n_layer)])         self.ln_f = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_gptj.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_gptj.py_docs.md)

### `loss_fct`

Occurrences: 10

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_gptj.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_gptj.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   if is_flash_attn_available():     from ...model...

[View in documentation](modeling_gptj.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_gptj.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_gptj.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...lf.config = config         max_positions = config.max_position_embeddings          self.attn_dropout = nn.Dropout(config.at...

[View in documentation](modeling_gptj.py_docs.md)

### `max_positions`

Occurrences: 2

Context: ...).__init__()         self.config = config         max_positions = config.max_position_embeddings          self.at...

[View in documentation](modeling_gptj.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_gptj.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_gptj.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_gptj.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_gptj.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modeling_gptj.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...,     SequenceClassifierOutputWithPast, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_gptj.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_gptj.py_docs.md)

### `n_embd`

Occurrences: 6

Context: ...    super().__init__()         embed_dim = config.n_embd          self.fc_in = nn.Linear(embed_dim, interm...

[View in documentation](modeling_gptj.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...    super().__init__()         inner_dim = config.n_inner if config.n_inner is not None else 4 * config.n_e...

[View in documentation](modeling_gptj.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...JBlock(config, layer_idx=i) for i in range(config.n_layer)])         self.ln_f = nn.LayerNorm(self.embed_di...

[View in documentation](modeling_gptj.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      @auto_do...

[View in documentation](modeling_gptj.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ..._size and num_attention_heads         """         new_shape = tensor.size()[:-1] + (num_attention_heads, attn...

[View in documentation](modeling_gptj.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_gptj.py_docs.md)

### `num_attention_heads`

Occurrences: 22

Context: ... self.embed_dim = config.hidden_size         self.num_attention_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_gptj.py_docs.md)

### `num_attn_heads`

Occurrences: 1

Context: ...        """         Merges attn_head_size dim and num_attn_heads dim into hidden dim         """         if len(te...

[View in documentation](modeling_gptj.py_docs.md)

### `num_labels`

Occurrences: 13

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = GP...

[View in documentation](modeling_gptj.py_docs.md)

### `num_pos`

Occurrences: 2

Context: ...ogger(__name__)   def create_sinusoidal_positions(num_pos: int, dim: int) -> torch.Tensor:     inv_freq = 1...

[View in documentation](modeling_gptj.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...bed_dim, self.embed_dim, bias=False)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gptj.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...       use_cache: Optional[bool] = False,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_gptj.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_gptj.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ... hidden_states = self.drop(hidden_states)         output_shape = (-1, seq_length, hidden_states.size(-1))       ...

[View in documentation](modeling_gptj.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_gptj.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_gptj.py_docs.md)

### `partial_rotation_size`

Occurrences: 2

Context: ...sin,                 "cos": cos,                 "partial_rotation_size": self.rotary_dim,                 "cache_positio...

[View in documentation](modeling_gptj.py_docs.md)

### `past_key_values`

Occurrences: 27

Context: ... ["GPTJBlock"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _can_compile...

[View in documentation](modeling_gptj.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ...1]         if cache_position is None:             past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gptj.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gptj.py_docs.md)

### `pooled_logits`

Occurrences: 8

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_gptj.py_docs.md)

### `pos_embd_dim`

Occurrences: 2

Context: ...      self.rotary_dim = config.rotary_dim         pos_embd_dim = self.rotary_dim or self.embed_dim         self....

[View in documentation](modeling_gptj.py_docs.md)

### `position_ids`

Occurrences: 30

Context: ...dim=1)   def get_embed_positions(embed_positions, position_ids):     return embed_positions.to(position_ids.devi...

[View in documentation](modeling_gptj.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_gptj.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...(pooled_logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_gptj.py_docs.md)

### `q_pass`

Occurrences: 4

Context: ...t = query[:, :, :, : self.rotary_dim]             q_pass = query[:, :, :, self.rotary_dim :]              ...

[View in documentation](modeling_gptj.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...bed_dim, self.embed_dim, bias=False)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gptj.py_docs.md)

### `q_rot`

Occurrences: 8

Context: ...ss = key[:, :, :, self.rotary_dim :]              q_rot = query[:, :, :, : self.rotary_dim]             q...

[View in documentation](modeling_gptj.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_gptj.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...self.transformer = GPTJModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_gptj.py_docs.md)

### `query_length`

Occurrences: 4

Context: ....training else 0.0  # attn_pdrop in gptj          query_length = query.shape[1]          # Compute attention    ...

[View in documentation](modeling_gptj.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...s: torch.Tensor) -> torch.Tensor:     sin = torch.repeat_interleave(sin[:, :, None, :], 2, 3)     cos = torch.repeat_...

[View in documentation](modeling_gptj.py_docs.md)

### `repeated_position_ids`

Occurrences: 4

Context: ... self._get_embed_positions(position_ids)          repeated_position_ids = position_ids.unsqueeze(-1).repeat(1, 1, embed_p...

[View in documentation](modeling_gptj.py_docs.md)

### `resid_dropout`

Occurrences: 3

Context: ...pout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.resid_pdrop)          self.is...

[View in documentation](modeling_gptj.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...p)         self.resid_dropout = nn.Dropout(config.resid_pdrop)          self.is_causal = True         self.laye...

[View in documentation](modeling_gptj.py_docs.md)

### `return_dict`

Occurrences: 26

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_gptj.py_docs.md)

### `rotary_dim`

Occurrences: 15

Context: ...bed_dim, self.embed_dim, bias=False)         self.rotary_dim = config.rotary_dim         pos_embd_dim = self.r...

[View in documentation](modeling_gptj.py_docs.md)

### `rotate_every_two`

Occurrences: 2

Context: ...device).repeat(position_ids.shape[0], 1, 1)   def rotate_every_two(x: torch.Tensor) -> torch.Tensor:     x1 = x[:, :...

[View in documentation](modeling_gptj.py_docs.md)

### `scale_attn`

Occurrences: 2

Context: ...um_attention_heads})."             )         self.scale_attn = torch.sqrt(torch.tensor(self.head_dim, dtype=to...

[View in documentation](modeling_gptj.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_gptj.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...eturn tensor.permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)         else:             raise V...

[View in documentation](modeling_gptj.py_docs.md)

### `sequence_length`

Occurrences: 13

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_dim)`, *optional*):             Optionall...

[View in documentation](modeling_gptj.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_gptj.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_gptj.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_gptj.py_docs.md)

### `sinusoid_inp`

Occurrences: 3

Context: ....arange(0, dim, 2, dtype=torch.int64) / dim))     sinusoid_inp = torch.einsum("i , j -> i j", torch.arange(num_p...

[View in documentation](modeling_gptj.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gptj.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_gptj.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_gptj.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_gptj.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...JConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["GPTJBlock"]     ...

[View in documentation](modeling_gptj.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_gptj.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_gptj.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_gptj.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...= token_type_ids.view(-1, seq_length)             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_gptj.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_gptj.py_docs.md)

### `torch`

Occurrences: 127

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_gptj.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_gptj.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_gptj.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_gptj.py_docs.md)

### `transformer_outputs`

Occurrences: 12

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_gptj.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License. """PyTorch GPT-J model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_gptj.py_docs.md)

### `use_cache`

Occurrences: 23

Context: ...n_ids: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_gptj.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_gptj.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...            is_causal=self.is_causal,             use_top_left_mask=self._flash_attn_uses_top_left_mask,         )   ...

[View in documentation](modeling_gptj.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_gptj.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...bed_dim, self.embed_dim, bias=False)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gptj.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...      self.embed_dim = config.n_embd         self.vocab_size = config.vocab_size         self.wte = nn.Embeddi...

[View in documentation](modeling_gptj.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_gptj.py_docs.md)

