# Keywords: modeling_m2m_100.py

**File**: `src/transformers/models/m2m_100/modeling_m2m_100.py`
**Keywords extracted**: 250

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_m2m_100.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartAttention with Bart->M2M100 class M2M100Attention(nn.Module...

[View in documentation](modeling_m2m_100.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->M2M100 class M2M100ScaledWordEmbedding...

[View in documentation](modeling_m2m_100.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_m2m_100.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_m2m_100.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_m2m_100.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_m2m_100.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...om ...modeling_flash_attention_utils import (     FlashAttentionKwargs, ) from ...modeling_layers import GradientCheckpo...

[View in documentation](modeling_m2m_100.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_m2m_100.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...AttentionKwargs, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_m2m_100.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_m2m_100.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...oder_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_m2m_100.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_m2m_100.py_docs.md)

### `LongTensor`

Occurrences: 17

Context: ...r more detail.             cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):      ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100Attention`

Occurrences: 4

Context: ...deling_bart.BartAttention with Bart->M2M100 class M2M100Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100Config`

Occurrences: 11

Context: ...iling, logging from .configuration_m2m_100 import M2M100Config   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100Decoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class M2M100Decoder(M2M100PreTrainedModel):     """     Transformer d...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100DecoderLayer`

Occurrences: 4

Context: ...oderLayer with MBart->M2M100, MBART->M2M100 class M2M100DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100Encoder`

Occurrences: 2

Context: ... model     _can_compile_fullgraph = False   class M2M100Encoder(M2M100PreTrainedModel):     """     Transformer e...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100EncoderLayer`

Occurrences: 4

Context: ...oderLayer with MBart->M2M100, MBART->M2M100 class M2M100EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100ForConditionalGeneration`

Occurrences: 4

Context: ...d. Can be used for summarization.     """ ) class M2M100ForConditionalGeneration(M2M100PreTrainedModel, GenerationMixin):     base...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100Model`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class M2M100Model(M2M100PreTrainedModel):     _tied_weights_keys = ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100PreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class M2M100PreTrainedModel(PreTrainedModel):     config: M2M100Config     ba...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100ScaledWordEmbedding`

Occurrences: 4

Context: ...t.BartScaledWordEmbedding with Bart->M2M100 class M2M100ScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `M2M100SinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...r().forward(input_ids) * self.embed_scale   class M2M100SinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_m2m_100.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_m2m_100.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...f.padding_idx,         )         self.layers = nn.ModuleList([M2M100EncoderLayer(config) for _ in range(config...

[View in documentation](modeling_m2m_100.py_docs.md)

### `Optional`

Occurrences: 69

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_m2m_100.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_m2m_100.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 8

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_m2m_100.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch M2M100 model."""  import math from collections.ab...

[View in documentation](modeling_m2m_100.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create...

[View in documentation](modeling_m2m_100.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, loggin...

[View in documentation](modeling_m2m_100.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_m2m_100.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_m2m_100.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...ltiplying with embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, pa...

[View in documentation](modeling_m2m_100.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_m2m_100.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_m2m_100.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_m2m_100.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          sync...

[View in documentation](modeling_m2m_100.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if output_attentions else None          sync...

[View in documentation](modeling_m2m_100.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_m2m_100.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_m2m_100.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,         )         sel...

[View in documentation](modeling_m2m_100.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_m2m_100.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_m2m_100.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_m2m_100.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_m2m_100.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, logging from .configur...

[View in documentation](modeling_m2m_100.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...el(PreTrainedModel):     config: M2M100Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_m2m_100.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...er.get_lang_id("fr"))         >>> print(tokenizer.batch_decode(gen_tokens, skip_special_tokens=True))         ``...

[View in documentation](modeling_m2m_100.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `cache`

Occurrences: 6

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_m2m_100.py_docs.md)

### `cache_position`

Occurrences: 23

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_m2m_100.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...pyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_m2m_100.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch M2M100 model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_m2m_100.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ..._fsdp_managed_module from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_m2m_100.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import (  ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 3

Context: ...ns remain padded.             position_ids = self.create_position_ids_from_input_ids(                 input_ids, self.padding_idx, pas...

[View in documentation](modeling_m2m_100.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...mbeds.size()[:-1]             position_ids = self.create_position_ids_from_inputs_embeds(                 inputs_embeds, past_key_values_l...

[View in documentation](modeling_m2m_100.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_m2m_100.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_m2m_100.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_m2m_100.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_m2m_100.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The M2M100 Model with a language modeling...

[View in documentation](modeling_m2m_100.py_docs.md)

### `d_model`

Occurrences: 11

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = M2M100Attention(       ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_m2m_100.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_input_ids`

Occurrences: 19

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 7

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...or is_fsdp_managed_module(self)          for idx, decoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`M2M100DecoderLayer`]  ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_m2m_100.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_m2m_100.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_m2m_100.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_m2m_100.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_m2m_100.py_docs.md)

### `embed_dim`

Occurrences: 39

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_m2m_100.py_docs.md)

### `embed_pos`

Occurrences: 4

Context: ...ts_embeds = self.embed_tokens(input_ids)          embed_pos = self.embed_positions(input_ids, inputs_embeds) ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ..., embed_scale=embed_scale         )          self.embed_positions = M2M100SinusoidalPositionalEmbedding(           ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `embed_scale`

Occurrences: 13

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_m2m_100.py_docs.md)

### `embed_tokens`

Occurrences: 10

Context: ....      Args:         config: M2M100Config         embed_tokens (nn.Embedding): output embedding     """      def...

[View in documentation](modeling_m2m_100.py_docs.md)

### `embedding_dim`

Occurrences: 12

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[flo...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_attention_mask`

Occurrences: 10

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = M2M100Attention(             self.embed_dim,   ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...or is_fsdp_managed_module(self)          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`M2M...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...attention_mask=attention_mask,         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_m2m_100.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...#decoder-input-ids)              M2M100 uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_m2m_100.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...  >>> gen_tokens = model.generate(**model_inputs, forced_bos_token_id=tokenizer.get_lang_id("fr"))         >>> print(to...

[View in documentation](modeling_m2m_100.py_docs.md)

### `forward`

Occurrences: 13

Context: ...     """     This module overrides nn.Embeddings' forward by multiplying with embeddings scale.     """    ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...       >>> model = M2M100ForConditionalGeneration.from_pretrained("facebook/m2m100_418M")         >>> tokenizer = A...

[View in documentation](modeling_m2m_100.py_docs.md)

### `gen_tokens`

Occurrences: 2

Context: ...")          >>> # translate to French         >>> gen_tokens = model.generate(**model_inputs, forced_bos_token...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(        ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_lang_id`

Occurrences: 1

Context: ...ate(**model_inputs, forced_bos_token_id=tokenizer.get_lang_id("fr"))         >>> print(tokenizer.batch_decode(g...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_m2m_100 import M2M100Config   logger = logging.get_logger(__name__)   # Copied from transformers.models.bar...

[View in documentation](modeling_m2m_100.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_m2m_100.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_m2m_100.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_m2m_100.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):                 Optionally, inste...

[View in documentation](modeling_m2m_100.py_docs.md)

### `hidden_states`

Occurrences: 99

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_m2m_100.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_m2m_100.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_m2m_100.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_m2m_100.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ...ng_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_m2m_100.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_m2m_100.py_docs.md)

### `inputs_embeds`

Occurrences: 44

Context: ...input_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[M2M100Con...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...rationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 3

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, logging from .configuration_m2m_100 import M2M10...

[View in documentation](modeling_m2m_100.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_m2m_100.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_m2m_100.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_m2m_100.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_m2m_100.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...   config: Optional[M2M100Config] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ... _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_m2m_100.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ... zero3 all gpus must run in sync                  layer_outputs = encoder_layer(                     hidden_state...

[View in documentation](modeling_m2m_100.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...model_prefix = "model"     _tied_weights_keys = {"lm_head.weight": "model.shared.weight"}      def __init__...

[View in documentation](modeling_m2m_100.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0])          masked_lm_los...

[View in documentation](modeling_m2m_100.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ... labels = labels.to(lm_logits.device)             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_m2m_100.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_m2m_100.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_m2m_100.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...    lm_logits = self.lm_head(outputs[0])          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_m2m_100.py_docs.md)

### `math`

Occurrences: 5

Context: ... the License. """PyTorch M2M100 model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len + past_key_value...

[View in documentation](modeling_m2m_100.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ken_id         self.max_source_positions = config.max_position_embeddings         embed_scale = math.sqrt(embed_dim) if con...

[View in documentation](modeling_m2m_100.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_m2m_100.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_m2m_100.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ... = "Life is like a box of chocolates"         >>> model_inputs = tokenizer(text_to_translate, return_tensors="pt...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_bart`

Occurrences: 3

Context: ..._name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ding_idx   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import (     FlashAttentionKwargs, ) from ...mode...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tils import (     FlashAttentionKwargs, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_mbart`

Occurrences: 2

Context: ...weights   # Copied from transformers.models.mbart.modeling_mbart.MBartEncoderLayer with MBart->M2M100, MBART->M2M1...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_m2m_100.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(         self,         input_id...

[View in documentation](modeling_m2m_100.py_docs.md)

### `num_embeddings`

Occurrences: 9

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_m2m_100.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_m2m_100.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `output_attentions`

Occurrences: 47

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_m2m_100.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_m2m_100.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_m2m_100.py_docs.md)

### `padding_idx`

Occurrences: 30

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `past_key_values`

Occurrences: 50

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `past_key_values_length`

Occurrences: 13

Context: ...ts_embeds: Optional[torch.Tensor] = None,         past_key_values_length: int = 0,     ):         if input_ids is not None...

[View in documentation](modeling_m2m_100.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...ids. Any padded tokens remain padded.             position_ids = self.create_position_ids_from_input_ids(       ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_m2m_100.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_m2m_100.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_m2m_100.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_m2m_100.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ):         r"""      ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> model_inputs = tokenizer(text_to_translate, return_tensors="pt")          >>> # translate to French         ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.embed_tokens = M2M100Scale...

[View in documentation](modeling_m2m_100.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_m2m_100.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...    self.embed_dim = config.d_model          self.self_attn = M2M100Attention(             embed_dim=self.emb...

[View in documentation](modeling_m2m_100.py_docs.md)

### `self_attn_cache`

Occurrences: 2

Context: ...seq_length, device=inputs_embeds.device)          self_attn_cache = (             past_key_values.self_attention_ca...

[View in documentation](modeling_m2m_100.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...            config=config,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_m2m_100.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_m2m_100.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...       if input_ids is not None:             bsz, seq_len = input_ids.size()             # Create the posit...

[View in documentation](modeling_m2m_100.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...icCache(config=self.config))          batch_size, seq_length = inputs_embeds.size()[:-1]         past_key_valu...

[View in documentation](modeling_m2m_100.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_m2m_100.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_m2m_100.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_m2m_100.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...     >>> print(tokenizer.batch_decode(gen_tokens, skip_special_tokens=True))         ```         """         return_dic...

[View in documentation](modeling_m2m_100.py_docs.md)

### `skip_the_layer`

Occurrences: 6

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.la...

[View in documentation](modeling_m2m_100.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_m2m_100.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... M2M100Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["M2M100EncoderLay...

[View in documentation](modeling_m2m_100.py_docs.md)

### `synced_gpus`

Occurrences: 4

Context: ...ions = () if output_attentions else None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_m2m_100.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_m2m_100.py_docs.md)

### `text_to_translate`

Occurrences: 2

Context: ...m_pretrained("facebook/m2m100_418M")          >>> text_to_translate = "Life is like a box of chocolates"         >>> ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `torch`

Occurrences: 104

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_m2m_100.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.bart.modeling_bart.BartAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bart.modeling_bart.BartAttention with Bart->M2M100 class M2M100Attention(nn.Module...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.bart.modeling_bart.BartScaledWordEmbedding`

Occurrences: 1

Context: ...id)      return shifted_input_ids   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->M2M100 class M2M100ScaledWordEmbedding...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.mbart.modeling_mbart.MBartDecoderLayer`

Occurrences: 1

Context: ...eturn hidden_states, attn_weights   # Copied from transformers.models.mbart.modeling_mbart.MBartDecoderLayer with MBart->M2M100, MBART->M2M100 class M2M100Dec...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.mbart.modeling_mbart.MBartEncoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.mbart.modeling_mbart.MBartEncoderLayer with MBart->M2M100, MBART->M2M100 class M2M100Enc...

[View in documentation](modeling_m2m_100.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...alues_length      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_m2m_100.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_m2m_100.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_m2m_100.py_docs.md)

### `use_cache`

Occurrences: 25

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_m2m_100.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_m2m_100.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_m2m_100.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...s = M2M100ScaledWordEmbedding(             config.vocab_size, embed_dim, self.padding_idx, embed_scale=embed_s...

[View in documentation](modeling_m2m_100.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_m2m_100.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_m2m_100.py_docs.md)

