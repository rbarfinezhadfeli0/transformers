# Keywords: modeling_xlm_roberta.py

**File**: `src/transformers/models/xlm_roberta/modeling_xlm_roberta.py`
**Keywords extracted**: 226

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN, gelu from ...cache_utils import Cache, DynamicCa...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...mers import AutoTokenizer, XLMRobertaForCausalLM, AutoConfig         >>> import torch          >>> tokenizer =...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, XLMRobertaForCausalLM, AutoConfig         >>> im...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ns import ACT2FN, gelu from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...rt ACT2FN, gelu from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...u from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `FloatTensor`

Occurrences: 31

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2019 Facebook AI Research and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...fig.hidden_size, config.hidden_size)         self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `LongTensor`

Occurrences: 41

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([XLMRobertaLayer(config, layer_idx=i) for i in ra...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `Optional`

Occurrences: 82

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `TransformersKwargs`

Occurrences: 14

Context: ...rt apply_chunking_to_forward from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `Unpack`

Occurrences: 14

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class XLMRobertaAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaClassificationHead`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class XLMRobertaClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaConfig`

Occurrences: 2

Context: ...del_inputs from .configuration_xlm_roberta import XLMRobertaConfig   logger = logging.get_logger(__name__)   def eag...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaCrossAttention`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class XLMRobertaCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaEmbeddings`

Occurrences: 3

Context: ...ad):             init.zeros_(module.bias)   class XLMRobertaEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaEncoder`

Occurrences: 2

Context: ... incremental_indices.long() + padding_idx   class XLMRobertaEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaForCausalLM`

Occurrences: 4

Context: ... head on top for CLM fine-tuning.     """ ) class XLMRobertaForCausalLM(XLMRobertaPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaForMaskedLM`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class XLMRobertaForMaskedLM(XLMRobertaPreTrainedModel):     _tied_weights_key...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaForMultipleChoice(XLMRobertaPreTrainedModel):     def __init__(self...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaForQuestionAnswering(XLMRobertaPreTrainedModel):     def __init__(self...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class XLMRobertaForSequenceClassification(XLMRobertaPreTrainedModel):     def __init__(self...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaForTokenClassification(XLMRobertaPreTrainedModel):     def __init__(self...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaIntermediate`

Occurrences: 2

Context: ...    return attention_output, attn_weights   class XLMRobertaIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaLMHead`

Occurrences: 4

Context: ...ntion_output)         return layer_output   class XLMRobertaLMHead(nn.Module):     """XLMRoberta Head for masked lan...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaLayer`

Occurrences: 4

Context: ...nput_tensor)         return hidden_states   class XLMRobertaLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaModel`

Occurrences: 8

Context: ...     return pooled_output   @auto_docstring class XLMRobertaModel(XLMRobertaPreTrainedModel):     _no_split_modules...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class XLMRobertaOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaPooler`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class XLMRobertaPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaPreTrainedModel`

Occurrences: 9

Context: ...oder(x)          return x   @auto_docstring class XLMRobertaPreTrainedModel(PreTrainedModel):     config_class = XLMRobertaCo...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class XLMRobertaSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `XLMRobertaSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class XLMRobertaSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...class XLMRobertaSelfAttention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `_create_attention_masks`

Occurrences: 2

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `add_pooling_layer`

Occurrences: 9

Context: ...XLMRobertaLayer"]      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = XLMRobertaCrossAttention if is_cross_attention ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attention_mask`

Occurrences: 54

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `auto_docstring`

Occurrences: 16

Context: ..._forward from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...edModel):     config_class = XLMRobertaConfig     base_model_prefix = "roberta"     supports_gradient_checkpointing =...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...t from ...activations import ACT2FN, gelu from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_xlm_rober...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_xlm_roberta import XLMRoberta...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...r(config.hidden_size, config.hidden_size)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...s XLMRobertaPreTrainedModel(PreTrainedModel):     config_class = XLMRobertaConfig     base_model_prefix = "rober...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `configuration_xlm_roberta`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_xlm_roberta import XLMRobertaConfig   logger = logging.get_lo...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)          if inpu...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 self_at...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...sk, encoder_attention_mask   @auto_docstring(     custom_intro="""     XLM-RoBERTa Model with a `language modeli...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...fig   logger = logging.get_logger(__name__)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `encoder_attention_mask`

Occurrences: 24

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `encoder_hidden_states`

Occurrences: 28

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `forward`

Occurrences: 19

Context: ...ausal         self.layer_idx = layer_idx      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("FacebookAI/roberta-base")         >>> config = A...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...oberta import XLMRobertaConfig   logger = logging.get_logger(__name__)   def eager_attention_forward(     modu...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = XLMRobertaEmbe...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `hidden_size`

Occurrences: 35

Context: ...ne):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `hidden_states`

Occurrences: 56

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, gelu f...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `inputs_embeds`

Occurrences: 40

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `is_causal`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `is_decoder`

Occurrences: 14

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `lm_head`

Occurrences: 14

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.decoder.weight": "roberta.embeddings.word_embeddi...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= labels.to(prediction_scores.device)             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `modular_xlm_roberta`

Occurrences: 2

Context: ...enerated from src/transformers/models/xlm_roberta/modular_xlm_roberta.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ons": XLMRobertaCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...aLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)      def forward(self, features, **kwargs):     ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embe...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `past_key_values_length`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if posit...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `position_ids`

Occurrences: 39

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ... self.num_labels = config.num_labels         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...ues,             use_cache=use_cache,             return_dict=True,             **kwargs,         )          hi...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `self_attention_output`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = XLMRobertaAttention(...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the token_type_i...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs.last_hidden_state         poole...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...bertaConfig     base_model_prefix = "roberta"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `token_type_ids`

Occurrences: 39

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `torch`

Occurrences: 142

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/xlm_roberta/modular_xlm_roberta.py. #     ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `type_vocab_size`

Occurrences: 13

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.decoder = nn.Linear(config.hidden_size, config.vocab_size)         self.bias = nn.Parameter(torch.zeros(con...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_xlm_roberta.py_docs.md)

### `xlm_roberta`

Occurrences: 2

Context: ...omatically generated from src/transformers/models/xlm_roberta/modular_xlm_roberta.py. #               Do NOT ed...

[View in documentation](modeling_xlm_roberta.py_docs.md)

