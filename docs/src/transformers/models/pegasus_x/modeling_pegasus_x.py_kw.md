# Keywords: modeling_pegasus_x.py

**File**: `src/transformers/models/pegasus_x/modeling_pegasus_x.py`
**Keywords extracted**: 287

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartAttention with Bart->PegasusX class PegasusXAttention(nn.Mo...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `BartDecoderWrapper`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartDecoderWrapper with Bart->PegasusX class PegasusXDecoderWrapper(...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->PegasusX class PegasusXScaledWordEmbed...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `DimensionInfo`

Occurrences: 8

Context: ...= logging.get_logger(__name__)   @dataclass class DimensionInfo:     """Wrapper for dimension info."""      batch...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_pegasus_x.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """      def __init__(self, conf...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `FloatTensor`

Occurrences: 24

Context: ...tion.          Args:             global_q (`torch.FloatTensor`) of shape [batch_size, num_heads, global_len, di...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022, Google and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.global_self_attn_lay...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e for decoding             cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):      ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...onalEmbedding(embed_dim)         self.layers = nn.ModuleList(             [                 PegasusXEncoderLay...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `Optional`

Occurrences: 50

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusDecoderLayer`

Occurrences: 1

Context: ...*config.decoder_layers* layers. Each layer is a [`PegasusDecoderLayer`]      Args:         config: PegasusXConfig      ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, PegasusModel          >>> tokenizer = AutoTokenizer.from_pretr...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXAttention`

Occurrences: 3

Context: ...ling_bart.BartAttention with Bart->PegasusX class PegasusXAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXConfig`

Occurrences: 11

Context: ...ing, logging from .configuration_pegasus_x import PegasusXConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXDecoder`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class PegasusXDecoder(PegasusXPreTrainedModel):     """     Transformer...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXDecoderLayer`

Occurrences: 3

Context: ...d_hidden_states[:, pad_size:-pad_size, :]   class PegasusXDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXDecoderWrapper`

Occurrences: 1

Context: ...bart.BartDecoderWrapper with Bart->PegasusX class PegasusXDecoderWrapper(PegasusXPreTrainedModel):     """     This wrappe...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXEncoder`

Occurrences: 2

Context: ... = True     _can_compile_fullgraph = True   class PegasusXEncoder(PegasusXPreTrainedModel):     """     Transformer...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXEncoderLayer`

Occurrences: 4

Context: ...ut         return attn_output, attn_probs   class PegasusXEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXForConditionalGeneration`

Occurrences: 2

Context: ... generation (e.g. summarization).     """ ) class PegasusXForConditionalGeneration(PegasusXPreTrainedModel, GenerationMixin):     ba...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXGlobalLocalAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class PegasusXGlobalLocalAttention(nn.Module):     """Global + Local attention. For ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXModel`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class PegasusXModel(PegasusXPreTrainedModel):     _tied_weights_keys ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXPreTrainedModel`

Occurrences: 7

Context: ...s)         return outputs   @auto_docstring class PegasusXPreTrainedModel(PreTrainedModel):     config: PegasusXConfig     ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXScaledWordEmbedding`

Occurrences: 4

Context: ...BartScaledWordEmbedding with Bart->PegasusX class PegasusXScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PegasusXSinusoidalPositionalEmbedding`

Occurrences: 4

Context: ...r().forward(input_ids) * self.embed_scale   class PegasusXSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 8

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PEGASUS-X model."""  import math from collections...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, loggin...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...ltiplying with embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, pa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `_shape`

Occurrences: 7

Context: ...Linear(embed_dim, embed_dim, bias=False)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `activation_dropout`

Occurrences: 7

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `activation_fn`

Occurrences: 5

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...ize=config.block_size,             dropout=config.attention_dropout,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `attention_mask`

Occurrences: 51

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `attn_probs`

Occurrences: 14

Context: ...utput)          if output_attentions:             attn_probs = {"global": global_attn_probs, "local": local_at...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `attn_weights`

Occurrences: 21

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, logging from .configur...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...(PreTrainedModel):     config: PegasusXConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `batch_size`

Occurrences: 73

Context: ...nInfo:     """Wrapper for dimension info."""      batch_size: int  # batch size     seq_len: int  # token leng...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `batch_sizes`

Occurrences: 2

Context: ...s          Returns:             output of shape `[batch_sizes, length, features]`. where length will be padded ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `block_size`

Occurrences: 45

Context: ...# batch size     seq_len: int  # token length     block_size: int  # block size     num_heads: int  # num head...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `blocked_local_k`

Occurrences: 2

Context: ...ds, num_blocks, block_size, dim_per_head]         blocked_local_k = local_k.view(dim.batch_size, dim.num_heads, dim...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `blocked_local_q`

Occurrences: 3

Context: ...ds, num_blocks, block_size, dim_per_head]         blocked_local_q = local_q.view(dim.batch_size, dim.num_heads, dim...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `blocked_local_v`

Occurrences: 2

Context: ...ds, num_blocks, block_size, dim_per_head]         blocked_local_v = local_v.view(dim.batch_size, dim.num_heads, dim...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `cache`

Occurrences: 7

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...pyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...          else past_key_values         )          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `class`

Occurrences: 16

Context: ...ogger = logging.get_logger(__name__)   @dataclass class DimensionInfo:     """Wrapper for dimension info....

[View in documentation](modeling_pegasus_x.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... """PyTorch PEGASUS-X model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `compute_global_attention_representations`

Occurrences: 2

Context: ...     global_attn_output, global_attn_probs = self.compute_global_attention_representations(             global_q=global_q,             globa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `compute_local_attention_representations`

Occurrences: 2

Context: ...       local_attn_output, local_attn_probs = self.compute_local_attention_representations(             global_k=global_k,             globa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `configuration_pegasus_x`

Occurrences: 1

Context: ...ocstring, is_torchdynamo_compiling, logging from .configuration_pegasus_x import PegasusXConfig   logger = logging.get_logg...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The PEGASUS-X for conditional generation ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...uper().__init__()         self.embed_dim = config.d_model         self.self_attn = PegasusXGlobalLocalAtten...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...input_ids: Optional[torch.Tensor] = None,         decoder_attention_mask: Optional[torch.Tensor] = None,         encoder_o...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_input_ids`

Occurrences: 20

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_inputs`

Occurrences: 2

Context: ...s good for you", return_tensors="pt")         >>> decoder_inputs = tokenizer("Studies show that", return_tensors="...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 8

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.max_target_positions = config.max_po...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`PegasusDecoderLayer`] ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dim_per_head`

Occurrences: 26

Context: ...# num heads     hidden_dim: int  # hidden dim     dim_per_head: int  # dim per head     num_blocks: int  # num b...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `div_term`

Occurrences: 3

Context: ...     half_d_feature = self.embed_dim // 2         div_term = torch.exp(             torch.arange(half_d_feat...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embed_dim`

Occurrences: 63

Context: ...eddings of any length."""      def __init__(self, embed_dim, max_scale: int = 10000.0):         super().__ini...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embed_global`

Occurrences: 2

Context: ..., embed_scale=embed_scale         )          self.embed_global = nn.Embedding(config.num_global_tokens, embed_di...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...ts_embeds = self.embed_tokens(input_ids)          embed_pos = self.embed_positions(inputs_embeds)          hi...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embed_positions`

Occurrences: 7

Context: ...config.num_global_tokens, embed_dim)         self.embed_positions = PegasusXSinusoidalPositionalEmbedding(embed_dim...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embed_scale`

Occurrences: 13

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embed_tokens`

Occurrences: 10

Context: ...     Args:         config: PegasusXConfig         embed_tokens (nn.Embedding): output embedding     """      def...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[flo...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             block_size=config.block_size,       ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_attention_mask`

Occurrences: 10

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = PegasusXAttention(             self.embed_dim, ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         paddi...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Peg...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_outputs: Optional[tuple[torch.FloatTensor]] = None,      ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...)[None].expand(batch_size, -1)         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `extended_mask`

Occurrences: 4

Context: ...# [batch_size, global_len+padded_seq_len]         extended_mask = nn.functional.pad(mask, pad=(dim.global_len, 0)...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `final_layer_norm`

Occurrences: 5

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)         self.stagg...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `forward`

Occurrences: 14

Context: ...     """     This module overrides nn.Embeddings' forward by multiplying with embeddings scale.     """    ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `from`

Occurrences: 41

Context: ...ense. """PyTorch PEGASUS-X model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...gasusModel          >>> tokenizer = AutoTokenizer.from_pretrained("google/pegasus-x-large")         >>> model = Peg...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      def resiz...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...egasus_x import PegasusXConfig   logger = logging.get_logger(__name__)   @dataclass class DimensionInfo:     "...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `get_position_embeddings`

Occurrences: 7

Context: ...    self.embed_positions.to(self.device)      def get_position_embeddings(self) -> nn.Embedding:         """         Return...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global`

Occurrences: 12

Context: ..._blocks: int  # num blocks     global_len: int  # global length     padded_seq_len: int  # padded token se...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_and_local_k`

Occurrences: 2

Context: ... global_len+padded_seq_len, dim_per_head]         global_and_local_k = torch.cat([global_k, local_k], dim=2)         #...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_and_local_v`

Occurrences: 2

Context: ... global_len+padded_seq_len, dim_per_head]         global_and_local_v = torch.cat([global_v, local_v], dim=2)          ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_attn_output`

Occurrences: 6

Context: ...           bsz=dim.batch_size,         )          global_attn_output, global_attn_probs = self.compute_global_attentio...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_attn_probs`

