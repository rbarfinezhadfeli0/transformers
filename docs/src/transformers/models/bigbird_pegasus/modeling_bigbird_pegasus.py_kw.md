# Keywords: modeling_bigbird_pegasus.py

**File**: `src/transformers/models/bigbird_pegasus/modeling_bigbird_pegasus.py`
**Keywords extracted**: 454

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartAttention with BartConfig->BigBirdPegasusConfig, Bart->BigB...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BartClassificationHead`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartClassificationHead with Bart->BigBirdPegasus class BigBirdPegasusCla...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BartConfig`

Occurrences: 1

Context: ...mers.models.bart.modeling_bart.BartAttention with BartConfig->BigBirdPegasusConfig, Bart->BigBirdPegasusDecode...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartForConditionalGeneration with Bart->BigBirdPegasus, BART->BIGBIRD_PEGASUS ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->BigBirdPegasus class BigBirdPegasusSca...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seq2S...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBird`

Occurrences: 3

Context: ..._bird.modeling_big_bird.BigBirdSelfAttention with BigBird->BigBirdPegasus class BigBirdPegasusSelfAttention...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdBlockSparseAttention`

Occurrences: 1

Context: ...om transformers.models.big_bird.modeling_big_bird.BigBirdBlockSparseAttention with BigBird->BigBirdPegasus class BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdModel`

Occurrences: 1

Context: ...om transformers.models.big_bird.modeling_big_bird.BigBirdModel.create_masks_for_block_sparse_attn     def create...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasus`

Occurrences: 11

Context: ...s and # limitations under the License. """PyTorch BigBirdPegasus model."""  import math from collections.abc impor...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusBlockSparseAttention`

Occurrences: 3

Context: ...parseAttention with BigBird->BigBirdPegasus class BigBirdPegasusBlockSparseAttention(nn.Module):     def __init__(self, config, seed=N...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusClassificationHead`

Occurrences: 2

Context: ...lassificationHead with Bart->BigBirdPegasus class BigBirdPegasusClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusConfig`

Occurrences: 13

Context: ...ogging from .configuration_bigbird_pegasus import BigBirdPegasusConfig   logger = logging.get_logger(__name__)  _EXPECTE...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusDecoder`

Occurrences: 4

Context: ...tion with BartConfig->BigBirdPegasusConfig, Bart->BigBirdPegasusDecoder class BigBirdPegasusDecoderAttention(nn.Module): ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusDecoderAttention`

Occurrences: 3

Context: ...dPegasusConfig, Bart->BigBirdPegasusDecoder class BigBirdPegasusDecoderAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusDecoderLayer`

Occurrences: 4

Context: ... self.self_attn.set_attention_type(value)   class BigBirdPegasusDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusDecoderWrapper`

Occurrences: 2

Context: ...DecoderWrapper with Pegasus->BigBirdPegasus class BigBirdPegasusDecoderWrapper(BigBirdPegasusPreTrainedModel):     """     This ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusEncoder`

Occurrences: 2

Context: ...ds,         }         return dummy_inputs   class BigBirdPegasusEncoder(BigBirdPegasusPreTrainedModel):     """     Trans...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusEncoderAttention`

Occurrences: 2

Context: ...y(selected_random_blocks, dtype=np.int32)   class BigBirdPegasusEncoderAttention(nn.Module):     def __init__(self, config, seed=N...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class BigBirdPegasusEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForCausalLM`

Occurrences: 4

Context: ...     return self.decoder(*args, **kwargs)   class BigBirdPegasusForCausalLM(BigBirdPegasusPreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForConditionalGeneration`

Occurrences: 4

Context: ...Bart->BigBirdPegasus, BART->BIGBIRD_PEGASUS class BigBirdPegasusForConditionalGeneration(BigBirdPegasusPreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForQuestionAnswering`

Occurrences: 2

Context: ...der_attentions,         )   @auto_docstring class BigBirdPegasusForQuestionAnswering(BigBirdPegasusPreTrainedModel):     def __init__(...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForSequenceClassification`

Occurrences: 2

Context: ... output) e.g.     for GLUE tasks.     """ ) class BigBirdPegasusForSequenceClassification(BigBirdPegasusPreTrainedModel):     def __init__(...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusLearnedPositionalEmbedding`

Occurrences: 3

Context: ...d_token_id)      return shifted_input_ids   class BigBirdPegasusLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusModel`

Occurrences: 6

Context: ... attention mask is (precomputed for all layers in BigBirdPegasusModel forward() function)             attention_scores ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusPreTrainedModel`

Occurrences: 10

Context: ...     return hidden_states   @auto_docstring class BigBirdPegasusPreTrainedModel(PreTrainedModel):     config: BigBirdPegasusConfi...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusScaledWordEmbedding`

Occurrences: 4

Context: ...aledWordEmbedding with Bart->BigBirdPegasus class BigBirdPegasusScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusSelfAttention`

Occurrences: 3

Context: ...dSelfAttention with BigBird->BigBirdPegasus class BigBirdPegasusSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `BigBirdSelfAttention`

Occurrences: 1

Context: ...om transformers.models.big_bird.modeling_big_bird.BigBirdSelfAttention with BigBird->BigBirdPegasus class BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """      def __init__(self, conf...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `FloatTensor`

Occurrences: 24

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2021 Google Research The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...seed=seed)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `LongTensor`

Occurrences: 38

Context: ...r more detail.             cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):      ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    embed_dim,         )         self.layers = nn.ModuleList([BigBirdPegasusEncoderLayer(config, seed=i) for i...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... and inputs_embeds is not None:             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `Optional`

Occurrences: 105

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `PegasusDecoderWrapper`

Occurrences: 1

Context: ...from transformers.models.pegasus.modeling_pegasus.PegasusDecoderWrapper with Pegasus->BigBirdPegasus class BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BigBirdPegasus model."""  import math from collec...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, loggin...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `ValueError`

Occurrences: 23

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_bigbird_block_rand_mask`

Occurrences: 2

Context: ...er             rand_attn = [                 self._bigbird_block_rand_mask(                     self.max_seqlen, self.max_se...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_bigbird_block_rand_mask_with_head`

Occurrences: 2

Context: ...s                 )              rand_attn = self._bigbird_block_rand_mask_with_head(                 from_seq_length=from_seq_len,   ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_create_rand_mask_from_inputs`

Occurrences: 2

Context: ...ge(batch_size)], dim=0)          rand_mask = self._create_rand_mask_from_inputs(             from_blocked_mask, to_blocked_mask, ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_get_rand_attn_plan`

Occurrences: 2

Context: ...    plan_from_length, plan_num_rand_blocks = self._get_rand_attn_plan(                     from_seq_len, from_block_siz...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_get_single_block_row_attention`

Occurrences: 4

Context: ..._attn[h][blk_rw_idx, rnd_r_cnt:curr_r_cnt] = self._get_single_block_row_attention(                                 block_id=blk_rw_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_pad_to_block_size`

Occurrences: 2

Context: ...padding_len, hidden_states, attention_mask = self._pad_to_block_size(hidden_states, attention_mask)         else:     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `_resize_final_logits_bias`

Occurrences: 2

Context: ..., pad_to_multiple_of, mean_resizing)         self._resize_final_logits_bias(new_embeddings.weight.shape[0])         return ne...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `activation_dropout`

Occurrences: 5

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...    ...     "google/bigbird-pegasus-large-arxiv", add_cross_attention=False         ... )         >>> assert model.conf...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `all_head_size`

