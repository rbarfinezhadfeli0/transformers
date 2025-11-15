# Keywords: modeling_gpt_neo.py

**File**: `src/transformers/models/gpt_neo/modeling_gpt_neo.py`
**Keywords extracted**: 214

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import fla...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...outputs import (     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Causa...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_gpt_neo.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...e] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoAttention`

Occurrences: 2

Context: ...sh_attention_2": GPTNeoFlashAttention2, }   class GPTNeoAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class GPTNeoBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoConfig`

Occurrences: 2

Context: ...    logging, ) from .configuration_gpt_neo import GPTNeoConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoFlashAttention2`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class GPTNeoFlashAttention2(GPTNeoSelfAttention):     """     GPTNeo flash at...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class GPTNeoForCausalLM(GPTNeoPreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPTNeoForQuestionAnswering(GPTNeoPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`GPTNeoForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPTNeoForTokenClassification(GPTNeoPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoMLP`

Occurrences: 2

Context: ... cache_position=cache_position,         )   class GPTNeoMLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoModel`

Occurrences: 6

Context: ...ODO: needs a hybrid cache   @auto_docstring class GPTNeoModel(GPTNeoPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoPreTrainedModel`

Occurrences: 7

Context: ...dden_states, attn_weights   @auto_docstring class GPTNeoPreTrainedModel(PreTrainedModel):     config: GPTNeoConfig     ba...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GPTNeoSelfAttention`

Occurrences: 4

Context: ...d   logger = logging.get_logger(__name__)   class GPTNeoSelfAttention(nn.Module):     def __init__(self, config, attent...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2021 The Eleuther AI and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ... None else 4 * hidden_size         self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)      ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (LlamaRMSNorm handles it corre...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...l] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> Union[tuple[torch.Tensor], Base...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...(float(config.embed_dropout))         self.h = nn.ModuleList([GPTNeoBlock(config, layer_id=i) for i in range(c...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..._id             )         else:             raise NotImplementedError(                 "Only attn layer types 'global' ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `Optional`

Occurrences: 56

Context: ... """PyTorch GPT Neo model."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     is...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GPT Neo model."""  from typing import Optional, U...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...hCrossAttentions,     CausalLMOutputWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...  # Need to be a tensor, otherwise we get error: `RuntimeError: expected scalar type float but found double`.   ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...utWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...)   class GPTNeoSelfAttention(nn.Module):     def __init__(self, config, attention_type, layer_id=None):    ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...,)         return tensor.view(new_shape)      def _attn(self, query, key, value, attention_mask=None):   ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward   logger = logging.get_logger(__name__)   class G...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `_merge_heads`

Occurrences: 2

Context: ...(batch, head, seq_length, head_features)      def _merge_heads(self, tensor, num_heads, attn_head_size):        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `_split_heads`

Occurrences: 7

Context: ...lf.embed_dim, self.embed_dim, bias=True)      def _split_heads(self, tensor, num_heads, attn_head_size):        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...size, embed_dim)         self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(float(config.r...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...(-1, seq_length, hidden_states.size(-1))          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...      self.attn_dropout = nn.Dropout(float(config.attention_dropout))         self.resid_dropout = nn.Dropout(float(c...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attention_layers`

Occurrences: 5

Context: ..._()         self.layer_id = layer_id         self.attention_layers = config.attention_layers         self.attention_...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attention_mask`

Occurrences: 54

Context: ...ew_shape)      def _attn(self, query, key, value, attention_mask=None):         # Keep the attention weights compu...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attention_type`

Occurrences: 5

Context: ...ention(nn.Module):     def __init__(self, config, attention_type, layer_id=None):         super().__init__()      ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attn_dropout`

Occurrences: 4

Context: ...rch.tensor(-1e9), persistent=False)          self.attn_dropout = nn.Dropout(float(config.attention_dropout))    ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attn_head_size`

Occurrences: 6

Context: ...e)      def _split_heads(self, tensor, num_heads, attn_head_size):         """         Splits hidden_size dim into...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...eights = self.attn_dropout(attn_weights)          attn_output = torch.matmul(attn_weights, value)          retu...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attn_weights`

Occurrences: 20

Context: ...t32)         key = key.to(torch.float32)          attn_weights = torch.matmul(query, key.transpose(-1, -2))     ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 3

Context: ...flash_attn_uses_top_left_mask,         )          attn_weights_reshaped = attn_output.reshape(bsz, query_length, self.num...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     is_torch_flex_attn_available,     logging, )...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: GPTNeoConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...on requires the input to have the shape         # batch_size x seq_length x head_dim x hidden_dim         quer...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `bitwise_xor`

Occurrences: 1

Context: ...tention_type == "local":             bias = torch.bitwise_xor(bias, torch.tril(bias, -config.window_size))     ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = nn.Linear(embed_dim, intermediate_size)        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...Linear(embed_dim, intermediate_size)         self.c_proj = nn.Linear(intermediate_size, embed_dim)        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `cache_kwargs`

Occurrences: 4

Context: ...)          if layer_past is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `cache_position`

Occurrences: 30

Context: ...e=False,         output_attentions=False,         cache_position=None,     ):         query = self.q_proj(hidden_s...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `causal_mask`

Occurrences: 25

Context: ...key_length = query.size(-2), key.size(-2)         causal_mask = self.bias[:, :, key_length - query_length : key...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.classifier_dropout)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `configuration_gpt_neo`

Occurrences: 1

Context: ...s_torch_flex_attn_available,     logging, ) from .configuration_gpt_neo import GPTNeoConfig   if is_torch_flex_attn_avail...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     The GPT Neo Model transformer with a lang...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...p32. (LlamaRMSNorm handles it correctly)          device_type = query.device.type if query.device.type != "mps"...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `embed_dim`

Occurrences: 21

Context: ...ue         self.layer_id = layer_id          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `embed_dropout`

Occurrences: 1

Context: ..._dim)         self.drop = nn.Dropout(float(config.embed_dropout))         self.h = nn.ModuleList([GPTNeoBlock(con...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... hidden_states = self.ln_2(hidden_states)         feed_forward_hidden_states = self.mlp(hidden_states)         # residual conn...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ...ter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `forward`

Occurrences: 13

Context: ...        return attn_output, attn_weights      def forward(         self,         hidden_states,         att...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport _flash_attention_forward   logger = logging.get_logger(__name__)   class GPTNeoSelfAttention(nn.Module):...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `get_seq_length`

Occurrences: 7

Context: ...lues` is `None` else             `past_key_values.get_seq_length()` (`sequence_length` of input past key value sta...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dim, eps=config.layer_norm_epsilon)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ...   self.num_heads = config.num_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `head_features`

Occurrences: 1

Context: ....permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)      def _merge_heads(self, tensor, num_heads, a...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         query = query.transpose(1, 2).view(bsz, q...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...er_id = layer_id          self.embed_dim = config.hidden_size         self.num_heads = config.num_heads        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...n_weights      def forward(         self,         hidden_states,         attention_mask=None,         layer_past=...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...         hidden_size = config.hidden_size         inner_dim = config.intermediate_size if config.intermediate...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `input_ids`

Occurrences: 34

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `input_ids_length`

Occurrences: 11

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ...ition_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...lass GPTNeoMLP(nn.Module):     def __init__(self, intermediate_size, config):  # in MLP: intermediate_size= 4 * hidde...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...uery.dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...Dropout(float(config.resid_dropout))         self.is_causal = True         self.layer_id = layer_id          ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...el from ...utils import (     auto_docstring,     is_torch_flex_attn_available,     logging, ) from .configuration_gpt_neo impor...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ..." {self.num_heads})."             )          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `key_length`

Occurrences: 4

Context: ... for local attention layers         query_length, key_length = query.size(-2), key.size(-2)         causal_mas...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `layer_id`

Occurrences: 13

Context: ...):     def __init__(self, config, attention_type, layer_id=None):         super().__init__()         self.co...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ... self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)         self.attn = GPTNeoAttention(config, laye...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `layer_past`

Occurrences: 13

Context: ...dden_states,         attention_mask=None,         layer_past=None,         use_cache=False,         output_att...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ... for i in range(config.num_layers)])         self.ln_f = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   if is_flash_attn_available():     from ...model...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `mask_value`

Occurrences: 4

Context: ...- query_length : key_length, :key_length]         mask_value = torch.finfo(attn_weights.dtype).min         # N...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ..., persistent=False)         self.register_buffer("masked_bias", torch.tensor(-1e9), persistent=False)          ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...f.config = config          max_positions = config.max_position_embeddings         bias = torch.tril(torch.ones((max_positio...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `max_positions`

Occurrences: 5

Context: ....__init__()         self.config = config          max_positions = config.max_position_embeddings         bias = t...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     BaseMod...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      @auto_do...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ... attn_head_size and num_heads         """         new_shape = tensor.size()[:-1] + (num_heads, attn_head_size...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `num_attn_heads`

Occurrences: 1

Context: ...        """         Merges attn_head_size dim and num_attn_heads dim into hidden_size         """         tensor =...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `num_heads`

Occurrences: 23

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_heads         self.head_dim = self.e...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = GP...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...eoBlock(config, layer_id=i) for i in range(config.num_layers)])         self.ln_f = nn.LayerNorm(self.embed_di...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...bed_dim, self.embed_dim, bias=False)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...layer_past=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ... hidden_states = self.drop(hidden_states)         output_shape = (-1, seq_length, hidden_states.size(-1))       ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `past_key_values`

Occurrences: 45

Context: ..."GPTNeoBlock"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _can_compile...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...1]         if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `position_embeds`

Occurrences: 2

Context: ..._key_values, output_attentions         )          position_embeds = self.wpe(position_ids)         hidden_states = ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `position_ids`

Occurrences: 16

Context: ..._type_ids: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         inputs_em...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...bed_dim, self.embed_dim, bias=False)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...lf.transformer = GPTNeoModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `query_length`

Occurrences: 8

Context: ...window masking for local attention layers         query_length, key_length = query.size(-2), key.size(-2)       ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ch.tril(bias, -config.window_size))          self.register_buffer("bias", bias, persistent=False)         self.regi...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `resid_dropout`

Occurrences: 5

Context: ...out(float(config.attention_dropout))         self.resid_dropout = nn.Dropout(float(config.resid_dropout))        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...eturn tensor.permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)      def _merge_heads(self, tenso...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `sequence_length`

Occurrences: 21

Context: ..._ids_length)`):             `input_ids_length` = `sequence_length` if `past_key_values` is `None` else             ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `softmax_scale`

Occurrences: 1

Context: ...th,             dropout=attn_dropout,             softmax_scale=1.0,             is_causal=self.is_causal,       ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...oConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["GPTNeoBlock"]   ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...s)          query_length = query.shape[2]         tgt_len = key.shape[2]          # Flash attention require...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...= token_type_ids.view(-1, seq_length)             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ...tion_mask: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `torch`

Occurrences: 89

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `transformer_outputs`

Occurrences: 17

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...all_self_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch GPT Neo model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `use_cache`

Occurrences: 29

Context: ...ntion_mask=None,         layer_past=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...            is_causal=self.is_causal,             use_top_left_mask=self._flash_attn_uses_top_left_mask,         )   ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...bed_dim, self.embed_dim, bias=False)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...idden_size         self.wte = nn.Embedding(config.vocab_size, self.embed_dim)         self.wpe = nn.Embedding(...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...pe = self.q_proj.weight.dtype              logger.warning_once(                 f"The input hidden states seems ...

[View in documentation](modeling_gpt_neo.py_docs.md)

### `window_size`

Occurrences: 3

Context: ...h token can only attend to the previous         # window_size tokens. This is implemented by updating the causa...

[View in documentation](modeling_gpt_neo.py_docs.md)

