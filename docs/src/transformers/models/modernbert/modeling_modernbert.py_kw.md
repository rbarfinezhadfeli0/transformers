# Keywords: modeling_modernbert.py

**File**: `src/transformers/models/modernbert/modeling_modernbert.py`
**Keywords extracted**: 259

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_modernbert.py_docs.md)

### `ApplyRotaryEmbUnpad`

Occurrences: 2

Context: ...t   logger = logging.get_logger(__name__)   class ApplyRotaryEmbUnpad(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_modernbert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...al as F from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_modernbert.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_modernbert.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...ernBertEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_modernbert.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...es :class:`~transformers.model.bert.modeling_bert.BertIntermediate`     and :class:`~transformers.model.bert.modelin...

[View in documentation](modeling_modernbert.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from contextlib import nullcontext from typing im...

[View in documentation](modeling_modernbert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_modernbert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_modernbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...024 Answer.AI, LightOn, and contributors, and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_modernbert.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...ntation             )         except (ValueError, ImportError):             pass         return super()._check_...

[View in documentation](modeling_modernbert.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...g_idx=config.pad_token_id)         self.norm = nn.LayerNorm(config.hidden_size, eps=config.norm_eps, bias=con...

[View in documentation](modeling_modernbert.py_docs.md)

### `LightOn`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2024 Answer.AI, LightOn, and contributors, and the HuggingFace Inc. team....

[View in documentation](modeling_modernbert.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...   def compiled_embeddings(self, input_ids: torch.LongTensor) -> torch.Tensor:         return self.drop(self.n...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBert`

Occurrences: 11

Context: ... SDPA -> Eager from the super() method.         # ModernBert's FA2 implementation correctly handles non-fp16/b...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertAttention`

Occurrences: 6

Context: ...embed   def eager_attention_forward(     module: "ModernBertAttention",     qkv: torch.Tensor,     attention_mask: torc...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertConfig`

Occurrences: 15

Context: ...n_available from .configuration_modernbert import ModernBertConfig   if is_flash_attn_2_available():     from flash_...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertEmbeddings`

Occurrences: 4

Context: ...self.base}, scale_base={self.scale_base}"   class ModernBertEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertEncoderLayer`

Occurrences: 3

Context: ...utputs[1:]  # add attentions if outputted   class ModernBertEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertForMaskedLM`

Occurrences: 3

Context: ...nse, stds["out"])         elif isinstance(module, ModernBertForMaskedLM):             init_weight(module.decoder, stds["o...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertForMultipleChoice`

Occurrences: 3

Context: ...ernBertForSequenceClassification,                 ModernBertForMultipleChoice,                 ModernBertForTokenClassification...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertForQuestionAnswering`

Occurrences: 3

Context: ...ModernBertForTokenClassification,                 ModernBertForQuestionAnswering,             ),         ):             init_weigh...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertForSequenceClassification`

Occurrences: 3

Context: ...            module,             (                 ModernBertForSequenceClassification,                 ModernBertForMultipleChoice,    ...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertForTokenClassification`

Occurrences: 3

Context: ...     ModernBertForMultipleChoice,                 ModernBertForTokenClassification,                 ModernBertForQuestionAnswering, ...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertMLP`

Occurrences: 3

Context: ...           )         return hidden_states   class ModernBertMLP(nn.Module):     """Applies the GLU at the end of ...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertModel`

Occurrences: 7

Context: ...     return padded_inputs   @auto_docstring class ModernBertModel(ModernBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertPreTrainedModel`

Occurrences: 8

Context: ...d attentions if outputted   @auto_docstring class ModernBertPreTrainedModel(PreTrainedModel):     config: ModernBertConfig   ...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertPredictionHead`

Occurrences: 7

Context: ....Wo, stds["out"])         elif isinstance(module, ModernBertPredictionHead):             init_weight(module.dense, stds["out...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertRotaryEmbedding`

Occurrences: 2

Context: ...elf.Wo(self.drop(self.act(input) * gate))   class ModernBertRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModernBertUnpaddedRotaryEmbedding`

Occurrences: 3

Context: ...ly(qkv, cos, sin, cu_seqlens, max_seqlen)   class ModernBertUnpaddedRotaryEmbedding(RotaryEmbedding):     """     The rotary position...

[View in documentation](modeling_modernbert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...rnBertEmbeddings(config)         self.layers = nn.ModuleList(             [ModernBertEncoderLayer(config, laye...

[View in documentation](modeling_modernbert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_modernbert.py_docs.md)

### `Optional`

Occurrences: 117

Context: ... contextlib import nullcontext from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_modernbert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_modernbert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_flash_att...

[View in documentation](modeling_modernbert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...n 2 is not installed, the implementation will use PyTorch's SDPA kernel,     which requires padding and unp...

[View in documentation](modeling_modernbert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_modernbert.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...ifierOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_modernbert.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ... top of the pooled output and a softmax) e.g. for RocStories/SWAG tasks.     """ ) class ModernBertForMultiple...

[View in documentation](modeling_modernbert.py_docs.md)

### `RotaryEmbedding`

Occurrences: 3

Context: ...ked_func     from flash_attn.layers.rotary import RotaryEmbedding     from flash_attn.ops.triton.rotary import appl...

[View in documentation](modeling_modernbert.py_docs.md)

### `SelfOutput`

Occurrences: 1

Context: ...nd :class:`~transformers.model.bert.modeling_bert.SelfOutput` with a single module that has similar functional...

[View in documentation](modeling_modernbert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ro...

[View in documentation](modeling_modernbert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_rope_utils import ROPE_INIT_F...

[View in documentation](modeling_modernbert.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_modernbert.py_docs.md)

### `__init__`

Occurrences: 26

Context: ... directly to unpadded sequences.     """      def __init__(         self,         dim: int,         base: fl...

[View in documentation](modeling_modernbert.py_docs.md)

### `_check_and_adjust_attn_implementation`

Occurrences: 2

Context: ...                init.zeros_(module.bias)      def _check_and_adjust_attn_implementation(         self, attn_implementation: Optional[str]...

[View in documentation](modeling_modernbert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...s_flex_attn = False      @torch.no_grad()     def _init_weights(self, module: nn.Module):         cutoff_factor =...

[View in documentation](modeling_modernbert.py_docs.md)

### `_maybe_set_compile`

Occurrences: 7

Context: ...n, is_init_check=is_init_check         )      def _maybe_set_compile(self):         if self.config.reference_compile i...

[View in documentation](modeling_modernbert.py_docs.md)

### `_pad_modernbert_output`

Occurrences: 5

Context: ...tch, unpadded_position_ids, unpadded_labels   def _pad_modernbert_output(     inputs: torch.Tensor,     indices: torch.Ten...

[View in documentation](modeling_modernbert.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_modernbert.py_docs.md)

### `_unpad_modernbert_input`

Occurrences: 5

Context: ...ompile = False          return model_embeds   def _unpad_modernbert_input(     inputs: torch.Tensor,     attention_mask: to...

[View in documentation](modeling_modernbert.py_docs.md)

### `_update_attention_mask`

Occurrences: 2

Context: ...       attention_mask, sliding_window_mask = self._update_attention_mask(                 attention_mask, output_attention...

[View in documentation](modeling_modernbert.py_docs.md)

### `all_head_size`

Occurrences: 3

Context: ...n_size // config.num_attention_heads         self.all_head_size = self.head_dim * self.num_heads         self.Wqk...

[View in documentation](modeling_modernbert.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...ctly one of input_ids or inputs_embeds")          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_modernbert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          self...

[View in documentation](modeling_modernbert.py_docs.md)

### `apply_rotary`

Occurrences: 3

Context: ...ding     from flash_attn.ops.triton.rotary import apply_rotary else:     RotaryEmbedding = object   logger = log...

[View in documentation](modeling_modernbert.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_modernbert.py_docs.md)

### `apply_rotary_unpadded`

Occurrences: 2

Context: ...turn do, None, None, None, None, None, None   def apply_rotary_unpadded(     qkv,     cos,     sin,     cu_seqlens: Optio...

[View in documentation](modeling_modernbert.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...indices = torch.nonzero(attention_mask.flatten(), as_tuple=False).flatten()     max_seqlen_in_batch = int(se...

[View in documentation](modeling_modernbert.py_docs.md)

### `attention_bias`

Occurrences: 2

Context: ....hidden_size, 3 * self.all_head_size, bias=config.attention_bias)         layer_type = config.layer_types[layer_id...

[View in documentation](modeling_modernbert.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...ts = nn.functional.dropout(attn_weights, p=module.attention_dropout, training=module.training)     attn_output = torc...

[View in documentation](modeling_modernbert.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_modernbert.py_docs.md)

### `attention_mask`

Occurrences: 64

Context: ..."ModernBertAttention",     qkv: torch.Tensor,     attention_mask: torch.Tensor,     sliding_window_mask: torch.Ten...

[View in documentation](modeling_modernbert.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ...= getattr(self, f"{layer_type}_inv_freq")         attention_scaling = getattr(self, f"{layer_type}_attention_scaling"...

[View in documentation](modeling_modernbert.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...    self.mlp = ModernBertMLP(config)         self.attention_type = config.layer_types[layer_id]      @torch.compil...

[View in documentation](modeling_modernbert.py_docs.md)

### `attn_implementation`

Occurrences: 8

Context: ...eck_and_adjust_attn_implementation(         self, attn_implementation: Optional[str], is_init_check: bool = False     )...

[View in documentation](modeling_modernbert.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ..._dropout if module.training else 0.0,             attn_mask=attention_mask,         )         .transpose(1, 2...

[View in documentation](modeling_modernbert.py_docs.md)

### `attn_norm`

Occurrences: 3

Context: ...config         if layer_id == 0:             self.attn_norm = nn.Identity()         else:             self.at...

[View in documentation](modeling_modernbert.py_docs.md)

### `attn_output`

Occurrences: 11

Context: ....attention_dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_modernbert.py_docs.md)

### `attn_outputs`

Occurrences: 6

Context: ...s, -1, 3, self.num_heads, self.head_dim)          attn_outputs = MODERNBERT_ATTENTION_FUNCTION[self.config._attn...

[View in documentation](modeling_modernbert.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ... cos, sin)      scale = module.head_dim**-0.5     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_modernbert.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_flash_attn_2_available, logging from ...utils...

[View in documentation](modeling_modernbert.py_docs.md)

### `backward`

Occurrences: 2

Context: ...len         return qkv      @staticmethod     def backward(ctx, do):         cos, sin, cu_seqlens = ctx.save...

[View in documentation](modeling_modernbert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: ModernBertConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_modernbert.py_docs.md)

### `batch_size`

Occurrences: 55

Context: ...tary embedding in-place.         seqlen_offsets: (batch_size,) or int. Each sequence in x is shifted by this a...

[View in documentation](modeling_modernbert.py_docs.md)

### `classifier_activation`

Occurrences: 1

Context: ...classifier_bias)         self.act = ACT2FN[config.classifier_activation]         self.norm = nn.LayerNorm(config.hidden_s...

[View in documentation](modeling_modernbert.py_docs.md)

### `classifier_bias`

Occurrences: 1

Context: ...ar(config.hidden_size, config.hidden_size, config.classifier_bias)         self.act = ACT2FN[config.classifier_acti...

[View in documentation](modeling_modernbert.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...nfig)         self.drop = torch.nn.Dropout(config.classifier_dropout)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modeling_modernbert.py_docs.md)

### `classifier_pooling`

Occurrences: 6

Context: ...hidden_state = outputs[0]          if self.config.classifier_pooling == "cls":             last_hidden_state = last_hi...

[View in documentation](modeling_modernbert.py_docs.md)

### `cls_mask`

Occurrences: 3

Context: ...   if attention_mask is not None:                 cls_mask = attention_mask.argmax(dim=-1).to(last_hidden_st...

[View in documentation](modeling_modernbert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from contextlib import nullcontex...

[View in documentation](modeling_modernbert.py_docs.md)

### `compiled_embeddings`

Occurrences: 2

Context: ...ropout)      @torch.compile(dynamic=True)     def compiled_embeddings(self, input_ids: torch.LongTensor) -> torch.Tenso...

[View in documentation](modeling_modernbert.py_docs.md)

### `compiled_head`

Occurrences: 2

Context: ...eddings      @torch.compile(dynamic=True)     def compiled_head(self, output: torch.Tensor) -> torch.Tensor:     ...

[View in documentation](modeling_modernbert.py_docs.md)

### `compiled_mlp`

Occurrences: 2

Context: ...yer_id]      @torch.compile(dynamic=True)     def compiled_mlp(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_modernbert.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ..._type"]             rope_init_fn: Callable = self.compute_default_rope_parameters             if self.rope_type[layer_type] != "def...

[View in documentation](modeling_modernbert.py_docs.md)

### `configuration_modernbert`

Occurrences: 1

Context: ...ils.import_utils import is_triton_available from .configuration_modernbert import ModernBertConfig   if is_flash_attn_2_avai...

[View in documentation](modeling_modernbert.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from contextlib import nullcontext from typing import Optional, U...

[View in documentation](modeling_modernbert.py_docs.md)

### `convert_dtype`

Occurrences: 2

Context: ...u_seqlens=cu_seqlens, max_seqlen=max_seqlen)      convert_dtype = qkv.dtype not in (torch.float16, torch.bfloat16...

[View in documentation](modeling_modernbert.py_docs.md)

### `cos_sin_cache`

Occurrences: 2

Context: ...device, and dtype are provided, we precompute the cos_sin_cache             up to max_seqlen. If the max_seqlen, ...

[View in documentation](modeling_modernbert.py_docs.md)

### `cu_seqlens`

Occurrences: 57

Context: ...x,         qkv,         cos,         sin,         cu_seqlens: Optional[torch.Tensor] = None,         max_seqle...

[View in documentation](modeling_modernbert.py_docs.md)

### `curr_attention_scaling`

Occurrences: 2

Context: ...rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.config, device, layer_type=la...

[View in documentation](modeling_modernbert.py_docs.md)

### `curr_inv_freq`

Occurrences: 3

Context: ...FUNCTIONS[self.rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.confi...

[View in documentation](modeling_modernbert.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...elf.dense(hidden_states)))   @auto_docstring(     custom_intro="""     The ModernBert Model with a decoder head ...

[View in documentation](modeling_modernbert.py_docs.md)

### `cutoff_factor`

Occurrences: 5

Context: ...f _init_weights(self, module: nn.Module):         cutoff_factor = self.config.initializer_cutoff_factor         i...

[View in documentation](modeling_modernbert.py_docs.md)

### `decoder_bias`

Occurrences: 1

Context: ...onfig.hidden_size, config.vocab_size, bias=config.decoder_bias)          self.sparse_prediction = self.config.sp...

[View in documentation](modeling_modernbert.py_docs.md)

### `deterministic_flash_attn`

Occurrences: 4

Context: ...aining else 0.0,             deterministic=module.deterministic_flash_attn,             window_size=local_attention,        ...

[View in documentation](modeling_modernbert.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_modernbert.py_docs.md)

### `dropout_p`

Occurrences: 3

Context: ...s,             max_seqlen=max_seqlen,             dropout_p=module.attention_dropout if module.training else ...

[View in documentation](modeling_modernbert.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_modernbert.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ..._half(k) * sin)     return q_embed, k_embed   def eager_attention_forward(     module: "ModernBertAttention",     qkv: torc...

[View in documentation](modeling_modernbert.py_docs.md)

### `embedding_dropout`

Occurrences: 1

Context: ....norm_bias)         self.drop = nn.Dropout(config.embedding_dropout)      @torch.compile(dynamic=True)     def compil...

[View in documentation](modeling_modernbert.py_docs.md)

### `encoder_layer`

Occurrences: 3

Context: ...en_states, position_ids, layer_type)          for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_modernbert.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...ssifier(last_hidden_state)          start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_modernbert.py_docs.md)

### `end_positions`

Occurrences: 3

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         indices: ...

[View in documentation](modeling_modernbert.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...ax_seqlen,         )          return qkv      def extra_repr(self) -> str:         return f"dim={self.dim}, ba...

[View in documentation](modeling_modernbert.py_docs.md)

### `final_norm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.final_norm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_modernbert.py_docs.md)

### `final_out`

Occurrences: 2

Context: ...ing": self.config.initializer_range,             "final_out": self.config.hidden_size**-0.5,         }       ...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attention_forward`

Occurrences: 2

Context: ...ut, attn_weights)     return (attn_output,)   def flash_attention_forward(     module: "ModernBertAttention",     qkv: torc...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...Config   if is_flash_attn_2_available():     from flash_attn.flash_attn_interface import flash_attn_varlen_qkv...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attn.flash_attn_interface`

Occurrences: 1

Context: ...Config   if is_flash_attn_2_available():     from flash_attn.flash_attn_interface import flash_attn_varlen_qkvpacked_func     from ...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attn.layers.rotary`

Occurrences: 1

Context: ... import flash_attn_varlen_qkvpacked_func     from flash_attn.layers.rotary import RotaryEmbedding     from flash_attn.ops.tr...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attn.ops.triton.rotary`

Occurrences: 1

Context: ...ttn.layers.rotary import RotaryEmbedding     from flash_attn.ops.triton.rotary import apply_rotary else:     RotaryEmbedding = o...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attn_interface`

Occurrences: 1

Context: ... is_flash_attn_2_available():     from flash_attn.flash_attn_interface import flash_attn_varlen_qkvpacked_func     from ...

[View in documentation](modeling_modernbert.py_docs.md)

### `flash_attn_varlen_qkvpacked_func`

Occurrences: 3

Context: ...:     from flash_attn.flash_attn_interface import flash_attn_varlen_qkvpacked_func     from flash_attn.layers.rotary import RotaryEm...

[View in documentation](modeling_modernbert.py_docs.md)

### `forward`

Occurrences: 16

Context: ...rch.autograd.Function):     @staticmethod     def forward(         ctx,         qkv,         cos,         s...

[View in documentation](modeling_modernbert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ointing = False         self.post_init()      def get_input_embeddings(self):         return self.embeddings.tok_embeddi...

[View in documentation](modeling_modernbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...:     RotaryEmbedding = object   logger = logging.get_logger(__name__)   class ApplyRotaryEmbUnpad(torch.autog...

[View in documentation](modeling_modernbert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.decoder      def set_o...

[View in documentation](modeling_modernbert.py_docs.md)

### `global_attention_mask`

Occurrences: 4

Context: ...ut_attentions=False`."                 )          global_attention_mask = _prepare_4d_attention_mask(attention_mask, self...

[View in documentation](modeling_modernbert.py_docs.md)

### `global_attn_every_n_layers`

Occurrences: 1

Context: ...yer_types[layer_id]          if layer_id % config.global_attn_every_n_layers != 0:             self.local_attention = (config....

[View in documentation](modeling_modernbert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...rnBertRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.post_init()      def get_inp...

[View in documentation](modeling_modernbert.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...ype]["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_modernbert.py_docs.md)

### `hf_device_map`

Occurrences: 2

Context: ...se:             return          if hasattr(self, "hf_device_map") and len(self.hf_device_map) > 1:             if...

[View in documentation](modeling_modernbert.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...config.mlp_bias)         self.act = ACT2FN[config.hidden_activation]         self.drop = nn.Dropout(config.mlp_dropou...

[View in documentation](modeling_modernbert.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.no...

[View in documentation](modeling_modernbert.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...        if inputs_embeds is not None:             hidden_states = self.drop(self.norm(inputs_embeds))         els...

[View in documentation](modeling_modernbert.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... is_flash_attn_2_available, logging from ...utils.import_utils import is_triton_available from .configuration_mo...

[View in documentation](modeling_modernbert.py_docs.md)

### `init_weight`

Occurrences: 9

Context: ... None:             cutoff_factor = 3          def init_weight(module: nn.Module, std: float):             init....

[View in documentation](modeling_modernbert.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_modernbert.py_docs.md)

### `initializer_cutoff_factor`

Occurrences: 1

Context: ...: nn.Module):         cutoff_factor = self.config.initializer_cutoff_factor         if cutoff_factor is None:             cut...

[View in documentation](modeling_modernbert.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...)          stds = {             "in": self.config.initializer_range,             "out": self.config.initializer_range...

[View in documentation](modeling_modernbert.py_docs.md)

### `input`

Occurrences: 30

Context: ...s:         qkv: (total_nnz, 3, nheads, headdim) - input tensor for packed QKV.         cos, sin: (seqlen_...

[View in documentation](modeling_modernbert.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ...e(dynamic=True)     def compiled_embeddings(self, input_ids: torch.LongTensor) -> torch.Tensor:         retur...

[View in documentation](modeling_modernbert.py_docs.md)

### `inputs_embeds`

Occurrences: 41

Context: ...lf, input_ids: Optional[torch.LongTensor] = None, inputs_embeds: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_modernbert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...elf.Wi = nn.Linear(config.hidden_size, int(config.intermediate_size) * 2, bias=config.mlp_bias)         self.act = AC...

[View in documentation](modeling_modernbert.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...  class ModernBertRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_modernbert.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...self, f"{layer_type}_attention_scaling")          inv_freq_expanded = inv_freq[None, :, None].float().expand(position...

[View in documentation](modeling_modernbert.py_docs.md)

### `is_init_check`

Occurrences: 3

Context: ...        self, attn_implementation: Optional[str], is_init_check: bool = False     ) -> str:         """         C...

[View in documentation](modeling_modernbert.py_docs.md)

### `is_triton_available`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import is_triton_available from .configuration_modernbert import ModernBertC...

[View in documentation](modeling_modernbert.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_modernbert.py_docs.md)

### `last_hidden_state`

Occurrences: 36

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_modernbert.py_docs.md)

### `layer_id`

Occurrences: 12

Context: ...     def __init__(self, config: ModernBertConfig, layer_id: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_modernbert.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_modernbert.py_docs.md)

### `layer_type`

Occurrences: 22

Context: ...r_types))         self.rope_type = {}         for layer_type in self.layer_types:             rope_params = se...

[View in documentation](modeling_modernbert.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...dings          self.config = config          self.layer_types = list(set(config.layer_types))         self.rope...

[View in documentation](modeling_modernbert.py_docs.md)

### `local_attention`

Occurrences: 15

Context: ...    position_ids: Optional[torch.LongTensor],     local_attention: tuple[int, int],     bs: int,     dim: int,     ...

[View in documentation](modeling_modernbert.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...k = global_attention_mask.masked_fill(window_mask.logical_not(), torch.finfo(self.dtype).min)          return g...

[View in documentation](modeling_modernbert.py_docs.md)

### `loss_fct`

Occurrences: 11

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_modernbert.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, vocab_size=self.config.vocab_size...

[View in documentation](modeling_modernbert.py_docs.md)

### `mask_tokens`

Occurrences: 3

Context: ...then filter out the non-masked tokens             mask_tokens = labels != self.sparse_pred_ignore_index        ...

[View in documentation](modeling_modernbert.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...      sliding_window_mask = global_attention_mask.masked_fill(window_mask.logical_not(), torch.finfo(self.dtype...

[View in documentation](modeling_modernbert.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from context...

[View in documentation](modeling_modernbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_modernbert.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_modernbert.py_docs.md)

### `max_seqlen`

Occurrences: 66

Context: ...u_seqlens: Optional[torch.Tensor] = None,         max_seqlen: Optional[int] = None,     ):         # (total_nn...

[View in documentation](modeling_modernbert.py_docs.md)

### `max_seqlen_in_batch`

Occurrences: 3

Context: ...tch + 1), the cumulative sequence lengths         max_seqlen_in_batch: int         unpadded_position_ids: (total_nnz) o...

[View in documentation](modeling_modernbert.py_docs.md)

### `mlp_bias`

Occurrences: 2

Context: ...e, int(config.intermediate_size) * 2, bias=config.mlp_bias)         self.act = ACT2FN[config.hidden_activati...

[View in documentation](modeling_modernbert.py_docs.md)

### `mlp_dropout`

Occurrences: 1

Context: ...activation]         self.drop = nn.Dropout(config.mlp_dropout)         self.Wo = nn.Linear(config.intermediate_...

[View in documentation](modeling_modernbert.py_docs.md)

### `mlp_norm`

Occurrences: 3

Context: ...on(config=config, layer_id=layer_id)         self.mlp_norm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_modernbert.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ..._states = hidden_states + attn_outputs[0]         mlp_output = (             self.compiled_mlp(hidden_states) ...

[View in documentation](modeling_modernbert.py_docs.md)

### `model_embeds`

Occurrences: 2

Context: ..._token_embeddings(self, *args, **kwargs):         model_embeds = super().resize_token_embeddings(*args, **kwargs...

[View in documentation](modeling_modernbert.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_modernbert.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ...s block replaces :class:`~transformers.model.bert.modeling_bert.BertIntermediate`     and :class:`~transformers.m...

[View in documentation](modeling_modernbert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_modernbert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,...

[View in documentation](modeling_modernbert.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_modernbert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_modernbert.py_docs.md)

### `modular_modernbert`

Occurrences: 2

Context: ...generated from src/transformers/models/modernbert/modular_modernbert.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_modernbert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_modernbert.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...self.decoder      def set_output_embeddings(self, new_embeddings: nn.Linear):         self.decoder = new_embedding...

[View in documentation](modeling_modernbert.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_modernbert.py_docs.md)

### `norm_bias`

Occurrences: 5

Context: ...fig.hidden_size, eps=config.norm_eps, bias=config.norm_bias)         self.drop = nn.Dropout(config.embedding_...

[View in documentation](modeling_modernbert.py_docs.md)

### `norm_eps`

Occurrences: 5

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.norm_eps, bias=config.norm_bias)         self.drop = nn.Dr...

[View in documentation](modeling_modernbert.py_docs.md)

### `nullcontext`

Occurrences: 2

Context: ...ctions.abc import Callable from contextlib import nullcontext from typing import Optional, Union  import torch ...

[View in documentation](modeling_modernbert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_modernbert.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ... loss. Indices should be in `[0, ...,             num_choices-1]` where `num_choices` is the size of the second...

[View in documentation](modeling_modernbert.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...tn = config.deterministic_flash_attn         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_modernbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...g.initializer_range / math.sqrt(2.0 * self.config.num_hidden_layers),             "embedding": self.config.initialize...

[View in documentation](modeling_modernbert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_modernbert.py_docs.md)

### `num_non_pad_tokens`

Occurrences: 2

Context: ....config.classifier_pooling == "mean":             num_non_pad_tokens = attention_mask.sum(dim=1, keepdim=True)        ...

[View in documentation](modeling_modernbert.py_docs.md)

### `orig_dtype`

Occurrences: 2

Context: ...of FA2 2.5.7. (Turing GPUs not supported)         orig_dtype = qkv.dtype         qkv = qkv.to(target_dtype)   ...

[View in documentation](modeling_modernbert.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_modernbert.py_docs.md)

### `out_drop`

Occurrences: 2

Context: ...en_size, bias=config.attention_bias)         self.out_drop = nn.Dropout(config.attention_dropout) if config....

[View in documentation](modeling_modernbert.py_docs.md)

### `output_attentions`

Occurrences: 37

Context: ...: int,     position_embeddings: torch.Tensor,     output_attentions: Optional[bool] = False,     **_kwargs, ) -> Unio...

[View in documentation](modeling_modernbert.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_modernbert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.norm = nn.LayerNorm(config.hidden_s...

[View in documentation](modeling_modernbert.py_docs.md)

### `padded_hidden_states`

Occurrences: 3

Context: ...idden_states", None) is not None:                 padded_hidden_states = []                 for hs in outputs.hidden_sta...

[View in documentation](modeling_modernbert.py_docs.md)

### `padded_inputs`

Occurrences: 4

Context: ...n: int, max sequence length      Returns:         padded_inputs: (batch, seqlen, ...) or (batch, seqlen)     """ ...

[View in documentation](modeling_modernbert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.norm = nn.Layer...

[View in documentation](modeling_modernbert.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...       dim=1, keepdim=True             )          pooled_output = self.head(last_hidden_state)         pooled_out...

[View in documentation](modeling_modernbert.py_docs.md)

### `position_embeddings`

Occurrences: 14

Context: ...: tuple[int, int],     bs: int,     dim: int,     position_embeddings: torch.Tensor,     output_attentions: Optional[bo...

[View in documentation](modeling_modernbert.py_docs.md)

### `position_ids`

Occurrences: 53

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids, layer_type=None):         inv_freq = getattr(sel...

[View in documentation](modeling_modernbert.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_modernbert.py_docs.md)

### `post_init`

Occurrences: 6

Context: ... self.gradient_checkpointing = False         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_modernbert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_modernbert.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_modernbert.py_docs.md)

### `reference_compile`

Occurrences: 15

Context: ...eddings(input_ids)                 if self.config.reference_compile                 else self.drop(self.norm(self.tok...

[View in documentation](modeling_modernbert.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: ModernBertConfig...

[View in documentation](modeling_modernbert.py_docs.md)

### `repad_logits_with_grad`

Occurrences: 1

Context: ...ing             with nullcontext() if self.config.repad_logits_with_grad or labels is None else torch.no_grad():          ...

[View in documentation](modeling_modernbert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ... logits = self.classifier(pooled_output)          reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_modernbert.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...eference_compile = is_triton_available()      def resize_token_embeddings(self, *args, **kwargs):         model_embeds = su...

[View in documentation](modeling_modernbert.py_docs.md)

### `return_dict`

Occurrences: 40

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_modernbert.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ...ayer_type] = rope_params["rope_type"]             rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_modernbert.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...ayer_types:             rope_params = self.config.rope_parameters[layer_type]             if rope_params is None:  ...

[View in documentation](modeling_modernbert.py_docs.md)

### `rope_parameters_dict`

Occurrences: 3

Context: ...    # For backward compatibility standardize the `rope_parameters_dict` if it uses old format         base = config.rope...

[View in documentation](modeling_modernbert.py_docs.md)

### `rope_params`

Occurrences: 3

Context: ...  for layer_type in self.layer_types:             rope_params = self.config.rope_parameters[layer_type]        ...

[View in documentation](modeling_modernbert.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...       base = config.rope_parameters[layer_type]["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_modernbert.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...ypes = list(set(config.layer_types))         self.rope_type = {}         for layer_type in self.layer_types: ...

[View in documentation](modeling_modernbert.py_docs.md)

### `rotary_dim`

Occurrences: 3

Context: ...for packed QKV.         cos, sin: (seqlen_rotary, rotary_dim / 2)         interleaved: if True, rotate pairs o...

[View in documentation](modeling_modernbert.py_docs.md)

### `rotary_emb`

Occurrences: 8

Context: ..."ModernBertAttention",     qkv: torch.Tensor,     rotary_emb: ModernBertUnpaddedRotaryEmbedding,     cu_seqlen...

[View in documentation](modeling_modernbert.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_modernbert.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...             inplace=True,         )          ctx.save_for_backward(cos, sin, cu_seqlens)         ctx.max_seqlen = ma...

[View in documentation](modeling_modernbert.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ...ward(ctx, do):         cos, sin, cu_seqlens = ctx.saved_tensors         do = do.contiguous()         total_nnz, _...

[View in documentation](modeling_modernbert.py_docs.md)

### `scale_base`

Occurrences: 2

Context: ...       return f"dim={self.dim}, base={self.base}, scale_base={self.scale_base}"   class ModernBertEmbeddings(n...

[View in documentation](modeling_modernbert.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...liding_window_mask      attn_output = (         F.scaled_dot_product_attention(             query,             key,             ...

[View in documentation](modeling_modernbert.py_docs.md)

### `sdpa_attention_forward`

Occurrences: 2

Context: ...         )     return (attn.view(bs, dim),)   def sdpa_attention_forward(     module: "ModernBertAttention",     qkv: torc...

[View in documentation](modeling_modernbert.py_docs.md)

### `seq_len`

Occurrences: 47

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,         layer_type: Option...

[View in documentation](modeling_modernbert.py_docs.md)

### `seqlen_offsets`

Occurrences: 3

Context: ...qk,             cos,             sin,             seqlen_offsets=0,             cu_seqlens=cu_seqlens,            ...

[View in documentation](modeling_modernbert.py_docs.md)

### `seqlen_rotary`

Occurrences: 1

Context: ...- input tensor for packed QKV.         cos, sin: (seqlen_rotary, rotary_dim / 2)         interleaved: if True, ro...

[View in documentation](modeling_modernbert.py_docs.md)

### `seqlens_in_batch`

Occurrences: 3

Context: ... unpadded_labels: (total_nnz) or None     """     seqlens_in_batch = attention_mask.sum(dim=-1, dtype=torch.int32)  ...

[View in documentation](modeling_modernbert.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...indow_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):             Mask to avoid perform...

[View in documentation](modeling_modernbert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...   return self.embeddings.tok_embeddings      def set_input_embeddings(self, value):         self.embeddings.tok_embeddi...

[View in documentation](modeling_modernbert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...dings(self):         return self.decoder      def set_output_embeddings(self, new_embeddings: nn.Linear):         self.de...

[View in documentation](modeling_modernbert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_modernbert.py_docs.md)

### `sliding_window_mask`

Occurrences: 34

Context: ...rch.Tensor,     attention_mask: torch.Tensor,     sliding_window_mask: torch.Tensor,     position_ids: Optional[torch.L...

[View in documentation](modeling_modernbert.py_docs.md)

### `sparse_pred_ignore_index`

Occurrences: 3

Context: ...tion = self.config.sparse_prediction         self.sparse_pred_ignore_index = self.config.sparse_pred_ignore_index          #...

[View in documentation](modeling_modernbert.py_docs.md)

### `sparse_prediction`

Occurrences: 3

Context: ...cab_size, bias=config.decoder_bias)          self.sparse_prediction = self.config.sparse_prediction         self.spar...

[View in documentation](modeling_modernbert.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...its = self.classifier(last_hidden_state)          start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_modernbert.py_docs.md)

### `start_positions`

Occurrences: 3

Context: ...ition_ids: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_modernbert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ernBertConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["ModernBertEmbedd...

[View in documentation](modeling_modernbert.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...: tuple[int, int],     bs: int,     dim: int,     target_dtype: torch.dtype = torch.bfloat16,     **_kwargs, ) -...

[View in documentation](modeling_modernbert.py_docs.md)

### `tok_embeddings`

Occurrences: 7

Context: ...nit__()         self.config = config         self.tok_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_modernbert.py_docs.md)

### `torch`

Occurrences: 206

Context: ...ontext from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_modernbert.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.n...

[View in documentation](modeling_modernbert.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.nn import BC...

[View in documentation](modeling_modernbert.py_docs.md)

### `total_nnz`

Occurrences: 17

Context: ...x_seqlen: Optional[int] = None,     ):         # (total_nnz, 3, nheads, headdim)         qkv = qkv.contiguous...

[View in documentation](modeling_modernbert.py_docs.md)

### `total_seqlen`

Occurrences: 1

Context: ...,     **_kwargs, ) -> tuple[torch.Tensor]:     # (total_seqlen, 3, nheads, headdim)     qkv = rotary_emb(qkv, cu...

[View in documentation](modeling_modernbert.py_docs.md)

### `total_unpadded_tokens`

Occurrences: 6

Context: ...ntion.         indices (`torch.Tensor` of shape `(total_unpadded_tokens,)`, *optional*):             Indices of the non-p...

[View in documentation](modeling_modernbert.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...(module: nn.Module, std: float):             init.trunc_normal_(                 module.weight,                 m...

[View in documentation](modeling_modernbert.py_docs.md)

### `typing`

Occurrences: 1

Context: ... Callable from contextlib import nullcontext from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_modernbert.py_docs.md)

### `unpadded_inputs`

Occurrences: 4

Context: ...batch, seqlen), int, labels      Returns:         unpadded_inputs: (total_nnz, ...), where total_nnz = number of to...

[View in documentation](modeling_modernbert.py_docs.md)

### `unpadded_labels`

Occurrences: 3

Context: ...npadded_position_ids: (total_nnz) or None         unpadded_labels: (total_nnz) or None     """     seqlens_in_batch...

[View in documentation](modeling_modernbert.py_docs.md)

### `unpadded_position_ids`

Occurrences: 3

Context: ... lengths         max_seqlen_in_batch: int         unpadded_position_ids: (total_nnz) or None         unpadded_labels: (to...

[View in documentation](modeling_modernbert.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_modernbert.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_modernbert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...        self.tok_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_modernbert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 2

Context: ...       if input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)          if batch_size...

[View in documentation](modeling_modernbert.py_docs.md)

### `warning_once`

Occurrences: 6

Context: ....config.reference_compile:                 logger.warning_once(                     "If `accelerate` split the m...

[View in documentation](modeling_modernbert.py_docs.md)

### `window_mask`

Occurrences: 2

Context: ...1 for positions within window, 0 outside)         window_mask = (             (distance <= self.config.local_at...

[View in documentation](modeling_modernbert.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...stic=module.deterministic_flash_attn,             window_size=local_attention,         )         attn = attn.to...

[View in documentation](modeling_modernbert.py_docs.md)