Occurrences: 9

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             is_decoder=True,             bias=co...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_head_size`

Occurrences: 14

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_mask`

Occurrences: 74

Context: ...ard(         self,         hidden_states,         attention_mask=None,         encoder_hidden_states=None,        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...ed_mask, output_attentions             )          attention_output = self.output(self_outputs[0])         outputs = ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_probs`

Occurrences: 22

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...e_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.is_decoder = config.is_decoder     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attention_type`

Occurrences: 27

Context: ...g = config         self.seed = seed          self.attention_type = config.attention_type          if self.attentio...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attn_mask_penalty`

Occurrences: 9

Context: ...ntion_head_size)         bsz = batch_size         attn_mask_penalty = -10000.0          # generate random attention a...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attn_probs_view`

Occurrences: 8

Context: ...ration is done for each heads                     attn_probs_view = attention_probs.view(                         b...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `attn_weights`

Occurrences: 26

Context: ...ftmax since attention matrix is completed         attn_weights = nn.functional.softmax(             band_product...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, logging from .configur...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `band_mask`

Occurrences: 18

Context: ...ard(         self,         hidden_states,         band_mask=None,         from_mask=None,         to_mask=Non...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `band_product`

Occurrences: 2

Context: ...g attention scores matrix for all q[-2:2]         band_product = torch.cat(             [first_band_product, inn...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...ainedModel):     config: BigBirdPegasusConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...num_beams=4, max_length=15)         >>> tokenizer.batch_decode(summary_ids, skip_special_tokens=True, clean_up_t...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `batch_dim`

Occurrences: 3

Context: ...hts):                 # p1, i1, w1 corresponds to batch_dim i.e. following operation is done for each sequenc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `batch_size`

Occurrences: 52

Context: ...alse,         cache_position=None,     ):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `big_bird`

Occurrences: 3

Context: ...f.embed_scale   # Copied from transformers.models.big_bird.modeling_big_bird.BigBirdSelfAttention with BigBi...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `bigbird_block_sparse_attention`

Occurrences: 2

Context: ... )          context_layer, attention_probs = self.bigbird_block_sparse_attention(             query_layer,             key_layer, ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `blk_rw_idx`

Occurrences: 9

Context: ..._blocks[: plan_idx + 1]))                     for blk_rw_idx in range(global_block_top, plan_block_length[plan...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `block`

Occurrences: 41

Context: ...("Query sided sequence length must be multiple of block size")          if to_seq_length % to_block_size ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `block_id`

Occurrences: 9

Context: ...ck_row_attention(                                 block_id=blk_rw_idx,                                 to_st...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `block_size`

Occurrences: 36

Context: ...om_blocks = config.num_random_blocks         self.block_size = config.block_size          self.attention_head_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `block_sparse`

Occurrences: 15

Context: ...tion(config)         elif self.attention_type == "block_sparse":             self.self = BigBirdPegasusBlockSpar...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `blocked_encoder_mask`

Occurrences: 8

Context: ...(attention_mask, inputs_embeds.dtype)             blocked_encoder_mask = band_mask = from_mask = to_mask = None         ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `blocked_key_matrix`

Occurrences: 15

Context: ... // from_block_size, from_block_size, -1)         blocked_key_matrix = key_layer.view(bsz, n_heads, to_seq_len // to_b...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `blocked_query_matrix`

Occurrences: 6

Context: ... from_seq_len, from_block_size         )          blocked_query_matrix = query_layer.view(bsz, n_heads, from_seq_len // ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `blocked_value_matrix`

Occurrences: 15

Context: ..._len // to_block_size, to_block_size, -1)         blocked_value_matrix = value_layer.view(bsz, n_heads, to_seq_len // to...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `cache`

Occurrences: 7

Context: ...ne:                 # save all key/value_layer to cache to be re-used for fast auto-regressive generation...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `cache_position`

Occurrences: 34

Context: ...es=None,         output_attentions=False,         cache_position=None,     ):         batch_size, seq_length, _ = ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `classification_head`

Occurrences: 2

Context: ....model = BigBirdPegasusModel(config)         self.classification_head = BigBirdPegasusClassificationHead(             c...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...            config.num_labels,             config.classifier_dropout,         )          # Initialize weights and appl...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...tch_decode(summary_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'dominant sequence models are b...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...yTorch BigBirdPegasus model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `configuration_bigbird_pegasus`

Occurrences: 1

Context: ...ocstring, is_torchdynamo_compiling, logging from .configuration_bigbird_pegasus import BigBirdPegasusConfig   logger = logging.ge...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `context_layer`

Occurrences: 24

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `create_band_mask_from_inputs`

Occurrences: 2

Context: ...size is {block_size}."             )          def create_band_mask_from_inputs(from_blocked_mask, to_blocked_mask):             ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_attn_mask_ut...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `create_masks_for_block_sparse_attn`

Occurrences: 3

Context: ...ncoder_mask, band_mask, from_mask, to_mask = self.create_masks_for_block_sparse_attn(                 attention_mask, self.block_size ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `cross_attentions`

Occurrences: 13

Context: ...gth(self.layer_idx) > 0:             # reuse k,v, cross_attentions             key_layer = past_key_values.layers[se...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `curr_r_cnt`

Occurrences: 6

Context: ..._num_rand_blocks[:plan_idx]))                     curr_r_cnt = int(np.sum(plan_num_rand_blocks[: plan_idx + 1]...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `current_states`

Occurrences: 6

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The BigBirdPegasus Model with a language ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...ig.attention_type         self.embed_dim = config.d_model         self.self_attn = BigBirdPegasusEncoderAtt...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `dec_features`

Occurrences: 2

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `dec_hidden`

Occurrences: 2

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_attention_mask`

Occurrences: 15

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_hidden_states`

Occurrences: 7

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_input_ids`

Occurrences: 31

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 17

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`BigBirdPegasusDecoderL...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...n_compile_fullgraph = True      @property     def dummy_inputs(self):         pad_token = self.config.pad_token_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embed_dim`

Occurrences: 38

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...ts_embeds = self.embed_tokens(input_ids)          embed_pos = self.embed_positions(input_shape)          hidd...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ..., embed_scale=embed_scale         )          self.embed_positions = BigBirdPegasusLearnedPositionalEmbedding(      ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embed_scale`

Occurrences: 13

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embed_tokens`

Occurrences: 13

Context: ...rgs:         config: BigBirdPegasusConfig         embed_tokens (nn.Embedding): output embedding     """      def...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         super().__init__(num_embeddings, e...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         past_key_values=None,         outpu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = BigBirdPegasusDecoderAttention(             sel...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...dden_states,         attention_mask=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 7

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Big...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_outputs`

Occurrences: 25

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ... is {self.attention_type}"             )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `eos_mask`

Occurrences: 3

Context: ...states = outputs[0]  # last hidden state          eos_mask = input_ids.eq(self.config.eos_token_id).to(hidde...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...tate          eos_mask = input_ids.eq(self.config.eos_token_id).to(hidden_states.device)          if len(torch.u...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `exp_blocked_key_matrix`

Occurrences: 2

Context: ...       # global keys -> 1st & last block          exp_blocked_key_matrix = torch.cat(             [blocked_key_matrix[:, :...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `exp_blocked_to_pad`

Occurrences: 2

Context: ...    3*to_block_size].             """             exp_blocked_to_pad = torch.cat(                 [to_blocked_mask[:, ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `exp_blocked_value_matrix`

Occurrences: 2

Context: ...//from_block_size-4, 3*to_block_size, -1]         exp_blocked_value_matrix = torch.cat(             [blocked_value_matrix[:,...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...ias[:, :new_num_tokens]         else:             extra_bias = torch.zeros((1, new_num_tokens - old_num_tokens...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `extra_globals_tokens`

Occurrences: 1

Context: ...size          # ETC:         #     global tokens: extra_globals_tokens + 2 x block_size         #     window tokens: 3 x...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `final_logits_bias`

Occurrences: 8

Context: ...t",     }     _keys_to_ignore_on_load_missing = ["final_logits_bias"]      def __init__(self, config: BigBirdPegasusC...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `first_attn_weights`

Occurrences: 3

Context: ...ct += (1.0 - to_mask) * attn_mask_penalty         first_attn_weights = nn.functional.softmax(             first_produc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `first_band_product`

Occurrences: 6

Context: ...# Including 1st block (since it's global)         first_band_product = torch.einsum(             "bhlqd,bhkd->bhlqk", ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `first_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         first_context_layer = self.torch_bmm_nd(first_attn_weights, value_lay...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `first_product`

Occurrences: 5

Context: ...sz, n_heads, from_block_size, to_seq_len]         first_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `flattened_indices`

Occurrences: 2

Context: ...mode="floor") * num_indices_to_pick_from          flattened_indices = indices.view(-1) + indices_shift         flatte...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `flattened_params`

Occurrences: 2

Context: ...ndices = indices.view(-1) + indices_shift         flattened_params = params.reshape(-1, params.shape[-2], params.sha...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `forward`

Occurrences: 24

Context: ....__init__(num_embeddings, embedding_dim)      def forward(         self, input_ids_shape: torch.Size, past_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_block`

Occurrences: 2

Context: ...k_right, to_end_block_id)))          # The second from_block cannot choose random attention on second last to_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_block_size`

Occurrences: 137

Context: ... to_seq_length = from_seq_length = seqlen         from_block_size = to_block_size = self.block_size          if fro...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_blocked_mask`

Occurrences: 16

Context: ...    from_mask=None,         to_mask=None,         from_blocked_mask=None,         to_blocked_mask=None,         outpu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_blocks`

Occurrences: 1

Context: ...an_idx > 0:                 # set the row for all from_blocks starting from 0 to                 # plan_block_l...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_mask`

Occurrences: 15

Context: ...   hidden_states,         band_mask=None,         from_mask=None,         to_mask=None,         from_blocked_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...>> model = BigBirdPegasusForConditionalGeneration.from_pretrained("google/bigbird-pegasus-large-arxiv")         >>>...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_seq_len`

Occurrences: 38

Context: ...       to_block_size,         batch_size,         from_seq_len,         to_seq_len,         seed,         plan_f...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_seq_length`

Occurrences: 37

Context: ... _ = hidden_states.size()         to_seq_length = from_seq_length = seqlen         from_block_size = to_block_size ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `from_start_block_id`

Occurrences: 3

Context: ...lan_num_rand_blocks[: plan_idx + 1]))             from_start_block_id = global_block_top             to_start_block_id ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `gathered_key`

Occurrences: 6

Context: ...         # preparing block for randn attn         gathered_key = self.torch_gather_b2(blocked_key_matrix, rand_a...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `gathered_value`

Occurrences: 6

Context: ...size-2, n_rand_blocks, to_block_size, -1]         gathered_value = self.torch_gather_b2(blocked_value_matrix, rand...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...us import BigBirdPegasusConfig   logger = logging.get_logger(__name__)  _EXPECTED_OUTPUT_SHAPE = [1, 7, 1024] ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...d past_key_values is not None and past_key_values.get_seq_length(self.layer_idx) > 0:             # reuse k,v, cro...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `global_block_bottom`

Occurrences: 4

Context: ...lock_right=1,         global_block_top=1,         global_block_bottom=1,         global_block_left=1,         global_bl...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `global_block_left`

Occurrences: 11

Context: ...ock_top=1,         global_block_bottom=1,         global_block_left=1,         global_block_right=1,     ):         "...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `global_block_right`

Occurrences: 11

Context: ...ck_bottom=1,         global_block_left=1,         global_block_right=1,     ):         """         Create adjacency li...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `global_block_top`

Occurrences: 6

Context: ...ock_left=1,         window_block_right=1,         global_block_top=1,         global_block_bottom=1,         global_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `global_keys`

Occurrences: 3

Context: ...ores         # q[1] x (sliding_keys, random_keys, global_keys)         # sliding key blocks -> 2nd, 3rd blocks ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...embedding = nn.LayerNorm(embed_dim)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...:                     # p2, i2, w2 corresponds to head_dim i.e. following operation is done for each heads  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...ne):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `hidden_states`

Occurrences: 143

Context: ...layer_idx      def forward(         self,         hidden_states,         attention_mask=None,         encoder_hid...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `illegal_blocks`

Occurrences: 6

Context: ...ks for the current block id, using window         illegal_blocks = list(range(block_id - window_block_left, block_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...pe[-1])          out_flattened = flattened_params.index_select(0, flattened_indices)          out = out_flattene...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `indices_shift`

Occurrences: 2

Context: ...indices_to_gather, device=indices.device)         indices_shift = torch.div(shift, num_indices_to_gather, roundin...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `inner_band_product`

Occurrences: 6

Context: ...//from_block_size-4, 3*to_block_size, -1]         inner_band_product = self.torch_bmm_nd_transpose(middle_query_matrix...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `inner_dim`

Occurrences: 3

Context: ...__(         self,         input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...asks."""      def __init__(         self,         input_dim: int,         inner_dim: int,         num_classes...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `input_ids`

Occurrences: 65

Context: ...PUT_SHAPE = [1, 7, 1024]   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `input_ids_padding`

Occurrences: 2

Context: ...        device = hidden_states.device             input_ids_padding = torch.ones((batch_size, padding_len), dtype=tor...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `input_ids_shape`

Occurrences: 2

Context: ...s, embedding_dim)      def forward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, pos...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `inputs_embeds`

Occurrences: 44

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `inputs_embeds_padding`

Occurrences: 2

Context: ...e=torch.long, device=device) * pad_id             inputs_embeds_padding = self.embed_tokens(input_ids_padding)           ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[BigBirdPe...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `is_cross_attention`

Occurrences: 11

Context: ...)             .transpose(1, 2)         )          is_cross_attention = encoder_hidden_states is not None         curre...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `is_decoder`

Occurrences: 10

Context: ...config.attention_probs_dropout_prob)         self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling, logging from .configuration_bigbird_pegasus impo...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `key_layer`

Occurrences: 11

Context: ...        # reuse k,v, cross_attentions             key_layer = past_key_values.layers[self.layer_idx].keys    ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `last_attn_weights`

Occurrences: 3

Context: ...ct += (1.0 - to_mask) * attn_mask_penalty         last_attn_weights = nn.functional.softmax(last_product, dim=-1)  # ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `last_band_product`

Occurrences: 6

Context: ... Including last block (since it's global)         last_band_product = torch.einsum(             "bhlqd,bhkd->bhlqk", ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `last_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         last_context_layer = self.torch_bmm_nd(last_attn_weights, value_laye...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...one)          return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `last_idx`

Occurrences: 6

Context: ...n, from_block_size, to_block_size, n_rand_blocks, last_idx=1024                 )[: (from_seq_len // from_bl...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `last_product`

Occurrences: 5

Context: ...sz, n_heads, from_block_size, to_seq_len]         last_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `layer_idx`

Occurrences: 24

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ... i in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(embed_dim)          self.gradient_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `length`

Occurrences: 17

Context: ...           raise ValueError("Query sided sequence length must be multiple of block size")          if to_s...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...fix = "model"     _tied_weights_keys = {         "lm_head.weight": "model.shared.weight",     }     _keys_t...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `lm_logits`

Occurrences: 8

Context: ...cache_position=cache_position,         )          lm_logits = self.lm_head(outputs[0])         lm_logits = lm...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,     ) -> Union[tup...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ... labels = labels.to(lm_logits.device)             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...f.final_logits_bias.to(lm_logits.device)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `math`

Occurrences: 6

Context: ...ense. """PyTorch BigBirdPegasus model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...   >>> inputs = tokenizer([ARTICLE_TO_SUMMARIZE], max_length=4096, return_tensors="pt", truncation=True)      ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_plan_idx`

Occurrences: 3

Context: ...k_size         # till when to follow plan         max_plan_idx = plan_from_length.index(from_seq_length)        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...er().__init__()          self.max_seqlen = config.max_position_embeddings         self.seed = seed          if config.hidde...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...d=None):         super().__init__()          self.max_seqlen = config.max_position_embeddings         self.see...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `max_tokens_to_attend`

Occurrences: 3

Context: ...okens: 2 * num_random_blocks * block_size         max_tokens_to_attend = (5 + 2 * self.config.num_random_blocks) * self....

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         new_e...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `middle_query_matrix`

Occurrences: 5

Context: ...//from_block_size-4, 3*to_block_size, -1]         middle_query_matrix = blocked_query_matrix[:, :, 2:-2]          # sli...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `middle_seq`

Occurrences: 9

Context: ...lf.training:             return rand_attn         middle_seq = np.arange(1, to_seq_length // to_block_size - 1...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_bart`

Occurrences: 4

Context: ...ion_ids)   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_big_bird`

Occurrences: 3

Context: ...cale   # Copied from transformers.models.big_bird.modeling_big_bird.BigBirdSelfAttention with BigBird->BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_bigbird_pegasus`

Occurrences: 4

Context: ...e padding behavior, you should read             [`modeling_bigbird_pegasus._prepare_decoder_attention_mask`] and modify to y...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_mbart`

Occurrences: 1

Context: ...dim)      # Copied from transformers.models.mbart.modeling_mbart.MBartDecoderLayer.forward     def forward(       ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_pegasus`

Occurrences: 1

Context: ...    )   # Copied from transformers.models.pegasus.modeling_pegasus.PegasusDecoderWrapper with Pegasus->BigBirdPegasu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t,     Seq2SeqSequenceClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `n_heads`

Occurrences: 85

Context: ...om_blocked_mask,         to_blocked_mask,         n_heads,         n_rand_blocks,         attention_head_si...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `n_rand_blocks`

Occurrences: 31

Context: ...        to_blocked_mask,         n_heads,         n_rand_blocks,         attention_head_size,         from_block_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `n_random_blocks`

Occurrences: 1

Context: ...            dim=2,         )  # [bsz, n_heads, (4+n_random_blocks)*to_block_size, -1]         second_last_value_mat...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `new_bias`

Occurrences: 3

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = self.final_logits_bias[:, :new_num_tokens]     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...izing: bool = True     ) -> nn.Embedding:         new_embeddings = super().resize_token_embeddings(new_num_tokens,...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `new_num_tokens`

Occurrences: 6

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `new_ones`

Occurrences: 4

Context: ..., :, :, -to_block_size:],                 to_mask.new_ones([bsz, 1, 1, n_rand_blocks * to_block_size]),     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_attention_heads`

Occurrences: 24

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...summary_ids = model.generate(inputs["input_ids"], num_beams=4, max_length=15)         >>> tokenizer.batch_dec...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...    # Total number of blocks in the mmask         num_blocks = from_seq_length // from_block_size         # Nu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...  input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):      ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         super().__init...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_head`

Occurrences: 1

Context: ...      Returns:             adjacency list of size num_head where each element is of size from_seq_length//fr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ...     to_block_size=to_block_size,                 num_heads=n_heads,                 plan_from_length=plan_fr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_indices_to_gather`

Occurrences: 4

Context: ...dices: {indices.shape[:2]}"             )         num_indices_to_gather = indices.shape[-2] * indices.shape[-1]         n...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_indices_to_pick_from`

Occurrences: 2

Context: ...r = indices.shape[-2] * indices.shape[-1]         num_indices_to_pick_from = params.shape[2]          shift = torch.arange(i...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...l,             config.d_model,             config.num_labels,             config.classifier_dropout,         )...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_rand_blocks`

Occurrences: 31

Context: ...  rand_attn,         num_attention_heads,         num_rand_blocks,         batch_size,         from_seq_length,    ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_rand_tokens`

Occurrences: 2

Context: ...kens: 3 x block_size         #     random tokens: num_rand_tokens x block_size          # ETC:         #     global...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_random_blocks`

Occurrences: 10

Context: ...n_heads = config.num_attention_heads         self.num_random_blocks = config.num_random_blocks         self.block_siz...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...m_rand_blocks*to_block_size].         """         num_windows = from_seq_length // from_block_size - 2         ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ..._bias(self, new_num_tokens: int) -> None:         old_num_tokens = self.final_logits_bias.shape[-1]         if new...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `original_full`

Occurrences: 15

Context: ...ttention_type          if self.attention_type == "original_full":             self.self = BigBirdPegasusSelfAtten...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `out_flattened`

Occurrences: 2

Context: ...(-1, params.shape[-2], params.shape[-1])          out_flattened = flattened_params.index_select(0, flattened_indi...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `output_attentions`

Occurrences: 71

Context: ..._mask=None,         past_key_values=None,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `output_hidden_states`

Occurrences: 43

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `pad_id`

Occurrences: 2

Context: ...ck_size`: {block_size}"             )             pad_id = self.config.pad_token_id             device = h...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...    @property     def dummy_inputs(self):         pad_token = self.config.pad_token_id         input_ids = to...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...  def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `padding_idx`

Occurrences: 8

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `padding_len`

Occurrences: 10

Context: ...elf.attention_type == "block_sparse":             padding_len, hidden_states, attention_mask = self._pad_to_blo...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `past_key_values`

Occurrences: 63

Context: ...one,         encoder_attention_mask=None,         past_key_values=None,         output_attentions=False,         ca...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...rward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `perm_block`

Occurrences: 3

Context: ...pe=np.int32)         # permute the blocks         perm_block = np.random.permutation(to_block_list)          #...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `pl_id`

Occurrences: 8

Context: ...                           )                  for pl_id in range(plan_idx):                     if plan_n...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `plan_block_length`

Occurrences: 15

Context: ..._size         # Number of blocks per plan         plan_block_length = np.array(plan_from_length) // from_block_size  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `plan_from_length`

Occurrences: 19

Context: ...q_length,             seed=self.seed,             plan_from_length=None,             plan_num_rand_blocks=None,     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `plan_idx`

Occurrences: 24

Context: ...locks from the legally allowed blocks         for plan_idx in range(max_plan_idx + 1):             rnd_r_cnt...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `plan_num_rand_blocks`

Occurrences: 28

Context: ...d,             plan_from_length=None,             plan_num_rand_blocks=None,             output_attentions=output_attent...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `pooler_dropout`

Occurrences: 2

Context: ...inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):         super().__init__()        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...ape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ):         """...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `q_idx`

