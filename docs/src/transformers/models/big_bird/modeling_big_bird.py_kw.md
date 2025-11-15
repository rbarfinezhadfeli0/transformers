# Keywords: modeling_big_bird.py

**File**: `src/transformers/models/big_bird/modeling_big_bird.py`
**Keywords extracted**: 416

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_big_bird.py_docs.md)

### `AutoTokenizer`

Occurrences: 9

Context: ...   ```python         >>> from transformers import AutoTokenizer, BigBirdForPreTraining         >>> import torch  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_big_bird.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_big_bird.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_big_bird.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertEmbeddings.__init__     def __init__(self, config):         ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->BigBird class BigBirdIntermediate(nn.M...

[View in documentation](modeling_big_bird.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->BigBird class BigBirdOutput(nn.Module)...

[View in documentation](modeling_big_bird.py_docs.md)

### `BertPreTrainingHeads`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->BigBird class BigBirdPreTrainingHeads(...

[View in documentation](modeling_big_bird.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->BigBird class BigBirdPredictionHeadTra...

[View in documentation](modeling_big_bird.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BigBird class BigBirdSelfOutput(nn.Mod...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBigModel`

Occurrences: 1

Context: ...pe `(batch_size, 1)`):         pooler output from BigBigModel     """      loss: Optional[torch.FloatTensor] = ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBird`

Occurrences: 14

Context: ...s and # limitations under the License. """PyTorch BigBird model."""  import math from dataclasses import da...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class BigBirdAttention(nn.Module):     def __init__(self, config, seed=N...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdBlockSparseAttention`

Occurrences: 3

Context: ...    return context_layer, attention_probs   class BigBirdBlockSparseAttention(nn.Module):     def __init__(self, config, seed=N...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdClassificationHead`

Occurrences: 2

Context: ...tions=outputs.cross_attentions,         )   class BigBirdClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdConfig`

Occurrences: 2

Context: ...ring, logging from .configuration_big_bird import BigBirdConfig   logger = logging.get_logger(__name__)   _TRIVIA...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdEmbeddings`

Occurrences: 3

Context: ...te/dense",     "dense_1": "qa_outputs", }   class BigBirdEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class BigBirdEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForCausalLM`

Occurrences: 4

Context: ...     logger.warning(                 "When using `BigBirdForCausalLM` as decoder, then `attention_type` must be `origi...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForMaskedLM`

Occurrences: 5

Context: ...uts.attentions,         )   @auto_docstring class BigBirdForMaskedLM(BigBirdPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class BigBirdForMultipleChoice(BigBirdPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`BigBirdForPreTraining`].     """ ) class BigBirdForPreTrainingOutput(Mo...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForPreTrainingOutput`

Occurrences: 3

Context: ...ype of [`BigBirdForPreTraining`].     """ ) class BigBirdForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForQuestionAnswering`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class BigBirdForQuestionAnswering(BigBirdPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForQuestionAnsweringHead`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class BigBirdForQuestionAnsweringHead(nn.Module):     """Head for question answering ta...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForQuestionAnsweringModelOutput`

Occurrences: 3

Context: ...uts of question answering models.     """ ) class BigBirdForQuestionAnsweringModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForSequenceClassification`

Occurrences: 5

Context: ...oled output) e.g. for GLUE tasks.     """ ) class BigBirdForSequenceClassification(BigBirdPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class BigBirdForTokenClassification(BigBirdPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdIntermediate`

Occurrences: 3

Context: ...ng_bert.BertIntermediate with Bert->BigBird class BigBirdIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdLMPredictionHead`

Occurrences: 4

Context: ...ert.BertLMPredictionHead with Bert->BigBird class BigBirdLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class BigBirdLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdModel`

Occurrences: 10

Context: ... attention mask is (precomputed for all layers in BigBirdModel forward() function)             attention_scores ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdOnlyMLMHead`

Occurrences: 3

Context: ...ing_bert.BertOnlyMLMHead with Bert->BigBird class BigBirdOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdOnlyNSPHead`

Occurrences: 1

Context: ...ing_bert.BertOnlyNSPHead with Bert->BigBird class BigBirdOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdOutput`

Occurrences: 3

Context: ...modeling_bert.BertOutput with Bert->BigBird class BigBirdOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdPreTrainedModel`

Occurrences: 10

Context: ...s, seq_relationship_score   @auto_docstring class BigBirdPreTrainedModel(PreTrainedModel):     config: BigBirdConfig     b...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdPreTrainingHeads`

Occurrences: 2

Context: ...ert.BertPreTrainingHeads with Bert->BigBird class BigBirdPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdPredictionHeadTransform`

Occurrences: 2

Context: ...tPredictionHeadTransform with Bert->BigBird class BigBirdPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdSelfAttention`

Occurrences: 3

Context: ...orm(embeddings)         return embeddings   class BigBirdSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_big_bird.py_docs.md)

### `BigBirdSelfOutput`

Occurrences: 2

Context: ...ling_bert.BertSelfOutput with Bert->BigBird class BigBirdSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_big_bird.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_big_bird.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_big_bird.py_docs.md)

### `FloatTensor`

Occurrences: 48

Context: ...onal*, returned when `labels` is provided, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modeling_big_bird.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_big_bird.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_big_bird.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2021 Google Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_big_bird.py_docs.md)

### `LayerNorm`

Occurrences: 16

Context: ...attention/self",     "output_layer_norm": "output/LayerNorm",     "attention_output": "attention/output/dense...

[View in documentation](modeling_big_bird.py_docs.md)

### `LongTensor`

Occurrences: 44

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_big_bird.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_big_...

