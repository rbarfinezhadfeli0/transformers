# Keywords: modeling_esm.py

**File**: `src/transformers/models/esm/modeling_esm.py`
**Keywords extracted**: 207

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_esm.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...tr(self, "crossattention"):                 raise AttributeError(                     f"If `encoder_hidden_states`...

[View in documentation](modeling_esm.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_esm.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_esm.py_docs.md)

### `BERT`

Occurrences: 3

Context: ...ag is False then it is handled in the same was as BERT/RoBERTa. If it is set to True, however,         #...

[View in documentation](modeling_esm.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_esm.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...ort (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     MaskedLMOutput,     SequenceClassifierOutput...

[View in documentation](modeling_esm.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...ass EsmEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_esm.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention...

[View in documentation](modeling_esm.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class EsmPooler(nn.Module):     def __init__(self...

[View in documentation](modeling_esm.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_esm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_esm.py_docs.md)

### `EsmAttention`

Occurrences: 3

Context: ...input_tensor         return hidden_states   class EsmAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_esm.py_docs.md)

### `EsmClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = EsmClassificationHead(config)          self.init_weights()          sel...

[View in documentation](modeling_esm.py_docs.md)

### `EsmConfig`

Occurrences: 2

Context: ...check_model_inputs from .configuration_esm import EsmConfig   logger = logging.get_logger(__name__)   def rot...

[View in documentation](modeling_esm.py_docs.md)

### `EsmContactPredictionHead`

Occurrences: 2

Context: ..._sin_cached).to(dtype=k.dtype),         )   class EsmContactPredictionHead(nn.Module):     """Performs symmetrization, apc, ...

[View in documentation](modeling_esm.py_docs.md)

### `EsmEmbeddings`

Occurrences: 3

Context: ...n(self.regression(attentions).squeeze(3))   class EsmEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_esm.py_docs.md)

### `EsmEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class EsmEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esm.py_docs.md)

### `EsmFoldTriangularSelfAttentionBlock`

Occurrences: 1

Context: ...rgs = False     _no_split_modules = ["EsmLayer", "EsmFoldTriangularSelfAttentionBlock", "EsmEmbeddings"]     _keys_to_ignore_on_load_un...

[View in documentation](modeling_esm.py_docs.md)

### `EsmForMaskedLM`

Occurrences: 3

Context: ...ntact_head(tokens, attns)   @auto_docstring class EsmForMaskedLM(EsmPreTrainedModel):     _tied_weights_keys = {"l...

[View in documentation](modeling_esm.py_docs.md)

### `EsmForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class EsmForSequenceClassification(EsmPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_esm.py_docs.md)

### `EsmForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class EsmForTokenClassification(EsmPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_esm.py_docs.md)

### `EsmIntermediate`

Occurrences: 2

Context: ...hidden_states)         return attn_output   class EsmIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esm.py_docs.md)

### `EsmLMHead`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, EsmLMHead):             init.zeros_(module.bias)      def g...

[View in documentation](modeling_esm.py_docs.md)

### `EsmLayer`

Occurrences: 4

Context: ...input_tensor         return hidden_states   class EsmLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_esm.py_docs.md)

### `EsmModel`

Occurrences: 5

Context: ...26400         return None   @auto_docstring class EsmModel(EsmPreTrainedModel):     """      The model can b...

[View in documentation](modeling_esm.py_docs.md)

### `EsmOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EsmOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esm.py_docs.md)

### `EsmPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class EsmPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esm.py_docs.md)

### `EsmPreTrainedModel`

Occurrences: 6

Context: ...     return pooled_output   @auto_docstring class EsmPreTrainedModel(PreTrainedModel):     config: EsmConfig     base_...

[View in documentation](modeling_esm.py_docs.md)

### `EsmSelfAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class EsmSelfAttention(nn.Module):     def __init__(self, config, positi...

[View in documentation](modeling_esm.py_docs.md)

### `EsmSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class EsmSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esm.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[...

[View in documentation](modeling_esm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_esm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 Meta and The HuggingFace Inc. team. All rights reserved. # Copyright (c) 2...

[View in documentation](modeling_esm.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ...yer_norm_before:             self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_esm.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...tentions]:         r"""         input_ids (`torch.LongTensor` of shape `((batch_size, sequence_length))`):    ...

[View in documentation](modeling_esm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([EsmLayer(config) for _ in range(config.num_hidde...

[View in documentation](modeling_esm.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_esm.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_esm impor...

[View in documentation](modeling_esm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_esm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_esm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ESM model."""  import math from collections.abc i...

[View in documentation](modeling_esm.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...Rotary position embeddings based on those in     [RoFormer](https://huggingface.co/docs/transformers/model_d...

[View in documentation](modeling_esm.py_docs.md)

### `RotaryEmbedding`

Occurrences: 2

Context: ...ormalized = x - avg     return normalized   class RotaryEmbedding(torch.nn.Module):     """     Rotary position emb...

[View in documentation](modeling_esm.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...    if not self.is_decoder:                 raise RuntimeError(f"{self} should be used as a decoder model if cro...

[View in documentation](modeling_esm.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...oolingAndCrossAttentions,     MaskedLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_esm.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...MaskedLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_esm.py_docs.md)

### `TransformersKwargs`

Occurrences: 10

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_esm.py_docs.md)

### `Unpack`

Occurrences: 10

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_esm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_esm.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, dim: int):         super().__init__()      ...

[View in documentation](modeling_esm.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_esm.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...),         ],     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_esm.py_docs.md)

### `_update_cos_sin_tables`

Occurrences: 2

Context: ...d = None         self._sin_cached = None      def _update_cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.sh...

[View in documentation](modeling_esm.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...m"     supports_gradient_checkpointing = True     accepts_loss_kwargs = False     _no_split_modules = ["EsmLayer", "Esm...

[View in documentation](modeling_esm.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_esm.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...ard pass.     """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_esm.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_esm.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...-1)     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(x, cos, sin):     cos = cos[:, :, : x.shape[-2], ...

[View in documentation](modeling_esm.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_esm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...otary_embeddings(query_layer, key_layer)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_esm.py_docs.md)

### `attention_mask`

Occurrences: 57

Context: ...rd(         self,         input_ids=None,         attention_mask=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_esm.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...wargs: Unpack[TransformersKwargs],     ):         attention_output = self.attention(             hidden_states,     ...

[View in documentation](modeling_esm.py_docs.md)

### `attention_output_ln`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         attention_output_ln = self.LayerNorm(attention_output)         interm...

[View in documentation](modeling_esm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...elf.all_head_size)          self.dropout = config.attention_probs_dropout_prob          self.rotary_embeddings = None         se...

[View in documentation](modeling_esm.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_esm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_esm.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_esm.py_docs.md)

### `average_product_correct`

Occurrences: 2

Context: ...iction."     return x + x.transpose(-1, -2)   def average_product_correct(x):     "Perform average product correct, used fo...

[View in documentation](modeling_esm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: EsmConfig     base_model_prefix = "esm"     supports_gradient_checkpointing = Tru...

[View in documentation](modeling_esm.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...     attentions = attentions[..., 1:, 1:]         batch_size, layers, heads, seqlen, _ = attentions.size()    ...

[View in documentation](modeling_esm.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...eneration, creating values on the fly             cache_position=torch.arange(inputs_embeds.shape[1], device=input...

[View in documentation](modeling_esm.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modeling_esm.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_esm import EsmConfig   logger...

[View in documentation](modeling_esm.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_esm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...cense. """PyTorch ESM model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_esm.py_docs.md)

### `configuration_esm`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_esm import EsmConfig   logger = logging.get_logger(__...

[View in documentation](modeling_esm.py_docs.md)

### `contact_head`

Occurrences: 2

Context: ...fig) if add_pooling_layer else None          self.contact_head = EsmContactPredictionHead(             in_featur...

[View in documentation](modeling_esm.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...itialization as init from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_esm.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_esm.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...ens remain padded.                 position_ids = create_position_ids_from_input_ids(input_ids, self.padding_idx)             else:   ...

[View in documentation](modeling_esm.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if inputs_embeds is None:...

[View in documentation](modeling_esm.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...tion, index=1, layer_name="attention")],         "cross_attentions": [             OutputRecorder(EsmSelfAttention, ...

[View in documentation](modeling_esm.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_esm.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...self.bias         return x   @auto_docstring(     custom_intro="""     ESM Model transformer with a sequence cla...

[View in documentation](modeling_esm.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_esm.py_docs.md)

### `emb_layer_norm_after`

Occurrences: 3

Context: ...in range(config.num_hidden_layers)])         self.emb_layer_norm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_esm.py_docs.md)

### `emb_layer_norm_before`

Occurrences: 1

Context: ...dding_idx=config.pad_token_id)          if config.emb_layer_norm_before:             self.layer_norm = nn.LayerNorm(confi...

[View in documentation](modeling_esm.py_docs.md)

### `embedding_output`

Occurrences: 5

Context: ...ttention_mask=encoder_attention_mask,             embedding_output=inputs_embeds,             encoder_hidden_states=...

[View in documentation](modeling_esm.py_docs.md)

### `embedding_scale`

Occurrences: 1

Context: ...!) in future then we need to support an         # embedding_scale factor here.         embeddings = inputs_embeds  ...

[View in documentation](modeling_esm.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_esm.py_docs.md)

### `encoder_attention_mask`

Occurrences: 25

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         **kw...

[View in documentation](modeling_esm.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_esm.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...         past_key_values=None,         )          encoder_outputs = self.encoder(             inputs_embeds,       ...

[View in documentation](modeling_esm.py_docs.md)

### `eos_idx`

Occurrences: 4

Context: ...     in_features: int,         bias=True,         eos_idx: int = 2,     ):         super().__init__()      ...

[View in documentation](modeling_esm.py_docs.md)

### `eos_mask`

Occurrences: 5

Context: ...s):         # remove eos token attentions         eos_mask = tokens.ne(self.eos_idx).to(attentions)         ...

[View in documentation](modeling_esm.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ng symbols     are ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: t...

[View in documentation](modeling_esm.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...wargs,             )          layer_output = self.feed_forward_chunk(attention_output)         return layer_output    ...

[View in documentation](modeling_esm.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_esm.py_docs.md)

### `forward`

Occurrences: 18

Context: ...eturn self._cos_cached, self._sin_cached      def forward(self, q: torch.Tensor, k: torch.Tensor) -> tuple[...

[View in documentation](modeling_esm.py_docs.md)

### `gelu`

Occurrences: 5

Context: ...  return (x * cos) + (rotate_half(x) * sin)   def gelu(x):     """     This is the gelu implementation f...

[View in documentation](modeling_esm.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_esm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_esm import EsmConfig   logger = logging.get_logger(__name__)   def rotate_half(x):     x1, x2 = x.ch...

[View in documentation](modeling_esm.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...d):             init.zeros_(module.bias)      def get_output_embeddings(self):         # NOTE: get_output_embeddings() mu...

[View in documentation](modeling_esm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...den_size, eps=config.layer_norm_eps)         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_esm.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...erived from) scales attention logits down by sqrt(head_dim).         # ESM scales the query down by the same...

[View in documentation](modeling_esm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...m = None         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_esm.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...ze, seq_length = hidden_states.shape[:-1]         hidden_shape = (batch_size, seq_length, -1, self.attention_hea...

[View in documentation](modeling_esm.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)          if con...

[View in documentation](modeling_esm.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...attention      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_esm.py_docs.md)

### `hidden_states_ln`

Occurrences: 2

Context: ...wargs: Unpack[TransformersKwargs],     ):         hidden_states_ln = self.LayerNorm(hidden_states)         attn_outp...

[View in documentation](modeling_esm.py_docs.md)

### `in_features`

Occurrences: 5

Context: ...tures"""      def __init__(         self,         in_features: int,         bias=True,         eos_idx: int = 2...

[View in documentation](modeling_esm.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...A.     mask = input_ids.ne(padding_idx).int()     incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask ...

[View in documentation](modeling_esm.py_docs.md)

### `init_weights`

Occurrences: 3

Context: ...   self.lm_head = EsmLMHead(config)          self.init_weights()          self.post_init()      def get_output_e...

[View in documentation](modeling_esm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...masking_utils import create_bidir...

[View in documentation](modeling_esm.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_esm.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ..._token_id      def forward(         self,         input_ids=None,         attention_mask=None,         positi...

[View in documentation](modeling_esm.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_esm.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_esm.py_docs.md)

### `inputs_embeds`

Occurrences: 28

Context: ...ion_mask=None,         position_ids=None,         inputs_embeds=None,     ):         if position_ids is None:    ...

[View in documentation](modeling_esm.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...put_ln = self.LayerNorm(attention_output)         intermediate_output = self.intermediate(attention_output_ln)         ...

[View in documentation](modeling_esm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_esm.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ... depend on their relative positions.     """      inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_esm.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...r         self.layer_idx = layer_idx         self.is_causal = self.is_decoder and not is_cross_attention     ...

[View in documentation](modeling_esm.py_docs.md)

### `is_cross_attention`

Occurrences: 9

Context: ...ig, position_embedding_type=None, layer_idx=None, is_cross_attention=False):         super().__init__()         self.c...

[View in documentation](modeling_esm.py_docs.md)

### `is_decoder`

Occurrences: 12

Context: ... For BC we apply scaling before RoPE         self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modeling_esm.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...if is_cross_attention else attention_mask         key_layer = self.key(current_states).view(hidden_shape).tra...

[View in documentation](modeling_esm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...        return BaseModelOutputWithCrossAttentions(last_hidden_state=hidden_states)   # Copied from transformers.model...

[View in documentation](modeling_esm.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...nit__(self, config, position_embedding_type=None, layer_idx=None, is_cross_attention=False):         super()....

[View in documentation](modeling_esm.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...Unpack[TransformersKwargs],     ):         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_esm.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...ions": [OutputRecorder(EsmSelfAttention, index=1, layer_name="attention")],         "cross_attentions": [     ...

[View in documentation](modeling_esm.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...if config.emb_layer_norm_before:             self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_esm.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         else:             self.layer_norm = None...

[View in documentation](modeling_esm.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...                 **kwargs,             )          layer_output = self.feed_forward_chunk(attention_output)      ...

[View in documentation](modeling_esm.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...M(EsmPreTrainedModel):     _tied_weights_keys = {"lm_head.decoder.weight": "esm.embeddings.word_embeddings....

[View in documentation](modeling_esm.py_docs.md)

### `loss_fct`

Occurrences: 11

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()              labels = labels...

[View in documentation](modeling_esm.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: torch.Tensor x:      Retu...

[View in documentation](modeling_esm.py_docs.md)

### `mask_ratio_observed`

Occurrences: 2

Context: ...k is not None else input_ids.shape[1]             mask_ratio_observed = (input_ids == self.mask_token_id).sum(-1).float...

[View in documentation](modeling_esm.py_docs.md)

### `mask_ratio_train`

Occurrences: 2

Context: ...lf.mask_token_id).unsqueeze(-1), 0.0)             mask_ratio_train = 0.15 * 0.8  # Hardcoded as the ratio used in al...

[View in documentation](modeling_esm.py_docs.md)

### `mask_token_id`

Occurrences: 4

Context: ...token_dropout = config.token_dropout         self.mask_token_id = config.mask_token_id      def forward(         ...

[View in documentation](modeling_esm.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ... is not None:             embeddings = embeddings.masked_fill((input_ids == self.mask_token_id).unsqueeze(-1), ...

[View in documentation](modeling_esm.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_esm.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...s  from ... import initialization as init from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_esm.py_docs.md)

### `math`

Occurrences: 2

Context: ...der the License. """PyTorch ESM model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_esm.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_esm.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...oFormer](https://huggingface.co/docs/transformers/model_doc/roformer). Query and keys are transformed by rota...

[View in documentation](modeling_esm.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ...t_shape)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_esm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_esm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_esm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_esm.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_esm.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_esm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...e="crossattention"),         ],     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_esm.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ... = config          if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_esm.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...oduleList([EsmLayer(config) for _ in range(config.num_hidden_layers)])         self.emb_layer_norm_after = nn.LayerNo...

[View in documentation](modeling_esm.py_docs.md)

### `num_labels`

Occurrences: 15

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_esm.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_esm.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ... attention_mask=attention_mask, return_dict=True, output_attentions=True).attentions         attns = torch.stack(attn...

[View in documentation](modeling_esm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)          if config.emb_layer_norm_before:       ...

[View in documentation](modeling_esm.py_docs.md)

### `padding_idx`

Occurrences: 11

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)          if config.emb_layer...

[View in documentation](modeling_esm.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...ape[1], device=inputs_embeds.device),             past_key_values=None,         )          encoder_outputs = self.e...

[View in documentation](modeling_esm.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_esm.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,         )      # Copied from trans...

[View in documentation](modeling_esm.py_docs.md)

### `position_embedding_type`

Occurrences: 10

Context: ... memory and exported when serialized         self.position_embedding_type = getattr(config, "position_embedding_type", "abs...

[View in documentation](modeling_esm.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...on_embedding_type == "absolute":             self.position_embeddings = nn.Embedding(                 config.max_positi...

[View in documentation](modeling_esm.py_docs.md)

### `position_ids`

Occurrences: 22

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_esm.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_esm.py_docs.md)

### `predict_contacts`

Occurrences: 3

Context: ...n attention_mask, encoder_attention_mask      def predict_contacts(self, tokens, attention_mask):         attns = se...

[View in documentation](modeling_esm.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modeling_esm.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...els.to(logits.device)              if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_esm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_esm.py_docs.md)

### `query_layer`

Occurrences: 6

Context: ...eq_length, -1, self.attention_head_size)          query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_esm.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ..."      inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int):         super...

[View in documentation](modeling_esm.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...tns = self(tokens, attention_mask=attention_mask, return_dict=True, output_attentions=True).attentions         ...

[View in documentation](modeling_esm.py_docs.md)

### `rotary_embeddings`

Occurrences: 3

Context: ...config.attention_probs_dropout_prob          self.rotary_embeddings = None         self.position_embedding_type = pos...

[View in documentation](modeling_esm.py_docs.md)

### `rotate_half`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def rotate_half(x):     x1, x2 = x.chunk(2, dim=-1)     return to...

[View in documentation](modeling_esm.py_docs.md)

### `seq_dimension`

Occurrences: 4

Context: ...d = None      def _update_cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.shape[seq_dimension]     ...

[View in documentation](modeling_esm.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.shape[seq_dimension]          # Reset the tab...

[View in documentation](modeling_esm.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = EsmAttention(config)...

[View in documentation](modeling_esm.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...    ) -> tuple[torch.Tensor]:         batch_size, seq_length = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_esm.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_esm.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...ion_mask,             **kwargs,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_esm.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_esm.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_esm.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_esm.py_docs.md)

### `src_lengths`

Occurrences: 2

Context: ...o used in all ESM model training runs             src_lengths = attention_mask.sum(-1) if attention_mask is not...

[View in documentation](modeling_esm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig: EsmConfig     base_model_prefix = "esm"     supports_gradient_checkpointing = True     accepts_loss_kwargs = False     _no_sp...

[View in documentation](modeling_esm.py_docs.md)

### `symmetrize`

Occurrences: 2

Context: ...0.5 * (1.0 + torch.erf(x / math.sqrt(2.0)))   def symmetrize(x):     "Make layer symmetric in final two dimens...

[View in documentation](modeling_esm.py_docs.md)

### `token_dropout`

Occurrences: 4

Context: ...g_idx=self.padding_idx             )         self.token_dropout = config.token_dropout         self.mask_token_id...

[View in documentation](modeling_esm.py_docs.md)

### `torch`

Occurrences: 76

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_esm.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_esm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...utput=pooled_output,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modeling_esm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...(last_hidden_state=hidden_states)   # Copied from transformers.models.bert.modeling_bert.BertPooler class EsmPooler(nn.Module):     def __init__(self...

[View in documentation](modeling_esm.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ....unsqueeze(0).expand(input_shape)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_esm.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...h.arange(x.shape[seq_dimension], device=x.device).type_as(self.inv_freq)             freqs = torch.outer(t,...

[View in documentation](modeling_esm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_esm.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_layer = self.value(current_states).view(hidden_shape).t...

[View in documentation](modeling_esm.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_esm.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_esm.py_docs.md)