Occurrences: 9

Context: ...layer`             # sliding keys             for q_idx in range(from_seq_len // from_block_size - 4):   ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ....model = BigBirdPegasusModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `query_layer`

Occurrences: 7

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `rand_attn`

Occurrences: 39

Context: ...72, 4096]:  # old plans used in paper             rand_attn = [                 self._bigbird_block_rand_mask...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `rand_band_product`

Occurrences: 5

Context: ..._size-4, n_rand_blocks*to_block_size, -1]         rand_band_product = self.torch_bmm_nd_transpose(middle_query_matrix...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `rand_mask`

Occurrences: 12

Context: ...attn for _ in range(batch_size)], dim=0)          rand_mask = self._create_rand_mask_from_inputs(            ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `randn_attn`

Occurrences: 1

Context: ...# random key block -> based on indices stored in `randn_attn`          second_last_key_mat = torch.cat(       ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `random_keys`

Occurrences: 3

Context: ... attention scores         # q[1] x (sliding_keys, random_keys, global_keys)         # sliding key blocks -> 2nd...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ....model = BigBirdPegasusModel(config)         self.register_buffer("final_logits_bias", torch.zeros((1, self.model.s...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...         return self.model.get_decoder()      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `return_dict`

Occurrences: 51

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ):         r"""      ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...okenizer([ARTICLE_TO_SUMMARIZE], max_length=4096, return_tensors="pt", truncation=True)          >>> # Generate Su...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `right_slice`

Occurrences: 8

Context: ...k_size,                     )                     right_slice = w2[:, 4 * to_block_size :]                     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `rnd_r_cnt`

Occurrences: 8

Context: ... plan_idx in range(max_plan_idx + 1):             rnd_r_cnt = 0             if plan_idx > 0:                 ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...s_shift = torch.div(shift, num_indices_to_gather, rounding_mode="floor") * num_indices_to_pick_from          flat...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `rsqrt_d`

Occurrences: 9

Context: ...the number of blocks needs to be same!")          rsqrt_d = 1 / math.sqrt(attention_head_size)         bsz ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.embed_tokens = BigBirdPega...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_attn_weights`

