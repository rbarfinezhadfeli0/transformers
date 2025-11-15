# Keywords: modeling_pix2struct.py

**File**: `src/transformers/models/pix2struct/modeling_pix2struct.py`
**Keywords extracted**: 301

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_pix2struct.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_pix2struct.py_docs.md)

### `AutoImageProcessor`

Occurrences: 1

Context: ...ixel values. These values can be obtained using [`AutoImageProcessor`]. See             [`Pix2StructVisionImageProcess...

[View in documentation](modeling_pix2struct.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...import Image         >>> from transformers import AutoProcessor, Pix2StructVisionModel          >>> image_process...

[View in documentation](modeling_pix2struct.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...eft.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     CausalLMOutp...

[View in documentation](modeling_pix2struct.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     CausalLMOutputWithCrossAttentions,     Seq2S...

[View in documentation](modeling_pix2struct.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_pix2struct.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_pix2struct.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...abels.to(logits.device)             loss_fct = nn.CrossEntropyLoss(ignore_index=-100, reduction="mean")             ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `DenseReluDense`

Occurrences: 2

Context: ...tConfig):         super().__init__()         self.DenseReluDense = Pix2StructTextDenseGatedActDense(config)       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_pix2struct.py_docs.md)

### `EncDecAttention`

Occurrences: 1

Context: ...Attention->Pix2StructTextLayerCrossAttention,self.EncDecAttention->self.attention,config.d_model->config.hidden_siz...

[View in documentation](modeling_pix2struct.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_pix2struct.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...]:         r"""         flattened_patches (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_chan...

[View in documentation](modeling_pix2struct.py_docs.md)

### `FusedRMSNorm`

Occurrences: 3

Context: ..._states   try:     from apex.normalization import FusedRMSNorm      Pix2StructLayerNorm = FusedRMSNorm      logg...

[View in documentation](modeling_pix2struct.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_pix2struct.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_pix2struct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. & Google team. All rights reserved. # # Lice...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Image`

Occurrences: 6

Context: ...  >>> import requests         >>> from PIL import Image         >>> from transformers import AutoProcesso...

[View in documentation](modeling_pix2struct.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...ll use it instead of Pix2StructLayerNorm") except ImportError:     # using the normal Pix2StructLayerNorm     p...

[View in documentation](modeling_pix2struct.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Mesh`

Occurrences: 1

Context: ...x_distance=128):         """         Adapted from Mesh Tensorflow:         https://github.com/tensorflow...

[View in documentation](modeling_pix2struct.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([Pix2StructVisionLayer(config) for _ in range(con...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Optional`

Occurrences: 37

Context: ... modeling file"""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructConfig`

Occurrences: 13

Context: ... logging, ) from .configuration_pix2struct import Pix2StructConfig, Pix2StructTextConfig, Pix2StructVisionConfig   i...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructForConditionalGeneration`

Occurrences: 6

Context: ...ed for sequence generation tasks.     """ ) class Pix2StructForConditionalGeneration(Pix2StructPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructLayerNorm`

Occurrences: 16

Context: ...modeling_t5.T5LayerNorm with T5->Pix2Struct class Pix2StructLayerNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructPreTrainedModel`

Occurrences: 5

Context: ...elf_attentions,         )   @auto_docstring class Pix2StructPreTrainedModel(PreTrainedModel):     config: Pix2StructConfig   ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextAttention`

Occurrences: 6

Context: ..._(module.wo.bias)         elif isinstance(module, Pix2StructTextAttention):             hidden_size = (                 sel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextBlock`

Occurrences: 3

Context: ... if we output them         return outputs   class Pix2StructTextBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextDenseGatedActDense`

Occurrences: 3

Context: ...ht, factor * 1.0)         elif isinstance(module, Pix2StructTextDenseGatedActDense):             hidden_size = (                 sel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextLayerCrossAttention`

Occurrences: 3

Context: ...n->Pix2StructTextAttention,T5LayerCrossAttention->Pix2StructTextLayerCrossAttention,self.EncDecAttention->self.attention,config.d_mod...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextLayerFF`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Pix2StructTextLayerFF(nn.Module):     def __init__(self, config: Pix2St...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextLayerSelfAttention`

Occurrences: 3

Context: ...on->Pix2StructTextAttention,T5LayerSelfAttention->Pix2StructTextLayerSelfAttention,self.SelfAttention->self.attention,config.d_model...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructTextModel`

Occurrences: 6

Context: ...ule.padding_idx])         elif isinstance(module, Pix2StructTextModel):             hidden_size = (                 sel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructVisionAttention`

Occurrences: 2

Context: ...ut(embeddings)          return embeddings   class Pix2StructVisionAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructVisionEmbeddings`

Occurrences: 2

Context: ...ad, falling back to Pix2StructLayerNorm")   class Pix2StructVisionEmbeddings(nn.Module):     r"""     Construct the embeddings...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructVisionEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class Pix2StructVisionEncoder(nn.Module):     def __init__(self, config: Pix2St...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructVisionLayer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class Pix2StructVisionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructVisionMlp`

Occurrences: 3

Context: ...5.T5DenseGatedActDense with T5DenseGatedActDense->Pix2StructVisionMlp,T5Config->Pix2StructVisionConfig,config.d_model->...

[View in documentation](modeling_pix2struct.py_docs.md)

### `Pix2StructVisionModel`

Occurrences: 5

Context: ... return shifted_input_ids   @auto_docstring class Pix2StructVisionModel(Pix2StructPreTrainedModel):     config: Pix2Struc...

[View in documentation](modeling_pix2struct.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     DUMMY_INPUTS,     DUMM...

[View in documentation](modeling_pix2struct.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_pix2struct.py_docs.md)

### `SelfAttention`

Occurrences: 1

Context: ...fAttention->Pix2StructTextLayerSelfAttention,self.SelfAttention->self.attention,config.d_model->config.hidden_siz...

[View in documentation](modeling_pix2struct.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...decoder_start_token_id is None:             raise ValueError(                 "self.model.config.decoder_start...

[View in documentation](modeling_pix2struct.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...uct class Pix2StructLayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_pix2struct.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_pix2struct.py_docs.md)

### `_relative_position_bucket`

Occurrences: 3

Context: ...om transformers.models.t5.modeling_t5.T5Attention._relative_position_bucket     def _relative_position_bucket(relative_positi...

[View in documentation](modeling_pix2struct.py_docs.md)

### `_shift_right`

Occurrences: 3

Context: ...nsformers.models.t5.modeling_t5.T5PreTrainedModel._shift_right with T5->Pix2Struct     def _shift_right(self, in...

[View in documentation](modeling_pix2struct.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...config.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...sor(text=text, images=image, return_tensors="pt", add_special_tokens=False)          >>> generated_ids = model.generat...

[View in documentation](modeling_pix2struct.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_pix2struct.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if (output_attentions) else None         pos...

[View in documentation](modeling_pix2struct.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pix2struct.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `apex.normalization`

Occurrences: 2

Context: ...eturn self.weight * hidden_states   try:     from apex.normalization import FusedRMSNorm      Pix2StructLayerNorm = Fu...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...num_attention_heads         self.dropout = config.attention_dropout         self.inner_dim = self.n_heads * self.key_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attention_mask`

Occurrences: 58

Context: ...ard(         self,         hidden_states,         attention_mask=None,         position_bias=None,         output_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attention_output`

Occurrences: 8

Context: ...t_attentions=output_attentions,         )         attention_output = self_attention_outputs[0]         outputs = sel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attention_outputs`

Occurrences: 4

Context: ...hidden_states = self_attention_outputs[0]         attention_outputs = self_attention_outputs[1:]  # Keep self-attenti...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `attn_weights`

Occurrences: 10

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores, dim=-1, dtype=tor...

[View in documentation](modeling_pix2struct.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...ls import (     DUMMY_INPUTS,     DUMMY_MASK,     auto_docstring,     is_torch_flex_attn_available,     is_torchdy...

[View in documentation](modeling_pix2struct.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...tokens=50)         >>> generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `batch_size`

Occurrences: 39

Context: ...e flattened_patches         # flattened_patches: `batch_size`, `seq_len`, `hidden_size` + 2         row_indice...

[View in documentation](modeling_pix2struct.py_docs.md)

### `cache`

Occurrences: 7

Context: ...can subsequently re-use all key/value_states from cache                 curr_past_key_values = past_key_v...

[View in documentation](modeling_pix2struct.py_docs.md)

### `cache_position`

Occurrences: 40

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_pix2struct.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_pix2struct.py_docs.md)

### `causal_mask`

Occurrences: 28

Context: ...             if mask is not None:                 causal_mask = mask[:, :, :, : key_states.shape[-2]]          ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_pix2struct.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...and torch.isinf(hidden_states).any():             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `classic`

Occurrences: 1

Context: ...atch. In `Pix2Struct` the input is different from classic Vision-transformer models.     Here the input is ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `col_embeddings`

Occurrences: 2

Context: ...beddings = self.row_embedder(row_indices)         col_embeddings = self.column_embedder(col_indices)          # su...

[View in documentation](modeling_pix2struct.py_docs.md)

### `col_indices`

Occurrences: 2

Context: ...dices = flattened_patches[:, :, 0].long()         col_indices = flattened_patches[:, :, 1].long()          flat...

[View in documentation](modeling_pix2struct.py_docs.md)

### `column_embedder`

Occurrences: 2

Context: ...(config.seq_len, config.hidden_size)         self.column_embedder = nn.Embedding(config.seq_len, config.hidden_size...

[View in documentation](modeling_pix2struct.py_docs.md)

### `compute_bias`

Occurrences: 3

Context: ...om transformers.models.t5.modeling_t5.T5Attention.compute_bias     def compute_bias(self, query_length, key_leng...

[View in documentation](modeling_pix2struct.py_docs.md)

### `context_position`

Occurrences: 3

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_pix2struct.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_pix2struct.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...t None         if do_cross_attention:             cross_attention_outputs = self.encoder_decoder_attention(                ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...y_values and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_pix2struct.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_pix2struct.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...utputs + attention_outputs   @auto_docstring(     custom_intro="""     The standalone text decoder of Pix2Struct...

[View in documentation](modeling_pix2struct.py_docs.md)

### `d_ff`

Occurrences: 10

Context: ... self.wi_0 = nn.Linear(config.hidden_size, config.d_ff, bias=False)         self.wi_1 = nn.Linear(config...

[View in documentation](modeling_pix2struct.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...den_size         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_attention_heads...

[View in documentation](modeling_pix2struct.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...VisionMlp,T5Config->Pix2StructVisionConfig,config.d_model->config.hidden_size,dropout_rate->dropout_rate cl...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_attention_mask`

Occurrences: 8

Context: ...             "input_ids": input_ids,             "decoder_attention_mask": input_mask,         }         return dummy_inpu...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_input_ids`

Occurrences: 13

Context: ...DUMMY_MASK)         dummy_inputs = {             "decoder_input_ids": input_ids,             "input_ids": input_ids, ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_outputs`

Occurrences: 8

Context: ...ttention_mask[:, 0] = 1          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_pix2struct.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...ct     def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_pix2struct.py_docs.md)

### `dim_per_head`

Occurrences: 1

Context: ...tates         # (batch_size, n_heads, seq_length, dim_per_head)         query_states = to_projection_shape(self....

[View in documentation](modeling_pix2struct.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = encoder_hidden_states is not None         if do...

[View in documentation](modeling_pix2struct.py_docs.md)

### `dropout_rate`

Occurrences: 10

Context: ...n_size)          self.dropout = nn.Dropout(config.dropout_rate)      def forward(self, flattened_patches: torch....

[View in documentation](modeling_pix2struct.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ..._compile_fullgraph = False      @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INP...

[View in documentation](modeling_pix2struct.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...ck"]     _tied_weights_keys = {"lm_head.weight": "embed_tokens.weight"}     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_pix2struct.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ttened_patches.sum(dim=-1) != 0).float()          embedding_output = self.embeddings(flattened_patches)          enc...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   __all__ =...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...if encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_decoder_attention`

Occurrences: 2

Context: ...     layer_idx=layer_idx,         )          self.encoder_decoder_attention = Pix2StructTextLayerCrossAttention(             ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 5

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...n_shape, device=inputs_embeds.device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_outputs`

Occurrences: 20

Context: ...put = self.embeddings(flattened_patches)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_pix2struct.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_pix2struct.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ....num_layers)             ]         )         self.final_layer_norm = Pix2StructLayerNorm(config.hidden_size, eps=con...

[View in documentation](modeling_pix2struct.py_docs.md)

### `flattened_patches`

Occurrences: 21

Context: ...opout(config.dropout_rate)      def forward(self, flattened_patches: torch.Tensor) -> torch.Tensor:         # the row...

[View in documentation](modeling_pix2struct.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_pix2struct.py_docs.md)

### `forward`

Occurrences: 21

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         # T5 uses a layer_n...

[View in documentation](modeling_pix2struct.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...ard     def forward(self, hidden_states):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_pix2struct.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...odel          >>> image_processor = AutoProcessor.from_pretrained("google/pix2struct-textcaps-base")         >>> mo...

[View in documentation](modeling_pix2struct.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...      >>> # autoregressive generation         >>> generated_ids = model.generate(**inputs, max_new_tokens=50)    ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `generated_text`

Occurrences: 4

Context: ...generate(**inputs, max_new_tokens=50)         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_pix2struct.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...er.set_output_embeddings(new_embeddings)      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_pix2struct.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_proje...

[View in documentation](modeling_pix2struct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)  # General docstring   # Adapted from t...

[View in documentation](modeling_pix2struct.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...der.set_input_embeddings(new_embeddings)      def get_output_embeddings(self) -> nn.Module:         return self.decoder.g...

[View in documentation](modeling_pix2struct.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...         past_key_values_length = past_key_values.get_seq_length()          if cache_position is None:            ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `gradient_checkpointing`

Occurrences: 7

Context: ..._dim, self.hidden_size, bias=False)          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_pix2struct.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 14

Context: ...y_value_proj_dim) ** -0.5))             if module.has_relative_attention_bias:                 init.normal_(module.relative_att...

[View in documentation](modeling_pix2struct.py_docs.md)

### `head_outputs`

Occurrences: 2

Context: ..._output)          if not return_dict:             head_outputs = (sequence_output,)             return head_outp...

[View in documentation](modeling_pix2struct.py_docs.md)

### `hidden_gelu`

Occurrences: 4

Context: ...n]      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_pix2struct.py_docs.md)

### `hidden_linear`

Occurrences: 4

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `hidden_size`

Occurrences: 66

Context: ...tructLayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Construct a layer...

[View in documentation](modeling_pix2struct.py_docs.md)

### `hidden_states`

Occurrences: 110

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         # T5 uses a layer_norm which only scale...

[View in documentation](modeling_pix2struct.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...evice)             loss_fct = nn.CrossEntropyLoss(ignore_index=-100, reduction="mean")              loss = loss_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...AutoProcessor, Pix2StructVisionModel          >>> image_processor = AutoProcessor.from_pretrained("google/pix2struc...

[View in documentation](modeling_pix2struct.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_pix2struct.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `inner_dim`

Occurrences: 8

Context: ...f.dropout = config.attention_dropout         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...    @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INPUTS)         input_mask =...

[View in documentation](modeling_pix2struct.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...   input_ids = torch.tensor(DUMMY_INPUTS)         input_mask = torch.tensor(DUMMY_MASK)         dummy_inputs =...

[View in documentation](modeling_pix2struct.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...reTrainedModel):     config: Pix2StructConfig     input_modalities = ["image", "text"]      _can_compile_fullgraph =...

[View in documentation](modeling_pix2struct.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_pix2struct.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...mask: Optional[torch.FloatTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = key_value_states is not None          query_sta...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ice=inputs_embeds.device)          if self.config.is_decoder:             causal_mask = self._update_causal_ma...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...st_key_values is None:             if self.config.is_encoder_decoder:                 past_key_values = EncoderDecoder...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...Y_INPUTS,     DUMMY_MASK,     auto_docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) fro...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) from .configuration_pix2struct im...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ast_key_values, EncoderDecoderCache):             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `is_vqa`

Occurrences: 2

Context: ...StructTextModel(config.text_config)          self.is_vqa = config.is_vqa          # Initialize weights and...

[View in documentation](modeling_pix2struct.py_docs.md)

### `key_length`

Occurrences: 18

Context: ..., seq_length, dim)         # Mask is (batch_size, key_length) (non-causal) or (batch_size, key_length, key_len...

[View in documentation](modeling_pix2struct.py_docs.md)

### `key_states`

Occurrences: 13

Context: ..._states))          # get key/value states         key_states = to_projection_shape(self.key(hidden_states))   ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_pix2struct.py_docs.md)

### `key_value_proj_dim`

Occurrences: 11

Context: ...elf.hidden_size = config.hidden_size         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_a...

[View in documentation](modeling_pix2struct.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...        hidden_states,         mask=None,         key_value_states=None,         position_bias=None,         past_ke...

[View in documentation](modeling_pix2struct.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_pix2struct.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...   ...     outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ...uctTextConfig, has_relative_attention_bias=False, layer_idx: Optional[int] = None     ):         super().__in...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...forward(self, hidden_states):         # T5 uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ix2StructLayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.pre_attention_layer_norm = Pix2Stru...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...ix2StructLayerNorm(config.hidden_size, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.pre_mlp_layer_norm(hidden_states)         ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `layer_outputs`

Occurrences: 10

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_pix2struct.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ze             )              init.normal_(module.lm_head.weight, mean=0.0, std=factor * ((hidden_size) ** ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...    labels = labels.to(logits.device)             loss_fct = nn.CrossEntropyLoss(ignore_index=-100, reductio...

[View in documentation](modeling_pix2struct.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...nedModel):     config: Pix2StructVisionConfig     main_input_name = "flattened_patches"     input_modalities = "ima...

[View in documentation](modeling_pix2struct.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)  # Genera...

[View in documentation](modeling_pix2struct.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_pix2struct.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ... can be calculated via length of past             mask_seq_length = (                 past_key_values.get_seq_lengt...

[View in documentation](modeling_pix2struct.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ias          position_bias_masked = position_bias.masked_fill(position_bias == 1, torch.finfo(scores.dtype).min...

[View in documentation](modeling_pix2struct.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `math`

Occurrences: 2

Context: ...e License. """Pix2Struct modeling file"""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `max_distance`

Occurrences: 7

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapted from Mesh Tenso...

[View in documentation](modeling_pix2struct.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_pix2struct.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=50)         >>> generated_text = processor.batch_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `memory_position`

Occurrences: 3

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_pix2struct.py_docs.md)

### `mesh_tensorflow`

Occurrences: 1

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_pix2struct.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_pix2struct.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_pix2struct.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_pix2struct.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_pix2struct.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `n_heads`

Occurrences: 18

Context: ...elf.key_value_proj_dim = config.d_kv         self.n_heads = config.num_attention_heads         self.dropout...

[View in documentation](modeling_pix2struct.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...nting = False      def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_pix2struct.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...        }         return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_pix2struct.py_docs.md)

### `normed_hidden_states`

Occurrences: 4

Context: ...alse,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_pix2struct.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...j_dim = config.d_kv         self.n_heads = config.num_attention_heads         self.dropout = config.attention_dropout  ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `num_buckets`

Occurrences: 9

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapte...

[View in documentation](modeling_pix2struct.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, sequence_length, num_channels x patch_height x patch_width)`):             Flat...

[View in documentation](modeling_pix2struct.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...heads = (                 self.config.text_config.num_heads                 if isinstance(self.config, Pix2St...

[View in documentation](modeling_pix2struct.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...x2StructVisionLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...ayer_idx=i)                 for i in range(config.num_layers)             ]         )         self.final_layer...

[View in documentation](modeling_pix2struct.py_docs.md)

### `output_attentions`

Occurrences: 49

Context: ...on_mask=None,         position_bias=None,         output_attentions=False,     ):         """         Self-attention ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `output_hidden_states`

Occurrences: 24

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_pix2struct.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_pix2struct.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `past_key_values`

Occurrences: 50

Context: ..._states=None,         position_bias=None,         past_key_values=None,         query_length=None,         use_cach...

[View in documentation](modeling_pix2struct.py_docs.md)

### `past_key_values_length`

Occurrences: 6

Context: ...alues = DynamicCache(config=self.config)          past_key_values_length = 0         if cache_position is not None:       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_pix2struct.py_docs.md)

### `patch_embed_hidden_size`

Occurrences: 1

Context: ...         self.patch_projection = nn.Linear(config.patch_embed_hidden_size, config.hidden_size)          self.row_embedder =...

[View in documentation](modeling_pix2struct.py_docs.md)

### `patch_height`

Occurrences: 1

Context: ...ape `(batch_size, sequence_length, num_channels x patch_height x patch_width)`):             Flattened and padde...

[View in documentation](modeling_pix2struct.py_docs.md)

### `patch_projection`

Occurrences: 3

Context: ... -> None:         super().__init__()         self.patch_projection = nn.Linear(config.patch_embed_hidden_size, confi...

[View in documentation](modeling_pix2struct.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...la: `hidden_size` =             `num_channels` * `patch_size` * `patch_size`              The process of flatt...

[View in documentation](modeling_pix2struct.py_docs.md)

### `patch_width`

Occurrences: 1

Context: ...e, sequence_length, num_channels x patch_height x patch_width)`):             Flattened and padded pixel values...

[View in documentation](modeling_pix2struct.py_docs.md)

### `position_bias`

Occurrences: 44

Context: ...dden_states,         attention_mask=None,         position_bias=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `position_bias_masked`

Occurrences: 4

Context: ...       position_bias = 1 - position_bias          position_bias_masked = position_bias.masked_fill(position_bias == 1, t...

[View in documentation](modeling_pix2struct.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_pix2struct.py_docs.md)

### `pre_attention_layer_norm`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.pre_attention_layer_norm = Pix2StructLayerNorm(config.hidden_size, eps=con...

[View in documentation](modeling_pix2struct.py_docs.md)

### `pre_mlp_layer_norm`

Occurrences: 2

Context: ...lf.mlp = Pix2StructVisionMlp(config)         self.pre_mlp_layer_norm = Pix2StructLayerNorm(config.hidden_size, eps=con...

[View in documentation](modeling_pix2struct.py_docs.md)

### `query_length`

Occurrences: 15

Context: ...Attention.compute_bias     def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `query_position`

Occurrences: 1

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_pix2struct.py_docs.md)

### `query_states`

Occurrences: 8

Context: ..._size, n_heads, seq_length, dim_per_head)         query_states = to_projection_shape(self.query(hidden_states)) ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...eal length of queries (aka with past)             real_seq_length = query_length if query_length is not None else c...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_attention_bias`

Occurrences: 4

Context: ...tention_bias:                 init.normal_(module.relative_attention_bias.weight, mean=0.0, std=factor * ((hidden_size) ** ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 3

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         if bidirectional:             num_buc...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_position`

Occurrences: 16

Context: ...position_bucket     def _relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(             rel...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...gger bins in positions up to max_distance         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_pix2struct.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_pix2struct.py_docs.md)

### `requests`

Occurrences: 6

Context: ...   Example:          ```python         >>> import requests         >>> from PIL import Image         >>> fro...

[View in documentation](modeling_pix2struct.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ... and self.training:                 position_bias.requires_grad = True              if attention_mask.dim() == 2:...

[View in documentation](modeling_pix2struct.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_pix2struct.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")         >>> with torch.no_grad():         ....

[View in documentation](modeling_pix2struct.py_docs.md)

### `row_embedder`

Occurrences: 2

Context: ...ed_hidden_size, config.hidden_size)          self.row_embedder = nn.Embedding(config.seq_len, config.hidden_size...

[View in documentation](modeling_pix2struct.py_docs.md)

### `row_embeddings`

Occurrences: 2

Context: ... self.patch_projection(flattened_patches)         row_embeddings = self.row_embedder(row_indices)         col_embe...

[View in documentation](modeling_pix2struct.py_docs.md)

### `row_indices`

Occurrences: 2

Context: ...batch_size`, `seq_len`, `hidden_size` + 2         row_indices = flattened_patches[:, :, 0].long()         col_i...

[View in documentation](modeling_pix2struct.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_pix2struct.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...= None):         super().__init__()          self.self_attention = Pix2StructTextLayerSelfAttention(             c...

[View in documentation](modeling_pix2struct.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `self_attention_outputs`

Occurrences: 6

Context: ....pre_attention_layer_norm(hidden_states)          self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...rmer models.     Here the input is a sequence of `seq_len` flattened patches that also combines padding pat...

[View in documentation](modeling_pix2struct.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = Pix2StructVisionAtte...

[View in documentation](modeling_pix2struct.py_docs.md)

### `seq_length`

Occurrences: 23

Context: ...block         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, key_length) ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...tches (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_channels x patch_height x patch_width)`):   ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `sequence_output`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_pix2struct.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...     self.gradient_checkpointing = False      def set_input_embeddings(self, new_embeddings):         self.embed_tokens ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...urn self.decoder.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.decoder.set_o...

[View in documentation](modeling_pix2struct.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ocs for more information."             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_pix2struct.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_pix2struct.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> print(generated_text)       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...tened_patches"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["Pix2StructVision...

[View in documentation](modeling_pix2struct.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_pix2struct.py_docs.md)

### `target_sequence_length`

Occurrences: 2

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_pix2struct.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...      hidden_size = (                 self.config.text_config.hidden_size                 if isinstance(self.co...

[View in documentation](modeling_pix2struct.py_docs.md)

### `to_projection_shape`

Occurrences: 4

Context: ...seq_length = hidden_states.shape[:2]          def to_projection_shape(states):             """projection"""            ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `torch`

Occurrences: 110

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_pix2struct.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers`

Occurrences: 18

Context: ...r(__name__)  # General docstring   # Adapted from transformers.models.t5.modeling_t5.T5LayerNorm with T5->Pix2St...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ll_cross_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention._relative_position_bucket`

Occurrences: 1

Context: ...ting = False      @staticmethod     # Copied from transformers.models.t5.modeling_t5.T5Attention._relative_position_bucket     def _relative_position_bucket(relative_positi...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention.compute_bias`

Occurrences: 1

Context: ...      return relative_buckets      # Adapted from transformers.models.t5.modeling_t5.T5Attention.compute_bias     def compute_bias(self, query_length, key_leng...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention.forward`

Occurrences: 1

Context: ...length)         return values      # Adapted from transformers.models.t5.modeling_t5.T5Attention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseGatedActDense`

Occurrences: 2

Context: ..._weights,)         return outputs   # Copied from transformers.models.t5.modeling_t5.T5DenseGatedActDense with T5DenseGatedActDense->Pix2StructVisionMlp,T5...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerCrossAttention`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerCrossAttention with T5LayerNorm->Pix2StructLayerNorm,T5Attention...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerFF.forward`

Occurrences: 1

Context: ...n.Dropout(config.dropout_rate)      # Copied from transformers.models.t5.modeling_t5.T5LayerFF.forward     def forward(self, hidden_states):         for...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerNorm`

Occurrences: 1

Context: ...r(__name__)  # General docstring   # Adapted from transformers.models.t5.modeling_t5.T5LayerNorm with T5->Pix2Struct class Pix2StructLayerNorm(nn....

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerSelfAttention`

Occurrences: 1

Context: ..._weights,)         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerSelfAttention with T5LayerNorm->Pix2StructLayerNorm,T5Attention...

[View in documentation](modeling_pix2struct.py_docs.md)

### `transformers.models.t5.modeling_t5.T5PreTrainedModel._shift_right`

Occurrences: 1

Context: ...le.weight[module.padding_idx])      # Copied from transformers.models.t5.modeling_t5.T5PreTrainedModel._shift_right with T5->Pix2Struct     def _shift_right(self, in...

[View in documentation](modeling_pix2struct.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_pix2struct.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...onal.softmax(scores, dim=-1, dtype=torch.float32).type_as(scores)          # (batch_size, n_heads, seq_leng...

[View in documentation](modeling_pix2struct.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Pix2Struct modeling file"""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_pix2struct.py_docs.md)

### `use_cache`

Occurrences: 31

Context: ...y_values=None,         query_length=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_pix2struct.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if flattened_patches is None:           ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_pix2struct.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...projection_shape(self.key(hidden_states))         value_states = to_projection_shape(self.value(hidden_states)) ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_pix2struct.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...      self.encoder = Pix2StructVisionModel(config.vision_config)         self.decoder = Pix2StructTextModel(confi...

[View in documentation](modeling_pix2struct.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size)          self.layer = nn.Mod...

[View in documentation](modeling_pix2struct.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_pix2struct.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ve_position = -torch.min(relative_position, torch.zeros_like(relative_position))         # now relative_positi...

[View in documentation](modeling_pix2struct.py_docs.md)