[View in documentation](modeling_big_bird.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ... = config.attention_type          self.layer = nn.ModuleList(             [BigBirdLayer(config, seed=layer_idx...

[View in documentation](modeling_big_bird.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_big_bird.py_docs.md)

### `Optional`

Occurrences: 98

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_big_bird.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_big_bird.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_big_bird.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BigBird model."""  import math from dataclasses i...

[View in documentation](modeling_big_bird.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_big_bird.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor...

[View in documentation](modeling_big_bird.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...iceModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_big_bird.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...    if not self.is_decoder:                 raise TypeError(f"{self} should be used as a decoder model if cro...

[View in documentation](modeling_big_bird.py_docs.md)

### `ValueError`

Occurrences: 21

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_big_bird.py_docs.md)

### `__init__`

Occurrences: 49

Context: ...sformers.models.bert.modeling_bert.BertEmbeddings.__init__     def __init__(self, config):         super()._...

[View in documentation](modeling_big_bird.py_docs.md)

### `_bigbird_block_rand_mask`

Occurrences: 2

Context: ...er             rand_attn = [                 self._bigbird_block_rand_mask(                     self.max_seqlen, self.max_se...

[View in documentation](modeling_big_bird.py_docs.md)

### `_bigbird_block_rand_mask_with_head`

Occurrences: 2

Context: ...s                 )              rand_attn = self._bigbird_block_rand_mask_with_head(                 from_seq_length=from_seq_len,   ...

[View in documentation](modeling_big_bird.py_docs.md)

### `_create_rand_mask_from_inputs`

Occurrences: 2

Context: ...ge(batch_size)], dim=0)          rand_mask = self._create_rand_mask_from_inputs(             from_blocked_mask, to_blocked_mask, ...

[View in documentation](modeling_big_bird.py_docs.md)

### `_get_rand_attn_plan`

Occurrences: 2

Context: ...    plan_from_length, plan_num_rand_blocks = self._get_rand_attn_plan(                     from_seq_len, from_block_siz...

[View in documentation](modeling_big_bird.py_docs.md)

### `_get_single_block_row_attention`

Occurrences: 4

Context: ..._attn[h][blk_rw_idx, rnd_r_cnt:curr_r_cnt] = self._get_single_block_row_attention(                                 block_id=blk_rw_...

[View in documentation](modeling_big_bird.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_big_bird.py_docs.md)

### `_pad_to_block_size`

Occurrences: 2

Context: ...              inputs_embeds,             ) = self._pad_to_block_size(                 input_ids=input_ids,            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `add_cross_attention`

Occurrences: 9

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_big_bird.py_docs.md)

### `add_pooling_layer`

Occurrences: 8

Context: ...ard pass.     """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_big_bird.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_big_bird.py_docs.md)

### `all_head_size`

Occurrences: 9

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_big_bird.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...OutputWithPastAndCrossAttentions, tuple]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_big_bird.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_big_bird.py_docs.md)

### `answer_end_index`

Occurrences: 2

Context: ...index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.end_logits.argmax()         >>> predict...

[View in documentation](modeling_big_bird.py_docs.md)

### `answer_start_index`

Occurrences: 2

Context: ...   ...     outputs = model(**inputs)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answe...

[View in documentation](modeling_big_bird.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_big_bird.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ....input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]         >>> predicted_token_id = logits[...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_head_size`

Occurrences: 14

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_mask`

Occurrences: 65

Context: ...ard(         self,         hidden_states,         attention_mask=None,         encoder_hidden_states=None,        ...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...    "output_layer_norm": "output/LayerNorm",     "attention_output": "attention/output/dense",     "output": "output...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_probs`

Occurrences: 22

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...e_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.is_decoder = config.is_decoder     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_big_bird.py_docs.md)

### `attention_type`

Occurrences: 36

Context: ...ed=None):         super().__init__()         self.attention_type = config.attention_type         self.config = con...

[View in documentation](modeling_big_bird.py_docs.md)

### `attn_mask_penalty`

Occurrences: 9

Context: ...ntion_head_size)         bsz = batch_size         attn_mask_penalty = -10000.0          # generate random attention a...

[View in documentation](modeling_big_bird.py_docs.md)

### `attn_probs_view`

Occurrences: 8