Occurrences: 2

Context: ...atch_size,         )          global_attn_output, global_attn_probs = self.compute_global_attention_representations( ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_hidden_states`

Occurrences: 35

Context: ...       token_hidden_states: torch.Tensor,         global_hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_k`

Occurrences: 11

Context: ...            bsz=dim.batch_size,         )         global_k = self._shape(             self.k_proj(global_hid...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_len`

Occurrences: 28

Context: ...im per head     num_blocks: int  # num blocks     global_len: int  # global length     padded_seq_len: int  # ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_q`

Occurrences: 6

Context: ...ize, num_heads, global_len, dim_per_head]         global_q = self._shape(             self.q_proj(global_hid...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_residual`

Occurrences: 4

Context: ...     """         residual = hidden_states         global_residual = global_hidden_states          hidden_states = s...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_self_attn_layer_norm`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.global_self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `global_v`

Occurrences: 11

Context: ...            bsz=dim.batch_size,         )         global_v = self._shape(             self.v_proj(global_hid...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `half_d_feature`

Occurrences: 5

Context: ..._embeds.device, dtype=input_embeds.dtype)         half_d_feature = self.embed_dim // 2         div_term = torch.ex...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `hidden_dim`

Occurrences: 10

Context: ... # block size     num_heads: int  # num heads     hidden_dim: int  # hidden dim     dim_per_head: int  # dim p...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):                 Optionally, inste...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `hidden_states`

Occurrences: 111

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `input_embeds`

Occurrences: 9

Context: ...  @torch.no_grad()     def forward(         self, input_embeds: torch.Tensor, past_key_values_length: int = 0, p...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ...ng_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `input_ids_shape`

Occurrences: 1

Context: ...Tensor] = None     ) -> torch.Tensor:         """`input_ids_shape` is expected to be [bsz x seqlen]."""         bat...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `input_shape`

Occurrences: 7

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `inputs_embeds`

Occurrences: 38

Context: ...ut_ids=None,         attention_mask=None,         inputs_embeds=None,         output_attentions=None,         out...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `inverted_mask`

Occurrences: 3

Context: ...ue = torch.finfo(hidden_states.dtype).min         inverted_mask = 1.0 - attention_mask         attention_mask = i...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[PegasusXC...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `is_decoder`

Occurrences: 9

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, logging from .configuration_pegasus_x import Peg...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `k_proj`

Occurrences: 5

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ..._input_ids=decoder_inputs.input_ids)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ... config: Optional[PegasusXConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...oder_layers)             ]         )         self.layer_norm = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `layer_outputs`