Occurrences: 5

Context: ...ad, second_rand_pad)) * attn_mask_penalty         second_attn_weights = nn.functional.softmax(             second_produ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         second_context_layer = self.torch_bmm_nd(second_attn_weights, second_v...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_key_mat`

Occurrences: 2

Context: ...        # global key blocks -> 1st block          second_key_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_attn_weights`

Occurrences: 5

Context: ...econd_last_rand_pad)) * attn_mask_penalty         second_last_attn_weights = nn.functional.softmax(             second_last_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         second_last_context_layer = self.torch_bmm_nd(second_last_attn_weights, sec...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_key_mat`

Occurrences: 2

Context: ... based on indices stored in `randn_attn`          second_last_key_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_product`

Occurrences: 5

Context: ...ck_size, (4+n_rand_blocks)*to_block_size]         second_last_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_rand_pad`

Occurrences: 2

Context: ...          ],             dim=3,         )         second_last_rand_pad = torch.cat(             [                 rand_m...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_seq_pad`

Occurrences: 2

Context: ...x[:, :, -2], second_last_key_mat, ndim=4)         second_last_seq_pad = torch.cat(             [                 to_mas...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_last_value_mat`

Occurrences: 2

Context: ...s, (4+n_random_blocks)*to_block_size, -1]         second_last_value_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_product`

Occurrences: 5

Context: ...ck_size, (4+n_rand_blocks)*to_block_size]         second_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_rand_pad`

Occurrences: 2

Context: ...          ],             dim=3,         )         second_rand_pad = torch.cat(             [                 rand_m...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_seq_pad`

Occurrences: 2

Context: ..._matrix[:, :, 1], second_key_mat, ndim=4)         second_seq_pad = torch.cat(             [                 to_mas...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `second_value_mat`

Occurrences: 2

Context: ...ads, (4+n_rand_blocks)*to_block_size, -1]         second_value_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `selected_random_blocks`

Occurrences: 4

Context: ... 2:             illegal_blocks.append(1)          selected_random_blocks = []          for i in range(to_end_block_id - to...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...self.self_attn_layer_norm(hidden_states)          self_attention_outputs = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...     self.embed_dim = config.d_model         self.self_attn = BigBirdPegasusEncoderAttention(config, seed=see...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_attn_cache`

Occurrences: 2

Context: ...seq_length, device=inputs_embeds.device)          self_attn_cache = (             past_key_values.self_attention_ca...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...sEncoderAttention(config, seed=seed)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `self_outputs`

Occurrences: 4

Context: ...lf.attention_type == "original_full":             self_outputs = self.self(                 hidden_states,      ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `sentence_representation`

Occurrences: 2

Context: ...t have the same number of <eos> tokens.")         sentence_representation = hidden_states[eos_mask, :].view(hidden_states.s...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ...        if position_ids is None:             bsz, seq_len = input_ids_shape[:2]             position_ids = ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...  cache_position=None,     ):         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `sequence`

Occurrences: 32

Context: ...e != 0:             raise ValueError("Query sided sequence length must be multiple of block size")          ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `sequence_length`

Occurrences: 15

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...         if padding_len > 0:             # unpad `sequence_output` because the calling function is expecting a leng...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `set_attention_type`

Occurrences: 6

Context: ...onfig.hidden_size, bias=config.use_bias)      def set_attention_type(self, value: str):         if value not in ["orig...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ... self.model.decoder.embed_tokens = value      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...e__)  _EXPECTED_OUTPUT_SHAPE = [1, 7, 1024]   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...)         >>> tokenizer.batch_decode(summary_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `sliding_keys`

Occurrences: 3

Context: ...   # 2nd block attention scores         # q[1] x (sliding_keys, random_keys, global_keys)         # sliding key ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...Optional[list[torch.FloatTensor]] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `summary_ids`

Occurrences: 2

Context: ...True)          >>> # Generate Summary         >>> summary_ids = model.generate(inputs["input_ids"], num_beams=4...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...PegasusConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["BigBirdPegasusEn...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Provide for translati...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...l_full":             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_block`

Occurrences: 2

Context: ...ock cannot choose random attention on second last to_block         if block_id == 1:             illegal_blo...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_block_list`

Occurrences: 2

Context: ...cks from which to choose random attention         to_block_list = np.arange(to_start_block_id, to_end_block_id, d...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_block_size`

Occurrences: 120

Context: ...rom_seq_length = seqlen         from_block_size = to_block_size = self.block_size          if from_seq_length % f...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_blocked_mask`

Occurrences: 18

Context: ...ask=None,         from_blocked_mask=None,         to_blocked_mask=None,         output_attentions=None,     ):     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_blocks`

Occurrences: 1

Context: ...ze num_rand_blocks.         """         # list of to_blocks from which to choose random attention         to_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_end_block_id`

Occurrences: 11

Context: ...th[plan_idx - 1],                                 to_end_block_id=plan_block_length[plan_idx],                     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_mask`

Occurrences: 24

Context: ...  band_mask=None,         from_mask=None,         to_mask=None,         from_blocked_mask=None,         to_...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_seq_len`

Occurrences: 23

Context: ...        batch_size,         from_seq_len,         to_seq_len,         seed,         plan_from_length,         ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_seq_length`

Occurrences: 14

Context: ...ch_size, seqlen, _ = hidden_states.size()         to_seq_length = from_seq_length = seqlen         from_block_siz...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `to_start_block_id`

Occurrences: 13

Context: ...ck_id=blk_rw_idx,                                 to_start_block_id=plan_block_length[plan_idx - 1],                 ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `torch`

Occurrences: 173

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `torch_bmm_nd`

Occurrences: 7

Context: ...layer, attention_probs      @staticmethod     def torch_bmm_nd(inp_1, inp_2, ndim=None):         """Fast nd matr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `torch_bmm_nd_transpose`

Occurrences: 7

Context: ...e[ndim - 1])         )      @staticmethod     def torch_bmm_nd_transpose(inp_1, inp_2, ndim=None):         """Fast nd matr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `torch_gather_b2`

Occurrences: 3

Context: ... block for randn attn         gathered_key = self.torch_gather_b2(blocked_key_matrix, rand_attn)         gathered_k...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...urn super().forward(position_ids)   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.bart.modeling_bart.BartAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bart.modeling_bart.BartAttention with BartConfig->BigBirdPegasusConfig, Bart->BigB...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.bart.modeling_bart.BartClassificationHead`

Occurrences: 1

Context: ..._weights)          return outputs   # Copied from transformers.models.bart.modeling_bart.BartClassificationHead with Bart->BigBirdPegasus class BigBirdPegasusCla...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.bart.modeling_bart.BartForConditionalGeneration`

Occurrences: 1

Context: ...e used for summarization.     """ ) # Copied from transformers.models.bart.modeling_bart.BartForConditionalGeneration with Bart->BigBirdPegasus, BART->BIGBIRD_PEGASUS ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.bart.modeling_bart.BartScaledWordEmbedding`