Context: ...ration is done for each heads                     attn_probs_view = attention_probs.view(                         b...

[View in documentation](modeling_big_bird.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...ftmax since attention matrix is completed         attn_weights = nn.functional.softmax(             band_product...

[View in documentation](modeling_big_bird.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_big_bird import BigB...

[View in documentation](modeling_big_bird.py_docs.md)

### `band_mask`

Occurrences: 23

Context: ...ard(         self,         hidden_states,         band_mask=None,         from_mask=None,         to_mask=Non...

[View in documentation](modeling_big_bird.py_docs.md)

### `band_product`

Occurrences: 2

Context: ...g attention scores matrix for all q[-2:2]         band_product = torch.cat(             [first_band_product, inn...

[View in documentation](modeling_big_bird.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: BigBirdConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_big_bird.py_docs.md)

### `batch_dim`

Occurrences: 3

Context: ...hts):                 # p1, i1, w1 corresponds to batch_dim i.e. following operation is done for each sequenc...

[View in documentation](modeling_big_bird.py_docs.md)

### `batch_size`

Occurrences: 49

Context: ...alse,         cache_position=None,     ):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_big_bird.py_docs.md)

### `big_bird_attention`

Occurrences: 1

Context: ...et_logger(__name__)   _TRIVIA_QA_MAPPING = {     "big_bird_attention": "attention/self",     "output_layer_norm": "out...

[View in documentation](modeling_big_bird.py_docs.md)

### `bigbird_block_sparse_attention`

Occurrences: 2

Context: ... )          context_layer, attention_probs = self.bigbird_block_sparse_attention(             query_layer,             key_layer, ...

[View in documentation](modeling_big_bird.py_docs.md)

### `blk_rw_idx`

Occurrences: 9

Context: ..._blocks[: plan_idx + 1]))                     for blk_rw_idx in range(global_block_top, plan_block_length[plan...

[View in documentation](modeling_big_bird.py_docs.md)

### `block`

Occurrences: 41

Context: ...("Query sided sequence length must be multiple of block size")          if to_seq_length % to_block_size ...

[View in documentation](modeling_big_bird.py_docs.md)

### `block_id`

Occurrences: 9

Context: ...ck_row_attention(                                 block_id=blk_rw_idx,                                 to_st...

[View in documentation](modeling_big_bird.py_docs.md)

### `block_size`

Occurrences: 36

Context: ...om_blocks = config.num_random_blocks         self.block_size = config.block_size          self.attention_head_...

[View in documentation](modeling_big_bird.py_docs.md)

### `block_sparse`

Occurrences: 18

Context: ...seed)         elif self.config.attention_type == "block_sparse":             self.self = BigBirdBlockSparseAtten...

[View in documentation](modeling_big_bird.py_docs.md)

### `blocked_encoder_mask`

Occurrences: 13

Context: ...    from_mask=None,         to_mask=None,         blocked_encoder_mask=None,         past_key_values=None,         outpu...

[View in documentation](modeling_big_bird.py_docs.md)

### `blocked_key_matrix`

Occurrences: 15

Context: ... // from_block_size, from_block_size, -1)         blocked_key_matrix = key_layer.view(bsz, n_heads, to_seq_len // to_b...

[View in documentation](modeling_big_bird.py_docs.md)

### `blocked_query_matrix`

Occurrences: 6

Context: ... from_seq_len, from_block_size         )          blocked_query_matrix = query_layer.view(bsz, n_heads, from_seq_len // ...

[View in documentation](modeling_big_bird.py_docs.md)

### `blocked_value_matrix`

Occurrences: 15

Context: ..._len // to_block_size, to_block_size, -1)         blocked_value_matrix = value_layer.view(bsz, n_heads, to_seq_len // to...

[View in documentation](modeling_big_bird.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_big_bird.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ...es=None,         output_attentions=False,         cache_position=None,     ):         batch_size, seq_length, _ = ...

[View in documentation](modeling_big_bird.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_big_bird.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...tention_type = config.attention_type         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_big_bird.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...r(config.hidden_size, config.hidden_size)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_big_bird.py_docs.md)

### `configuration_big_bird`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_big_bird import BigBirdConfig   logger = logging.get_logge...

[View in documentation](modeling_big_bird.py_docs.md)

### `context_layer`

Occurrences: 24

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `create_band_mask_from_inputs`

Occurrences: 2

Context: ...size is {block_size}."             )          def create_band_mask_from_inputs(from_blocked_mask, to_blocked_mask):             ...

[View in documentation](modeling_big_bird.py_docs.md)

### `create_masks_for_block_sparse_attn`

Occurrences: 2

Context: ...ncoder_mask, band_mask, from_mask, to_mask = self.create_masks_for_block_sparse_attn(                 attention_mask, self.block_size ...

[View in documentation](modeling_big_bird.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...s_attention=True`"                 )              cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_big_bird.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...gth(self.layer_idx) > 0:             # reuse k,v, cross_attentions             key_layer = past_key_values.layers[se...

[View in documentation](modeling_big_bird.py_docs.md)

### `curr_r_cnt`

Occurrences: 6

Context: ..._num_rand_blocks[:plan_idx]))                     curr_r_cnt = int(np.sum(plan_num_rand_blocks[: plan_idx + 1]...

[View in documentation](modeling_big_bird.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_big_bird.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...s_(module.bias)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`BigBirdForPreTraining`]....

[View in documentation](modeling_big_bird.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...rd model."""  import math from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_big_bird.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...e. """PyTorch BigBird model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_big_bird.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...utoTokenizer, BigBirdForMaskedLM         >>> from datasets import load_dataset          >>> tokenizer = Auto...

[View in documentation](modeling_big_bird.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_big_bird.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ...s):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_big_bird.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_big_bird.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_attention_mask`

Occurrences: 22

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         past_key_values=None,         outpu...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_hidden_states`

Occurrences: 28

Context: ...dden_states,         attention_mask=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_output`

Occurrences: 3

Context: ...n_size, config.num_labels)      def forward(self, encoder_output):         hidden_states = self.dropout(encoder_ou...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...length=past_key_values_length,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_big_bird.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_big_bird.py_docs.md)

### `end_logits`

Occurrences: 9

Context: ...rt_logits: Optional[torch.FloatTensor] = None     end_logits: Optional[torch.FloatTensor] = None     pooler_ou...

[View in documentation](modeling_big_bird.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_big_bird.py_docs.md)

### `exp_blocked_key_matrix`

Occurrences: 2

Context: ...       # global keys -> 1st & last block          exp_blocked_key_matrix = torch.cat(             [blocked_key_matrix[:, :...

[View in documentation](modeling_big_bird.py_docs.md)

### `exp_blocked_to_pad`

Occurrences: 2

Context: ...    3*to_block_size].             """             exp_blocked_to_pad = torch.cat(                 [to_blocked_mask[:, ...

[View in documentation](modeling_big_bird.py_docs.md)

### `exp_blocked_value_matrix`

Occurrences: 2

Context: ...//from_block_size-4, 3*to_block_size, -1]         exp_blocked_value_matrix = torch.cat(             [blocked_value_matrix[:,...

[View in documentation](modeling_big_bird.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...n_mask, self.block_size             )             extended_attention_mask = None          elif self.attention_type == "orig...

[View in documentation](modeling_big_bird.py_docs.md)

### `extra_globals_tokens`

Occurrences: 1

Context: ...size          # ETC:         #     global tokens: extra_globals_tokens + 2 x block_size         #     window tokens: 3 x...

[View in documentation](modeling_big_bird.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_big_bird.py_docs.md)

### `first_attn_weights`

Occurrences: 3

Context: ...ct += (1.0 - to_mask) * attn_mask_penalty         first_attn_weights = nn.functional.softmax(             first_produc...

[View in documentation](modeling_big_bird.py_docs.md)

### `first_band_product`

Occurrences: 6

Context: ...# Including 1st block (since it's global)         first_band_product = torch.einsum(             "bhlqd,bhkd->bhlqk", ...

[View in documentation](modeling_big_bird.py_docs.md)

### `first_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         first_context_layer = self.torch_bmm_nd(first_attn_weights, value_lay...

[View in documentation](modeling_big_bird.py_docs.md)

### `first_product`

Occurrences: 5

Context: ...sz, n_heads, from_block_size, to_seq_len]         first_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_big_bird.py_docs.md)

### `flattened_indices`

Occurrences: 2

Context: ...mode="floor") * num_indices_to_pick_from          flattened_indices = indices.view(-1) + indices_shift         flatte...

[View in documentation](modeling_big_bird.py_docs.md)

### `flattened_params`

Occurrences: 2

Context: ...ndices = indices.view(-1) + indices_shift         flattened_params = params.reshape(-1, params.shape[-2], params.sha...

[View in documentation](modeling_big_bird.py_docs.md)

### `forward`

Occurrences: 27

Context: ...   self.hidden_size = config.hidden_size      def forward(         self, input_ids=None, token_type_ids=Non...

[View in documentation](modeling_big_bird.py_docs.md)

### `from`

Occurrences: 54

Context: ...icense. """PyTorch BigBird model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_block`

Occurrences: 2

Context: ...k_right, to_end_block_id)))          # The second from_block cannot choose random attention on second last to_...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_block_size`

Occurrences: 137

Context: ... to_seq_length = from_seq_length = seqlen         from_block_size = to_block_size = self.block_size          if fro...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_blocked_mask`

Occurrences: 13

Context: ...    from_mask=None,         to_mask=None,         from_blocked_mask=None,         to_blocked_mask=None,         outpu...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_blocks`

Occurrences: 1

Context: ...an_idx > 0:                 # set the row for all from_blocks starting from 0 to                 # plan_block_l...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_mask`

Occurrences: 20

Context: ...   hidden_states,         band_mask=None,         from_mask=None,         to_mask=None,         from_blocked_...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("google/bigbird-roberta-base")         >>> model ...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_seq_len`

Occurrences: 38

Context: ...       to_block_size,         batch_size,         from_seq_len,         to_seq_len,         seed,         plan_f...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_seq_length`

Occurrences: 38

Context: ... _ = hidden_states.size()         to_seq_length = from_seq_length = seqlen         from_block_size = to_block_size ...

[View in documentation](modeling_big_bird.py_docs.md)

### `from_start_block_id`

Occurrences: 3

Context: ...lan_num_rand_blocks[: plan_idx + 1]))             from_start_block_id = global_block_top             to_start_block_id ...

[View in documentation](modeling_big_bird.py_docs.md)

### `gathered_key`

Occurrences: 6

Context: ...         # preparing block for randn attn         gathered_key = self.torch_gather_b2(blocked_key_matrix, rand_a...

[View in documentation](modeling_big_bird.py_docs.md)

### `gathered_value`

Occurrences: 6

Context: ...size-2, n_rand_blocks, to_block_size, -1]         gathered_value = self.torch_gather_b2(blocked_value_matrix, rand...

[View in documentation](modeling_big_bird.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)         else:       ...

[View in documentation](modeling_big_bird.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_big_bird.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._big_bird import BigBirdConfig   logger = logging.get_logger(__name__)   _TRIVIA_QA_MAPPING = {     "big_bird_...

[View in documentation](modeling_big_bird.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_big_bird.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...d past_key_values is not None and past_key_values.get_seq_length(self.layer_idx) > 0:             # reuse k,v, cro...

[View in documentation](modeling_big_bird.py_docs.md)

### `global_block_bottom`

Occurrences: 4

Context: ...lock_right=1,         global_block_top=1,         global_block_bottom=1,         global_block_left=1,         global_bl...

[View in documentation](modeling_big_bird.py_docs.md)

### `global_block_left`

Occurrences: 11

Context: ...ock_top=1,         global_block_bottom=1,         global_block_left=1,         global_block_right=1,     ):         "...

[View in documentation](modeling_big_bird.py_docs.md)

### `global_block_right`

Occurrences: 11

Context: ...ck_bottom=1,         global_block_left=1,         global_block_right=1,     ):         """         Create adjacency li...

[View in documentation](modeling_big_bird.py_docs.md)

### `global_block_top`

Occurrences: 6

Context: ...ock_left=1,         window_block_right=1,         global_block_top=1,         global_block_bottom=1,         global_...

[View in documentation](modeling_big_bird.py_docs.md)

### `global_keys`

Occurrences: 3

Context: ...ores         # q[1] x (sliding_keys, random_keys, global_keys)         # sliding key blocks -> 2nd, 3rd blocks ...

[View in documentation](modeling_big_bird.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.gradient_checkpointing = False      def set_attention_type(self, value: ...

[View in documentation](modeling_big_bird.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...:                     # p2, i2, w2 corresponds to head_dim i.e. following operation is done for each heads  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_big_bird.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 7

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_big_bird.py_docs.md)

### `hidden_size`

Occurrences: 40

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_big_bird.py_docs.md)

### `hidden_states`

Occurrences: 90

Context: ...layer_idx      def forward(         self,         hidden_states,         attention_mask=None,         encoder_hid...

[View in documentation](modeling_big_bird.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_big_bird.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_big_bird.py_docs.md)

### `illegal_blocks`

Occurrences: 6

Context: ...ks for the current block id, using window         illegal_blocks = list(range(block_id - window_block_left, block_...

[View in documentation](modeling_big_bird.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...pe[-1])          out_flattened = flattened_params.index_select(0, flattened_indices)          out = out_flattene...

[View in documentation](modeling_big_bird.py_docs.md)

### `indices_shift`

Occurrences: 2

Context: ...indices_to_gather, device=indices.device)         indices_shift = torch.div(shift, num_indices_to_gather, roundin...

[View in documentation](modeling_big_bird.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_big_bird.py_docs.md)

### `inner_band_product`

Occurrences: 6

Context: ...//from_block_size-4, 3*to_block_size, -1]         inner_band_product = self.torch_bmm_nd_transpose(middle_query_matrix...

[View in documentation](modeling_big_bird.py_docs.md)

### `input_ids`

Occurrences: 75

Context: ...onfig.hidden_size      def forward(         self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_big_bird.py_docs.md)

### `input_ids_padding`

Occurrences: 2

Context: ...    if inputs_embeds is not None:                 input_ids_padding = inputs_embeds.new_full(                     (ba...

[View in documentation](modeling_big_bird.py_docs.md)

### `input_shape`

Occurrences: 14

Context: ... ):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_big_bird.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_big_bird.py_docs.md)

### `inputs_embeds`

Occurrences: 56

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0     ):         if ...

[View in documentation](modeling_big_bird.py_docs.md)

### `inputs_embeds_padding`

Occurrences: 2

Context: ...ype=torch.long,                 )                 inputs_embeds_padding = self.embeddings(input_ids_padding)             ...

[View in documentation](modeling_big_bird.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_big_bird.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_big_bird.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `is_cross_attention`

Occurrences: 4

Context: ...)             .transpose(1, 2)         )          is_cross_attention = encoder_hidden_states is not None         curre...

[View in documentation](modeling_big_bird.py_docs.md)

### `is_decoder`

Occurrences: 14

Context: ...config.attention_probs_dropout_prob)         self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modeling_big_bird.py_docs.md)

### `key_layer`

Occurrences: 11

Context: ...        # reuse k,v, cross_attentions             key_layer = past_key_values.layers[self.layer_idx].keys    ...

[View in documentation](modeling_big_bird.py_docs.md)

### `last_attn_weights`

Occurrences: 3

Context: ...ct += (1.0 - to_mask) * attn_mask_penalty         last_attn_weights = nn.functional.softmax(last_product, dim=-1)  # ...

[View in documentation](modeling_big_bird.py_docs.md)

### `last_band_product`

Occurrences: 6

Context: ... Including last block (since it's global)         last_band_product = torch.einsum(             "bhlqd,bhkd->bhlqk", ...

[View in documentation](modeling_big_bird.py_docs.md)

### `last_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         last_context_layer = self.torch_bmm_nd(last_attn_weights, value_laye...

[View in documentation](modeling_big_bird.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_big_bird.py_docs.md)

### `last_idx`

Occurrences: 6

Context: ...n, from_block_size, to_block_size, n_rand_blocks, last_idx=1024                 )[: (from_seq_len // from_bl...

[View in documentation](modeling_big_bird.py_docs.md)

### `last_product`

Occurrences: 5

Context: ...sz, n_heads, from_block_size, to_seq_len]         last_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_idx`

Occurrences: 19

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... DynamicCache(config=self.config)          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...  "layer_normalization": "output/LayerNorm",     "layer_norm": "LayerNorm",     "trivia_qa_head": "qa_classifi...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_normalization`

Occurrences: 1

Context: ...dings",     "embeddings": "bert/embeddings",     "layer_normalization": "output/LayerNorm",     "layer_norm": "LayerNor...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_big_bird.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_big_bird.py_docs.md)

### `length`

Occurrences: 13

Context: ...           raise ValueError("Query sided sequence length must be multiple of block size")          if to_s...

[View in documentation](modeling_big_bird.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ...gBirdForMaskedLM         >>> from datasets import load_dataset          >>> tokenizer = AutoTokenizer.from_pretr...

[View in documentation](modeling_big_bird.py_docs.md)

### `logits_mask`

Occurrences: 9

Context: ...          question_lengths.unsqueeze_(1)          logits_mask = None         if question_lengths is not None:  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_big_bird.py_docs.md)

### `loss_fct`

Occurrences: 19

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             total_loss = los...

[View in documentation](modeling_big_bird.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_big_bird.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...the theoretical maximum value'          >>> # add mask_token         >>> LONG_ARTICLE_TO_MASK = LONG_ARTICLE_T...

[View in documentation](modeling_big_bird.py_docs.md)

### `mask_token_id`

Occurrences: 2

Context: ...mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]         >>> predict...

[View in documentation](modeling_big_bird.py_docs.md)

### `mask_token_index`

Occurrences: 2

Context: ...       >>> # retrieve index of [MASK]         >>> mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0...

[View in documentation](modeling_big_bird.py_docs.md)

### `masked_lm`

Occurrences: 1

Context: ... specified, nsp loss will be             added to masked_lm loss. Input should be a sequence pair (see `input...

[View in documentation](modeling_big_bird.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `math`

Occurrences: 3

Context: ...the License. """PyTorch BigBird model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_big_bird.py_docs.md)

### `max_plan_idx`

Occurrences: 3

Context: ...k_size         # till when to follow plan         max_plan_idx = plan_from_length.index(from_seq_length)        ...

[View in documentation](modeling_big_bird.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_big_bird.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...d=None):         super().__init__()          self.max_seqlen = config.max_position_embeddings         self.see...

[View in documentation](modeling_big_bird.py_docs.md)

### `max_tokens_to_attend`

Occurrences: 3

Context: ...okens: 2 * num_random_blocks * block_size         max_tokens_to_attend = (5 + 2 * self.config.num_random_blocks) * self....

[View in documentation](modeling_big_bird.py_docs.md)

### `middle_query_matrix`

Occurrences: 5

Context: ...//from_block_size-4, 3*to_block_size, -1]         middle_query_matrix = blocked_query_matrix[:, :, 2:-2]          # sli...

[View in documentation](modeling_big_bird.py_docs.md)

### `middle_seq`

Occurrences: 9

Context: ...lf.training:             return rand_attn         middle_seq = np.arange(1, to_seq_length // to_block_size - 1...

[View in documentation](modeling_big_bird.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...eneration(self, input_ids, attention_mask=None, **model_kwargs):         input_shape = input_ids.shape         e...

[View in documentation](modeling_big_bird.py_docs.md)

### `modeling_bert`

Occurrences: 9

Context: ...s."""      # Copied from transformers.models.bert.modeling_bert.BertEmbeddings.__init__     def __init__(self, co...

[View in documentation](modeling_big_bird.py_docs.md)

### `modeling_bigbird`

Occurrences: 1

Context: ...      # pad with position_id = pad_token_id as in modeling_bigbird.BigBirdEmbeddings                 position_ids = ...

[View in documentation](modeling_big_bird.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_big_bird.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_big_bird.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_big_bird.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_big_bird.py_docs.md)

### `n_heads`

Occurrences: 85

Context: ...om_blocked_mask,         to_blocked_mask,         n_heads,         n_rand_blocks,         attention_head_si...

[View in documentation](modeling_big_bird.py_docs.md)

### `n_rand_blocks`

Occurrences: 31

Context: ...        to_blocked_mask,         n_heads,         n_rand_blocks,         attention_head_size,         from_block_...

[View in documentation](modeling_big_bird.py_docs.md)

### `n_random_blocks`

Occurrences: 1

Context: ...            dim=2,         )  # [bsz, n_heads, (4+n_random_blocks)*to_block_size, -1]         second_last_value_mat...

[View in documentation](modeling_big_bird.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_big_bird.py_docs.md)

### `new_embeddings`

Occurrences: 9

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_big_bird.py_docs.md)

### `new_full`

Occurrences: 1

Context: ...                input_ids_padding = inputs_embeds.new_full(                     (batch_size, padding_len),  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `new_ones`

Occurrences: 4

Context: ..., :, :, -to_block_size:],                 to_mask.new_ones([bsz, 1, 1, n_rand_blocks * to_block_size]),     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_big_bird.py_docs.md)

### `next_sentence_label`

Occurrences: 4

Context: ...bels: Optional[torch.FloatTensor] = None,         next_sentence_label: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_big_bird.py_docs.md)

### `next_sentence_loss`

Occurrences: 2

Context: ... not None and total_loss is not None:             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modeling_big_bird.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_attention_heads`

Occurrences: 24

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...    # Total number of blocks in the mmask         num_blocks = from_seq_length // from_block_size         # Nu...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_head`

Occurrences: 1

Context: ...      Returns:             adjacency list of size num_head where each element is of size from_seq_length//fr...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...     to_block_size=to_block_size,                 num_heads=n_heads,                 plan_from_length=plan_fr...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ig, seed=layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.gradient_checkpointing =...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_indices_to_gather`

Occurrences: 4

Context: ...dices: {indices.shape[:2]}"             )         num_indices_to_gather = indices.shape[-2] * indices.shape[-1]         n...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_indices_to_pick_from`

Occurrences: 2

Context: ...r = indices.shape[-2] * indices.shape[-1]         num_indices_to_pick_from = params.shape[2]          shift = torch.arange(i...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)          self.config = config      def forward(s...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_rand_blocks`

Occurrences: 31

Context: ...  rand_attn,         num_attention_heads,         num_rand_blocks,         batch_size,         from_seq_length,    ...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_rand_tokens`

Occurrences: 2

Context: ...kens: 3 x block_size         #     random tokens: num_rand_tokens x block_size          # ETC:         #     global...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_random_blocks`

Occurrences: 10

Context: ...n_heads = config.num_attention_heads         self.num_random_blocks = config.num_random_blocks         self.block_siz...

[View in documentation](modeling_big_bird.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...m_rand_blocks*to_block_size].         """         num_windows = from_seq_length // from_block_size - 2         ...

[View in documentation](modeling_big_bird.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_big_bird.py_docs.md)

### `original_full`

Occurrences: 22

Context: ...= seed          if self.config.attention_type == "original_full":             self.self = BigBirdSelfAttention(co...

[View in documentation](modeling_big_bird.py_docs.md)

### `out_flattened`

Occurrences: 2

Context: ...(-1, params.shape[-2], params.shape[-1])          out_flattened = flattened_params.index_select(0, flattened_indi...

[View in documentation](modeling_big_bird.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_big_bird.py_docs.md)

### `output_attentions`

Occurrences: 48

Context: ..._mask=None,         past_key_values=None,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_big_bird.py_docs.md)

### `output_hidden_states`

Occurrences: 32

Context: ...he=None,         output_attentions=False,         output_hidden_states=False,         band_mask=None,         from_mask=...

[View in documentation](modeling_big_bird.py_docs.md)

### `output_layer_norm`

Occurrences: 1

Context: ...     "big_bird_attention": "attention/self",     "output_layer_norm": "output/LayerNorm",     "attention_output": "at...

[View in documentation](modeling_big_bird.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_big_bird.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_big_bird.py_docs.md)

### `padding_len`

Occurrences: 13

Context: ... == "block_sparse":             (                 padding_len,                 input_ids,                 atten...

[View in documentation](modeling_big_bird.py_docs.md)

### `past_key_values`

Occurrences: 34

Context: ...one,         encoder_attention_mask=None,         past_key_values=None,         output_attentions=False,         ca...

[View in documentation](modeling_big_bird.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ..._ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0     ):         if input_ids is not None:       ...

[View in documentation](modeling_big_bird.py_docs.md)

### `perm_block`

Occurrences: 3

Context: ...pe=np.int32)         # permute the blocks         perm_block = np.random.permutation(to_block_list)          #...

[View in documentation](modeling_big_bird.py_docs.md)

### `pl_id`

Occurrences: 8

Context: ...                           )                  for pl_id in range(plan_idx):                     if plan_n...

[View in documentation](modeling_big_bird.py_docs.md)

### `plan_block_length`

Occurrences: 15

Context: ..._size         # Number of blocks per plan         plan_block_length = np.array(plan_from_length) // from_block_size  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `plan_from_length`

Occurrences: 19

Context: ...q_length,             seed=self.seed,             plan_from_length=None,             plan_num_rand_blocks=None,     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `plan_idx`

Occurrences: 24

Context: ...locks from the legally allowed blocks         for plan_idx in range(max_plan_idx + 1):             rnd_r_cnt...

[View in documentation](modeling_big_bird.py_docs.md)

### `plan_num_rand_blocks`

Occurrences: 28

Context: ...d,             plan_from_length=None,             plan_num_rand_blocks=None,             output_attentions=output_attent...

[View in documentation](modeling_big_bird.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ...ear(config.hidden_size, 2)      def forward(self, pooled_output):         seq_relationship_score = self.seq_relat...

[View in documentation](modeling_big_bird.py_docs.md)

### `pooler_output`

Occurrences: 8

Context: ...ross-Entropy for the start and end positions.     pooler_output (`torch.FloatTensor` of shape `(batch_size, 1)`):...

[View in documentation](modeling_big_bird.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...eddings": "bert/embeddings/word_embeddings",     "position_embedding": "bert/embeddings/position_embeddings",     "typ...

[View in documentation](modeling_big_bird.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...ings",     "position_embedding": "bert/embeddings/position_embeddings",     "type_embeddings": "bert/embeddings/token_t...

[View in documentation](modeling_big_bird.py_docs.md)

### `position_id`

Occurrences: 1

Context: ...ition_ids is not None:                 # pad with position_id = pad_token_id as in modeling_bigbird.BigBirdEmbe...

[View in documentation](modeling_big_bird.py_docs.md)

### `position_ids`

Occurrences: 46

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_big_bird.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_big_bird.py_docs.md)

### `predict_answer_token`

Occurrences: 1

Context: ...r_start_index : answer_end_index + 1]         >>> predict_answer_token = tokenizer.decode(predict_answer_token_ids)     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `predict_answer_token_ids`

Occurrences: 2

Context: ...d_index = outputs.end_logits.argmax()         >>> predict_answer_token_ids = inputs.input_ids[0, answer_start_index : answer...

[View in documentation](modeling_big_bird.py_docs.md)

### `predicted_class_id`

Occurrences: 2

Context: ....     logits = model(**inputs).logits         >>> predicted_class_id = logits.argmax().item()         >>> model.config...

[View in documentation](modeling_big_bird.py_docs.md)

### `predicted_token_id`

Occurrences: 2

Context: ...oken_id)[0].nonzero(as_tuple=True)[0]         >>> predicted_token_id = logits[0, mask_token_index].argmax(axis=-1)    ...

[View in documentation](modeling_big_bird.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_big_bird.py_docs.md)

### `prediction_scores`

Occurrences: 12

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_big_bird.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids, attention_mask=None, **model_kwa...

[View in documentation](modeling_big_bird.py_docs.md)

### `prepare_question_mask`

Occurrences: 2

Context: ...s logits to `-inf`             logits_mask = self.prepare_question_mask(question_lengths, seqlen)             if token_ty...

[View in documentation](modeling_big_bird.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_big_bird.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_big_bird.py_docs.md)

### `q_idx`

Occurrences: 9

Context: ...layer`             # sliding keys             for q_idx in range(from_seq_len // from_block_size - 4):   ...

[View in documentation](modeling_big_bird.py_docs.md)

### `q_lengths`

Occurrences: 4

Context: ...      @staticmethod     def prepare_question_mask(q_lengths: torch.Tensor, maxlen: int):         # q_lengths ...

[View in documentation](modeling_big_bird.py_docs.md)

### `qa_classifier`

Occurrences: 3

Context: ..."layer_norm": "LayerNorm",     "trivia_qa_head": "qa_classifier",     "dense": "intermediate/dense",     "dense_1...

[View in documentation](modeling_big_bird.py_docs.md)

### `qa_outputs`

Occurrences: 3

Context: ...   "dense": "intermediate/dense",     "dense_1": "qa_outputs", }   class BigBirdEmbeddings(nn.Module):     """...

[View in documentation](modeling_big_bird.py_docs.md)

### `query_layer`

Occurrences: 7

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_big_bird.py_docs.md)

### `question_lengths`

Occurrences: 7

Context: ...mask: Optional[torch.FloatTensor] = None,         question_lengths: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_big_bird.py_docs.md)

### `rand_attn`

Occurrences: 39

Context: ...72, 4096]:  # old plans used in paper             rand_attn = [                 self._bigbird_block_rand_mask...

[View in documentation](modeling_big_bird.py_docs.md)

### `rand_band_product`

Occurrences: 5

Context: ..._size-4, n_rand_blocks*to_block_size, -1]         rand_band_product = self.torch_bmm_nd_transpose(middle_query_matrix...

[View in documentation](modeling_big_bird.py_docs.md)

### `rand_mask`

Occurrences: 12

Context: ...attn for _ in range(batch_size)], dim=0)          rand_mask = self._create_rand_mask_from_inputs(            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `randn_attn`

Occurrences: 1

Context: ...# random key block -> based on indices stored in `randn_attn`          second_last_key_mat = torch.cat(       ...

[View in documentation](modeling_big_bird.py_docs.md)

### `random_keys`

Occurrences: 3

Context: ... attention scores         # q[1] x (sliding_keys, random_keys, global_keys)         # sliding key blocks -> 2nd...

[View in documentation](modeling_big_bird.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_big_bird.py_docs.md)

### `rescale_embeddings`

Occurrences: 3

Context: ...=False         )         # End copy          self.rescale_embeddings = config.rescale_embeddings         self.hidden_s...

[View in documentation](modeling_big_bird.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_big_bird.py_docs.md)

### `return_dict`

Occurrences: 58

Context: ...=None,         blocked_encoder_mask=None,         return_dict=True,         cache_position=None,     ) -> Union...

[View in documentation](modeling_big_bird.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `right_slice`

Occurrences: 8

Context: ...k_size,                     )                     right_slice = w2[:, 4 * to_block_size :]                     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `rnd_r_cnt`

Occurrences: 8

Context: ... plan_idx in range(max_plan_idx + 1):             rnd_r_cnt = 0             if plan_idx > 0:                 ...

[View in documentation](modeling_big_bird.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...s_shift = torch.div(shift, num_indices_to_gather, rounding_mode="floor") * num_indices_to_pick_from          flat...

[View in documentation](modeling_big_bird.py_docs.md)

### `rsqrt_d`

Occurrences: 9

Context: ...the number of blocks needs to be same!")          rsqrt_d = 1 / math.sqrt(attention_head_size)         bsz ...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_attn_weights`

Occurrences: 5

Context: ...ad, second_rand_pad)) * attn_mask_penalty         second_attn_weights = nn.functional.softmax(             second_produ...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         second_context_layer = self.torch_bmm_nd(second_attn_weights, second_v...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_key_mat`

Occurrences: 2

Context: ...        # global key blocks -> 1st block          second_key_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_attn_weights`

Occurrences: 5

Context: ...econd_last_rand_pad)) * attn_mask_penalty         second_last_attn_weights = nn.functional.softmax(             second_last_...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_context_layer`

Occurrences: 4

Context: ...] ==> [bsz, n_heads, from_block_size, -1]         second_last_context_layer = self.torch_bmm_nd(second_last_attn_weights, sec...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_key_mat`

Occurrences: 2

Context: ... based on indices stored in `randn_attn`          second_last_key_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_product`

Occurrences: 5

Context: ...ck_size, (4+n_rand_blocks)*to_block_size]         second_last_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_rand_pad`

Occurrences: 2

Context: ...          ],             dim=3,         )         second_last_rand_pad = torch.cat(             [                 rand_m...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_seq_pad`

Occurrences: 2

Context: ...x[:, :, -2], second_last_key_mat, ndim=4)         second_last_seq_pad = torch.cat(             [                 to_mas...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_last_value_mat`

Occurrences: 2

Context: ...s, (4+n_random_blocks)*to_block_size, -1]         second_last_value_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_product`

Occurrences: 5

Context: ...ck_size, (4+n_rand_blocks)*to_block_size]         second_product = self.torch_bmm_nd_transpose(blocked_query_matri...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_rand_pad`

Occurrences: 2

Context: ...          ],             dim=3,         )         second_rand_pad = torch.cat(             [                 rand_m...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_seq_pad`

Occurrences: 2

Context: ..._matrix[:, :, 1], second_key_mat, ndim=4)         second_seq_pad = torch.cat(             [                 to_mas...

[View in documentation](modeling_big_bird.py_docs.md)

### `second_value_mat`

Occurrences: 2

Context: ...ads, (4+n_rand_blocks)*to_block_size, -1]         second_value_mat = torch.cat(             [                 blocke...

[View in documentation](modeling_big_bird.py_docs.md)

### `selected_random_blocks`

Occurrences: 4

Context: ... 2:             illegal_blocks.append(1)          selected_random_blocks = []          for i in range(to_end_block_id - to...

[View in documentation](modeling_big_bird.py_docs.md)

### `self_attention_layer_norm`

Occurrences: 1

Context: ...output/dense",     "output": "output/dense",     "self_attention_layer_norm": "attention/output/LayerNorm",     "intermediate...

[View in documentation](modeling_big_bird.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...ched key/values tuple is at positions 1,2         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `self_outputs`

Occurrences: 4

Context: ...lf.attention_type == "original_full":             self_outputs = self.self(                 hidden_states,      ...

[View in documentation](modeling_big_bird.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... self.num_labels = config.num_labels         self.sep_token_id = config.sep_token_id          self.bert = BigBir...

[View in documentation](modeling_big_bird.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...None else inputs_embeds.shape         batch_size, seq_len = input_shape[:2]          padding_len = (block_s...

[View in documentation](modeling_big_bird.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = BigBirdAttention(con...

[View in documentation](modeling_big_bird.py_docs.md)

### `seq_length`

Occurrences: 18

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_big_bird.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ... config):         super().__init__()         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_big_bird.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_big_bird.py_docs.md)

### `seq_relationship_score`

Occurrences: 8

Context: ...2)      def forward(self, pooled_output):         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_big_bird.py_docs.md)

### `sequence`

Occurrences: 32

Context: ...e != 0:             raise ValueError("Query sided sequence length must be multiple of block size")          ...

[View in documentation](modeling_big_bird.py_docs.md)

### `sequence_length`

Occurrences: 13

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_big_bird.py_docs.md)

### `sequence_output`

Occurrences: 23

Context: ...rdLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_big_bird.py_docs.md)

### `set_attention_type`

Occurrences: 10

Context: ... self.output = BigBirdSelfOutput(config)      def set_attention_type(self, value: str, layer_idx=None):         if val...

[View in documentation](modeling_big_bird.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_big_bird.py_docs.md)

### `set_output_embeddings`

Occurrences: 3

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_big_bird.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_big_bird.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_big_bird.py_docs.md)

### `sliding_keys`

Occurrences: 3

Context: ...   # 2nd block attention scores         # q[1] x (sliding_keys, random_keys, global_keys)         # sliding key ...

[View in documentation](modeling_big_bird.py_docs.md)

### `squad_ds`

Occurrences: 7

Context: ...rained("google/bigbird-roberta-base")         >>> squad_ds = load_dataset("rajpurkar/squad_v2", split="train...

[View in documentation](modeling_big_bird.py_docs.md)

### `start_logits`

Occurrences: 10

Context: ...     loss: Optional[torch.FloatTensor] = None     start_logits: Optional[torch.FloatTensor] = None     end_logit...

[View in documentation](modeling_big_bird.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_big_bird.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_big_bird.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... BigBirdConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_big_bird.py_docs.md)

### `target_end_index`

Occurrences: 2

Context: ...        ```python         >>> target_start_index, target_end_index = torch.tensor([130]), torch.tensor([132])       ...

[View in documentation](modeling_big_bird.py_docs.md)

### `target_start_index`

Occurrences: 2

Context: ...n_ids)         ```          ```python         >>> target_start_index, target_end_index = torch.tensor([130]), torch.te...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_block`

Occurrences: 2

Context: ...ock cannot choose random attention on second last to_block         if block_id == 1:             illegal_blo...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_block_list`

Occurrences: 2

Context: ...cks from which to choose random attention         to_block_list = np.arange(to_start_block_id, to_end_block_id, d...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_block_size`

Occurrences: 120

Context: ...rom_seq_length = seqlen         from_block_size = to_block_size = self.block_size          if from_seq_length % f...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_blocked_mask`

Occurrences: 15

Context: ...ask=None,         from_blocked_mask=None,         to_blocked_mask=None,         output_attentions=None,     ):     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_blocks`

Occurrences: 1

Context: ...ze num_rand_blocks.         """         # list of to_blocks from which to choose random attention         to_...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_end_block_id`

Occurrences: 11

Context: ...th[plan_idx - 1],                                 to_end_block_id=plan_block_length[plan_idx],                     ...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_mask`

Occurrences: 29

Context: ...  band_mask=None,         from_mask=None,         to_mask=None,         from_blocked_mask=None,         to_...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_seq_len`

Occurrences: 23

Context: ...        batch_size,         from_seq_len,         to_seq_len,         seed,         plan_from_length,         ...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_seq_length`

Occurrences: 15

Context: ...ch_size, seqlen, _ = hidden_states.size()         to_seq_length = from_seq_length = seqlen         from_block_siz...

[View in documentation](modeling_big_bird.py_docs.md)

### `to_start_block_id`

Occurrences: 13

Context: ...ck_id=blk_rw_idx,                                 to_start_block_id=plan_block_length[plan_idx - 1],                 ...

[View in documentation](modeling_big_bird.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      # Copied from transformers.mo...

[View in documentation](modeling_big_bird.py_docs.md)

### `token_type_embeddings`

Occurrences: 5

Context: ...eddings",     "type_embeddings": "bert/embeddings/token_type_embeddings",     "embeddings": "bert/embeddings",     "layer...

[View in documentation](modeling_big_bird.py_docs.md)

### `token_type_id`

Occurrences: 1

Context: ..._type_ids, (0, padding_len), value=0)  # pad with token_type_id = 0          return padding_len, input_ids, atten...

[View in documentation](modeling_big_bird.py_docs.md)

### `token_type_ids`

Occurrences: 53

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_big_bird.py_docs.md)

### `torch`

Occurrences: 188

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_big_bird.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_big_bird.py_docs.md)

### `torch_bmm_nd`

Occurrences: 7

Context: ...layer, attention_probs      @staticmethod     def torch_bmm_nd(inp_1, inp_2, ndim=None):         """Fast nd matr...

[View in documentation](modeling_big_bird.py_docs.md)

### `torch_bmm_nd_transpose`

Occurrences: 7

Context: ...e[ndim - 1])         )      @staticmethod     def torch_bmm_nd_transpose(inp_1, inp_2, ndim=None):         """Fast nd matr...

[View in documentation](modeling_big_bird.py_docs.md)

### `torch_gather_b2`

Occurrences: 3

Context: ... block for randn attn         gathered_key = self.torch_gather_b2(blocked_key_matrix, rand_attn)         gathered_k...

[View in documentation](modeling_big_bird.py_docs.md)

### `total_loss`

Occurrences: 13

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None:            ...

[View in documentation](modeling_big_bird.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers`

Occurrences: 13

Context: ... and token_type embeddings."""      # Copied from transformers.models.bert.modeling_bert.BertEmbeddings.__init__...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertEmbeddings.__init__`

Occurrences: 1

Context: ... and token_type embeddings."""      # Copied from transformers.models.bert.modeling_bert.BertEmbeddings.__init__     def __init__(self, config):         super()._...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->BigBird class BigBirdIntermediate(nn.M...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->BigBird class BigBirdLMPredictionHead(...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->BigBird class BigBirdOnlyMLMHead(nn.Mo...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyNSPHead`

Occurrences: 1

Context: ...         return prediction_scores   # Copied from transformers.models.bert.modeling_bert.BertOnlyNSPHead with Bert->BigBird class BigBirdOnlyNSPHead(nn.Mo...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->BigBird class BigBirdOutput(nn.Module)...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPreTrainingHeads`

Occurrences: 1

Context: ...    return seq_relationship_score   # Copied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->BigBird class BigBirdPreTrainingHeads(...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...s=all_cross_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->BigBird class BigBirdPredictionHeadTra...

[View in documentation](modeling_big_bird.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...ed_random_blocks, dtype=np.int32)   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BigBird class BigBirdSelfOutput(nn.Mod...

[View in documentation](modeling_big_bird.py_docs.md)

### `trivia_qa_head`

Occurrences: 1

Context: ...t/LayerNorm",     "layer_norm": "LayerNorm",     "trivia_qa_head": "qa_classifier",     "dense": "intermediate/den...

[View in documentation](modeling_big_bird.py_docs.md)

### `type_embeddings`

Occurrences: 1

Context: ...ing": "bert/embeddings/position_embeddings",     "type_embeddings": "bert/embeddings/token_type_embeddings",     "e...

[View in documentation](modeling_big_bird.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_big_bird.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_big_bird.py_docs.md)

### `use_bias`

Occurrences: 6

Context: ...nfig.hidden_size, self.all_head_size, bias=config.use_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_big_bird.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ..._mask=None,         past_key_values=None,         use_cache=None,         output_attentions=False,         ou...

[View in documentation](modeling_big_bird.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.config.is_decoder:             u...

[View in documentation](modeling_big_bird.py_docs.md)

### `value_layer`

Occurrences: 12

Context: ...ey_values.layers[self.layer_idx].keys             value_layer = past_key_values.layers[self.layer_idx].values  ...

[View in documentation](modeling_big_bird.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_big_bird.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_big_bird.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_big_bird.py_docs.md)

### `which`

Occurrences: 5

Context: ...ered buffer in constructor where it is all zeros, which usually occurs         # when its auto-generated,...

[View in documentation](modeling_big_bird.py_docs.md)

### `window_block_left`

Occurrences: 11

Context: ...rom_length,         plan_num_rand_blocks,         window_block_left=1,         window_block_right=1,         global_b...

[View in documentation](modeling_big_bird.py_docs.md)

### `window_block_right`

Occurrences: 11

Context: ...rand_blocks,         window_block_left=1,         window_block_right=1,         global_block_top=1,         global_blo...

[View in documentation](modeling_big_bird.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      # Co...

[View in documentation](modeling_big_bird.py_docs.md)

### `word_embeddings`

Occurrences: 9

Context: ...",     "intermediate": "intermediate/dense",     "word_embeddings": "bert/embeddings/word_embeddings",     "positio...

[View in documentation](modeling_big_bird.py_docs.md)