Occurrences: 9

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...fix = "model"     _tied_weights_keys = {         "lm_head.weight": "model.shared.weight",     }      def __...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0])          masked_lm_los...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `local`

Occurrences: 10

Context: ...      attn_probs = {"global": global_attn_probs, "local": local_attn_probs}         else:             att...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `local_attn_output`

Occurrences: 8

Context: ...tion_mask,             dim=dim,         )         local_attn_output, local_attn_probs = self.compute_local_attention_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `local_attn_probs`

Occurrences: 2

Context: ...    dim=dim,         )         local_attn_output, local_attn_probs = self.compute_local_attention_representations(  ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `local_k`

Occurrences: 11

Context: ...            bsz=dim.batch_size,         )         local_k = self._shape(             self.k_proj(token_hidd...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `local_q`

Occurrences: 6

Context: ... num_heads, padded_seq_len, dim_per_head]         local_q = self._shape(             self.q_proj(token_hidd...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `local_v`

Occurrences: 11

Context: ...            bsz=dim.batch_size,         )         local_v = self._shape(             self.v_proj(token_hidd...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `mask_min_value`

Occurrences: 5

Context: ...n_dim]         pad_size = block_size // 2         mask_min_value = torch.finfo(hidden_states.dtype).min         pa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ntion_mask         attention_mask = inverted_mask.masked_fill(             inverted_mask.to(torch.bool),       ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...    lm_logits = self.lm_head(outputs[0])          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `math`

Occurrences: 4

Context: ...e License. """PyTorch PEGASUS-X model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `max_position_embeddings`

Occurrences: 9

Context: ...ken_id         self.max_source_positions = config.max_position_embeddings         embed_scale = math.sqrt(embed_dim) if con...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `max_scale`

Occurrences: 4

Context: ...any length."""      def __init__(self, embed_dim, max_scale: int = 10000.0):         super().__init__()      ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...   padding_idx = config.pad_token_id         self.max_source_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...layerdrop = config.decoder_layerdrop         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `modeling_bart`

Occurrences: 4

Context: ...q length   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ... -1, -1)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `new_num_position_embeddings`

Occurrences: 17

Context: ..._init()      def resize_position_embeddings(self, new_num_position_embeddings: int):         """         Resizes position embed...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...im         self.max_scale = max_scale      @torch.no_grad()     def forward(         self, input_embeds: to...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `num_blocks`

Occurrences: 18

Context: ...den dim     dim_per_head: int  # dim per head     num_blocks: int  # num blocks     global_len: int  # global ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `num_global_tokens`

Occurrences: 3

Context: ...al token hidden states                 *(seq_len, num_global_tokens, embed_dim)*             attention_mask (`torch.F...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `num_heads`

Occurrences: 54

Context: ...oken length     block_size: int  # block size     num_heads: int  # num heads     hidden_dim: int  # hidden d...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `output_attentions`

Occurrences: 50

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...eds=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `pad_len`

Occurrences: 3

Context: ...eq_len % self.config.block_size != 0:             pad_len = self.config.block_size - seq_len % self.config....

[View in documentation](modeling_pegasus_x.py_docs.md)

### `pad_local_tokens`

Occurrences: 2

Context: ...             hidden_states, attention_mask = self.pad_local_tokens(                 hidden_states=hidden_states, att...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `pad_size`

Occurrences: 8

Context: ...states: [batch_size, seq_len, hidden_dim]         pad_size = block_size // 2         mask_min_value = torch....

[View in documentation](modeling_pegasus_x.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `padded_hidden_states`

Occurrences: 6

Context: ...          hidden_states = self.unpad_local_tokens(padded_hidden_states=hidden_states, block_size=self.block_size)       ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `padded_mask`

Occurrences: 2

Context: ...pad=(0, 0, pad_size, pad_size),         )         padded_mask = torch.nn.functional.pad(             attention_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `padded_seq_len`

Occurrences: 20

Context: ...m blocks     global_len: int  # global length     padded_seq_len: int  # padded token seq length   # Copied from t...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `padding_idx`

Occurrences: 10

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `past_key_values`

Occurrences: 50

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...orward(         self, input_embeds: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...s: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def resize_position_embeddings(self, new_n...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `resize_position_embeddings`

Occurrences: 7

Context: ...inal processing         self.post_init()      def resize_position_embeddings(self, new_num_position_embeddings: int):         ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ve been shown that owning a dog is good for you", return_tensors="pt")         >>> decoder_inputs = tokenizer("Stu...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.embed_tokens = PegasusXSca...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = PegasusXGlobalLocalAttention(             embed...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `self_attn_cache`

Occurrences: 2

Context: ...seq_length, device=inputs_embeds.device)          self_attn_cache = (             past_key_values.self_attention_ca...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...=config.attention_dropout,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.globa...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `seq_len`

Occurrences: 23

Context: ...n info."""      batch_size: int  # batch size     seq_len: int  # token length     block_size: int  # block...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...icCache(config=self.config))          batch_size, seq_length = inputs_embeds.size()[:-1]         past_key_valu...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `stagger_blocks_this_layer`

Occurrences: 6

Context: ...adientCheckpointingLayer):     def __init__(self, stagger_blocks_this_layer: bool, config: PegasusXConfig):         super()._...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `stagger_local_blocks`

Occurrences: 1

Context: ...  stagger_blocks_this_layer=i % 2 == 1 and config.stagger_local_blocks, config=config                 )                 ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...egasusXConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = [r"PegasusXEncoder...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `token_hidden_states`

Occurrences: 10

Context: ...tiguous()      def forward(         self,         token_hidden_states: torch.Tensor,         global_hidden_states: torc...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `torch`

Occurrences: 119

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...umpy as np import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...n: int  # padded token seq length   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `transformers.models.bart.modeling_bart.BartAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bart.modeling_bart.BartAttention with Bart->PegasusX class PegasusXAttention(nn.Mo...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `transformers.models.bart.modeling_bart.BartDecoderWrapper`

Occurrences: 1

Context: ...lf.config.decoder_start_token_id)   # Copied from transformers.models.bart.modeling_bart.BartDecoderWrapper with Bart->PegasusX class PegasusXDecoderWrapper(...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `transformers.models.bart.modeling_bart.BartScaledWordEmbedding`

Occurrences: 1

Context: ...id)      return shifted_input_ids   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->PegasusX class PegasusXScaledWordEmbed...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...n: int  # padded token seq length   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...[None].expand(batch_size, -1, -1)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...e, device=input_embeds.device, dtype=torch.int64).type_as(input_embeds)             * -(np.log(float(self.m...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `unpad_local_tokens`

Occurrences: 2

Context: ...Undo the padding             hidden_states = self.unpad_local_tokens(padded_hidden_states=hidden_states, block_size=se...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `use_cache`

Occurrences: 29

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `v_proj`

Occurrences: 5

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...= PegasusXScaledWordEmbedding(             config.vocab_size, embed_dim, padding_idx, embed_scale=embed_scale ...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_pegasus_x.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_pegasus_x.py_docs.md)