Occurrences: 1

Context: ...urn super().forward(position_ids)   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->BigBirdPegasus class BigBirdPegasusSca...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.big_bird.modeling_big_bird.BigBirdBlockSparseAttention`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.big_bird.modeling_big_bird.BigBirdBlockSparseAttention with BigBird->BigBirdPegasus class BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.big_bird.modeling_big_bird.BigBirdModel.create_masks_for_block_sparse_attn`

Occurrences: 1

Context: ...ion_type(value)      @staticmethod  # Copied from transformers.models.big_bird.modeling_big_bird.BigBirdModel.create_masks_for_block_sparse_attn     def create_masks_for_block_sparse_attn(attent...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.big_bird.modeling_big_bird.BigBirdSelfAttention`

Occurrences: 1

Context: ...ard(input_ids) * self.embed_scale   # Copied from transformers.models.big_bird.modeling_big_bird.BigBirdSelfAttention with BigBird->BigBirdPegasus class BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.mbart.modeling_mbart.MBartDecoderLayer.forward`

Occurrences: 1

Context: ...= nn.LayerNorm(self.embed_dim)      # Copied from transformers.models.mbart.modeling_mbart.MBartDecoderLayer.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.pegasus.modeling_pegasus.PegasusDecoderWrapper`

Occurrences: 1

