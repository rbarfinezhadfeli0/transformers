# Keywords: modeling_xglm.py

**File**: `src/transformers/models/xglm/modeling_xglm.py`
**Keywords extracted**: 168

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_xglm.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->XGLM class XGLMScaledWordEmbedding(nn....

[View in documentation](modeling_xglm.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions, CausalLMOutputWithCrossAttentions from ...modeli...

[View in documentation](modeling_xglm.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_xglm.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_xglm.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_xglm.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_xglm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_xglm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...sal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_xglm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2021 The Fairseq Authors The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_xglm.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_xglm.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...  )             self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)          self.self_attn_layer_nor...

[View in documentation](modeling_xglm.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...e decoder.         encoder_attention_mask (`torch.LongTensor` of shape `(batch_size, encoder_sequence_length)`...

[View in documentation](modeling_xglm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ....pad_token_id,         )         self.layers = nn.ModuleList([XGLMDecoderLayer(config, layer_idx=i) for i in r...

[View in documentation](modeling_xglm.py_docs.md)

### `MusicgenDecoderLayer`

Occurrences: 1

Context: ...om transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward     def forward(         self,         hi...

[View in documentation](modeling_xglm.py_docs.md)

### `Optional`

Occurrences: 48

Context: ...ch XGLM model."""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_xglm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...WithCrossAttentions from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_xglm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch XGLM model."""  import math from typing import Op...

[View in documentation](modeling_xglm.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMAttention`

Occurrences: 3

Context: ...seq_len, self.weights.shape[-1]).detach()   class XGLMAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMConfig`

Occurrences: 4

Context: ...ocstring, logging from .configuration_xglm import XGLMConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMDecoderLayer`

Occurrences: 3

Context: ...return attn_output, attn_weights_reshaped   class XGLMDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class XGLMForCausalLM(XGLMPreTrainedModel, GenerationMixin):     base_m...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMModel`

Occurrences: 3

Context: ...es = ["XGLMDecoderLayer"]   @auto_docstring class XGLMModel(XGLMPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMPreTrainedModel`

Occurrences: 4

Context: ...)          return outputs   @auto_docstring class XGLMPreTrainedModel(PreTrainedModel):     config: XGLMConfig     base...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMScaledWordEmbedding`

Occurrences: 2

Context: ...art.BartScaledWordEmbedding with Bart->XGLM class XGLMScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_xglm.py_docs.md)

### `XGLMSinusoidalPositionalEmbedding`

Occurrences: 2

Context: ...r().forward(input_ids) * self.embed_scale   class XGLMSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_xglm.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...ltiplying with embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, pa...

[View in documentation](modeling_xglm.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_causal_attention_mask from ...modeli...

[View in documentation](modeling_xglm.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          if config.ad...

[View in documentation](modeling_xglm.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_xglm.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_xglm.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...ut = config.activation_dropout          if config.add_cross_attention:             self.encoder_attn = XGLMAttention(  ...

[View in documentation](modeling_xglm.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_xglm.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_xglm.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_xglm.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...onfig.attention_heads,             dropout=config.attention_dropout,             is_decoder=True,             layer_i...

[View in documentation](modeling_xglm.py_docs.md)

### `attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_xglm.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_xglm.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_xglm.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_xglm.py_docs.md)

### `attn_weights`

Occurrences: 21

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_xglm.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_xglm.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_xglm import XGLMConf...

[View in documentation](modeling_xglm.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...odel(PreTrainedModel):     config: XGLMConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_xglm.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...der_hidden_states (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optiona...

[View in documentation](modeling_xglm.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_xglm.py_docs.md)

### `cache_position`

Occurrences: 16

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_xglm.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_xglm.py_docs.md)

### `configuration_xglm`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_xglm import XGLMConfig   logger = logging.get_logger(_...

[View in documentation](modeling_xglm.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_xglm.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_xglm.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_xglm.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_xglm.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_xglm.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The XGLM Model transformer with a languag...

[View in documentation](modeling_xglm.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = XGLMAttention(         ...

[View in documentation](modeling_xglm.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_xglm.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_xglm.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_xglm.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_xglm.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_xglm.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_xglm.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_xglm.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ..., embed_scale=embed_scale         )          self.embed_positions = XGLMSinusoidalPositionalEmbedding(             ...

[View in documentation](modeling_xglm.py_docs.md)

### `embed_scale`

Occurrences: 7

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_xglm.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ..._(self, config: XGLMConfig):         r"""         embed_tokens (`nn.Embedding`, *optional*):             output ...

[View in documentation](modeling_xglm.py_docs.md)

### `embedding_dim`

Occurrences: 12

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[flo...

[View in documentation](modeling_xglm.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_xglm.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...  if config.add_cross_attention:             self.encoder_attn = XGLMAttention(                 embed_dim=self.e...

[View in documentation](modeling_xglm.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...yer_idx=layer_idx,             )             self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)          self.self...

[View in documentation](modeling_xglm.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_xglm.py_docs.md)

### `encoder_sequence_length`

Occurrences: 4

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):             Sequence...

[View in documentation](modeling_xglm.py_docs.md)

### `ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.ffn_dim)         self.fc2 = nn.Linear(config.ffn_dim, sel...

[View in documentation](modeling_xglm.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...near(config.ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      # Copied from...

[View in documentation](modeling_xglm.py_docs.md)

### `forward`

Occurrences: 10

Context: ...     """     This module overrides nn.Embeddings' forward by multiplying with embeddings scale.     """    ...

[View in documentation](modeling_xglm.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, po...

[View in documentation](modeling_xglm.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_xglm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_xglm import XGLMConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bar...

[View in documentation](modeling_xglm.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         a...

[View in documentation](modeling_xglm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_xglm.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_xglm.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modeling_xglm.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):             Sequence of hidden-st...

[View in documentation](modeling_xglm.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_xglm.py_docs.md)

### `hidden_states`

Occurrences: 56

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_xglm.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_xglm.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ....embed_scale = embed_scale      def forward(self, input_ids: torch.Tensor):         return super().forward(in...

[View in documentation](modeling_xglm.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_xglm.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_xglm.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          bsz, tgt_...

[View in documentation](modeling_xglm.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_xglm.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_xglm.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_xglm.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_xglm.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_xglm.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_xglm.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_xglm.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...lse,         bias: Optional[bool] = True,         layer_idx: Optional[bool] = None,     ):         super().__...

[View in documentation](modeling_xglm.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ... for i in range(config.num_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_xglm.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_xglm.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_xglm.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...model_prefix = "model"     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_xglm.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_xglm.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_xglm.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_xglm.py_docs.md)

### `math`

Occurrences: 3

Context: ...er the License. """PyTorch XGLM model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_xglm.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ...ze()         position_ids += self.offset          max_pos = 2 + seq_len + past_key_values_length         if...

[View in documentation](modeling_xglm.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ken_id         self.max_target_positions = config.max_position_embeddings         embed_scale = math.sqrt(config.d_model) i...

[View in documentation](modeling_xglm.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_xglm.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_ca...

[View in documentation](modeling_xglm.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->XGLM class XGL...

[View in documentation](modeling_xglm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...n_mask, _prepare_4d_causal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_xglm.py_docs.md)

### `modeling_musicgen`

Occurrences: 1

Context: ...)      # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward     def forward(    ...

[View in documentation](modeling_xglm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions,...

[View in documentation](modeling_xglm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ntions, CausalLMOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_xglm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, position_ids: Optional[to...

[View in documentation](modeling_xglm.py_docs.md)

### `num_embeddings`

Occurrences: 8

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_xglm.py_docs.md)

### `num_heads`

Occurrences: 21

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: Optional[float] = 0.0,    ...

[View in documentation](modeling_xglm.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.num_layers)])         self.layer_norm = nn.LayerNorm(config....

[View in documentation](modeling_xglm.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_xglm.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_xglm.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_xglm.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_xglm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...onfig.layerdrop         self.padding_idx = config.pad_token_id         self.max_target_positions = config.max_po...

[View in documentation](modeling_xglm.py_docs.md)

### `padding_idx`

Occurrences: 14

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_xglm.py_docs.md)

### `past_key_values`

Occurrences: 33

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_xglm.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ...elf, position_ids: Optional[torch.Tensor] = None, past_key_values_length: int = 0):         bsz, seq_len = position_ids.si...

[View in documentation](modeling_xglm.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...pe())      @torch.no_grad()     def forward(self, position_ids: Optional[torch.Tensor] = None, past_key_values_l...

[View in documentation](modeling_xglm.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_xglm.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_xglm.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_xglm.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...on else tgt_len          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_xglm.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_xglm.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_xglm.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...embed_scale = math.sqrt(config.d_model) if config.scale_embedding else 1.0          self.embed_tokens = XGLMScaledW...

[View in documentation](modeling_xglm.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_xglm.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    self.embed_dim = config.d_model          self.self_attn = XGLMAttention(             embed_dim=self.embed...

[View in documentation](modeling_xglm.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...norm = nn.LayerNorm(self.embed_dim)          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_xglm.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_xglm.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...e, past_key_values_length: int = 0):         bsz, seq_len = position_ids.size()         position_ids += sel...

[View in documentation](modeling_xglm.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_xglm.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_xglm.py_docs.md)

### `src_len`

Occurrences: 14

Context: ...   bsz, tgt_len, _ = hidden_states.size()         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_xglm.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d...

[View in documentation](modeling_xglm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...g: XGLMConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["XGLMDecoderLayer...

[View in documentation](modeling_xglm.py_docs.md)

### `tgt_len`

Occurrences: 18

Context: ...tion = key_value_states is not None          bsz, tgt_len, _ = hidden_states.size()         src_len = key_v...

[View in documentation](modeling_xglm.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask ...

[View in documentation](modeling_xglm.py_docs.md)

### `torch`

Occurrences: 67

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_xglm.py_docs.md)

### `transformers.models.bart.modeling_bart.BartScaledWordEmbedding`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->XGLM class XGLMScaledWordEmbedding(nn....

[View in documentation](modeling_xglm.py_docs.md)

### `transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward`

Occurrences: 1

Context: ...= nn.LayerNorm(self.embed_dim)      # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_xglm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """PyTorch XGLM model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_xglm.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_xglm.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_xglm.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_xglm.py_docs.md)

### `value_states`

Occurrences: 11

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_xglm.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...ens = XGLMScaledWordEmbedding(             config.vocab_size, config.d_model, self.padding_idx, embed_scale=em...

[View in documentation](modeling_xglm.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_xglm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache = True` is incom...

[View in documentation](modeling_xglm.py_docs.md)