Context: ...uts.encoder_attentions,         )   # Copied from transformers.models.pegasus.modeling_pegasus.PegasusDecoderWrapper with Pegasus->BigBirdPegasus class BigBirdPegasus...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...d).to(hidden_states.device)          if len(torch.unique_consecutive(eos_mask.sum(1))) > 1:             raise ValueErr...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `use_bias`

Occurrences: 9

Context: ...nfig.hidden_size, self.all_head_size, bias=config.use_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `use_cache`

Occurrences: 39

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `value_layer`

Occurrences: 12

Context: ...ey_values.layers[self.layer_idx].keys             value_layer = past_key_values.layers[self.layer_idx].values  ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...irdPegasusScaledWordEmbedding(             config.vocab_size, embed_dim, self.padding_idx, embed_scale=embed_s...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `which`

Occurrences: 2

Context: ...actually dropping out entire tokens to attend to, which might         # seem a bit unusual, but is taken ...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `window_block_left`

Occurrences: 11

Context: ...rom_length,         plan_num_rand_blocks,         window_block_left=1,         window_block_right=1,         global_b...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

### `window_block_right`

Occurrences: 11

Context: ...rand_blocks,         window_block_left=1,         window_block_right=1,         global_block_top=1,         global_blo...

[View in documentation](modeling_bigbird_pegasus.py_docs.md)

