# Keywords: modeling_bert_generation.py

**File**: `src/transformers/models/bert_generation/modeling_bert_generation.py`
**Keywords extracted**: 188

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_bert_generation.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...WithCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, BertGenerationDecoder, BertGenerationConfig     ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 6

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions, CausalLMOutputWithCrossAttentions from ...modeli...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertAttention with Bert->BertGeneration,BERT->BERT_GENERATION c...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertCrossAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->BertGeneration class BertGenerationCro...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertEncoder`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.BertEncoder class BertEncoder(nn.Module):     def __init__(se...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGeneration`

Occurrences: 9

Context: ...dels.bert.modeling_bert.BertSelfOutput with Bert->BertGeneration class BertGenerationSelfOutput(nn.Module):     de...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationAttention`

Occurrences: 3

Context: ... Bert->BertGeneration,BERT->BERT_GENERATION class BertGenerationAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationConfig`

Occurrences: 4

Context: ...inputs from .configuration_bert_generation import BertGenerationConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationCrossAttention`

Occurrences: 3

Context: ...ertCrossAttention with Bert->BertGeneration class BertGenerationCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationDecoder`

Occurrences: 5

Context: ... head on top for CLM fine-tuning.     """ ) class BertGenerationDecoder(BertGenerationPreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationEmbeddings`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class BertGenerationEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationEncoder`

Occurrences: 3

Context: ...without any specific head on top.     """ ) class BertGenerationEncoder(BertGenerationPreTrainedModel):     """      The ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationIntermediate`

Occurrences: 2

Context: ....BertIntermediate with Bert->BertGeneration class BertGenerationIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationLayer`

Occurrences: 3

Context: ...ng_bert.BertLayer with Bert->BertGeneration class BertGenerationLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationOnlyLMHead`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, BertGenerationOnlyLMHead):             init.zeros_(module.bias)   @auto_do...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationOutput`

Occurrences: 2

Context: ...g_bert.BertOutput with Bert->BertGeneration class BertGenerationOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationPreTrainedModel`

Occurrences: 4

Context: ...        return embeddings   @auto_docstring class BertGenerationPreTrainedModel(PreTrainedModel):     config_class = BertGenerati...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationSelfAttention`

Occurrences: 3

Context: ...BertSelfAttention with Bert->BertGeneration class BertGenerationSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertGenerationSelfOutput`

Occurrences: 2

Context: ...rt.BertSelfOutput with Bert->BertGeneration class BertGenerationSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->BertGeneration class BertGenerationInt...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertLayer with Bert->BertGeneration class BertGenerationLay...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->BertGeneration class BertGenerationOut...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->BertGeneration class BertGenerationSel...

[View in documentation](modeling_bert_generation.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BertGeneration class BertGenerationSel...

[View in documentation](modeling_bert_generation.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_bert_generation.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...c for generation."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_bert_generation.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_bert_generation.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ... leveraging Bert or Roberta checkpoints for the [`EncoderDecoderModel`] class as     described in [Leveraging Pre-train...

[View in documentation](modeling_bert_generation.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_bert_generation.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_bert_generation.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_bert_generation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2020 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_bert_generation.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ...fig.hidden_size, config.hidden_size)         self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_bert_generation.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sAttentions]:         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_bert_generation.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...fig         # Ignore copy         self.layer = nn.ModuleList([BertGenerationLayer(config, layer_idx=i) for i i...

[View in documentation](modeling_bert_generation.py_docs.md)

### `Optional`

Occurrences: 44

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_bert_generation.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_bert_generation.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BERT model specific for generation."""  from coll...

[View in documentation](modeling_bert_generation.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...ly_chunking_to_forward from ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modeling_bert_generation.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_bert_generation.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_bert_generation.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...lass BertGenerationSelfOutput(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_bert_generation.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_bert_generation.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_bert_generation.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     TransformersKwargs,   ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = BertGenerationCrossAttention if is_cross_attent...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_bert_generation.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_bert_generation.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils.generic import can_...

[View in documentation](modeling_bert_generation.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del):     config_class = BertGenerationConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_bert_generation.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modeling_bert_generation.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_bert_generation.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_bert_generation.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...ring,     logging, ) from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_bert_gene...

[View in documentation](modeling_bert_generation.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ... ) from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_bert_generation import BertGe...

[View in documentation](modeling_bert_generation.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_bert_generation.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...orch BERT model specific for generation."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_bert_generation.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...rtGenerationPreTrainedModel(PreTrainedModel):     config_class = BertGenerationConfig     base_model_prefix = "b...

[View in documentation](modeling_bert_generation.py_docs.md)

### `configuration_bert_generation`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_bert_generation import BertGenerationConfig   logger = logging.ge...

[View in documentation](modeling_bert_generation.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_bert_generation.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bert_generation.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_bert_generation.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 self_at...

[View in documentation](modeling_bert_generation.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_bert_generation.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_bert_generation.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...  init.zeros_(module.bias)   @auto_docstring(     custom_intro="""     The bare BertGeneration model transformer...

[View in documentation](modeling_bert_generation.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bert_generation.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_bert_generation.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `encoder_attention_mask`

Occurrences: 21

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_bert_generation.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_bert_generation.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `forward`

Occurrences: 13

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tensor, input_tensor: ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("google/bert_for_seq_generation_L-24_bbc_encoder"...

[View in documentation](modeling_bert_generation.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_bert_generation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on import BertGenerationConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.ber...

[View in documentation](modeling_bert_generation.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_bert_generation.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_bert_generation.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = BertGeneration...

[View in documentation](modeling_bert_generation.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_bert_generation.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_bert_generation.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ....__init__()         self.dense = nn.Linear(config.hidden_size, config.hidden_size)         self.LayerNorm = nn....

[View in documentation](modeling_bert_generation.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...onfig.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> tor...

[View in documentation](modeling_bert_generation.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_bert_generation.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_bert_generation.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...persistent=False         )      def forward(self, input_ids=None, position_ids=None, inputs_embeds=None, past...

[View in documentation](modeling_bert_generation.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_bert_generation.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_bert_generation.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ... forward(self, input_ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0):         if input...

[View in documentation](modeling_bert_generation.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_bert_generation.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `is_causal`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_bert_generation.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_bert_generation.py_docs.md)

### `is_decoder`

Occurrences: 14

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_bert_generation.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_bert_generation.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_bert_generation.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_bert_generation.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_bert_generation.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_bert_generation.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_bert_generation.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_bert_generation.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.decoder.weight": "bert.embeddings.word_embeddings...

[View in documentation](modeling_bert_generation.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_bert_generation.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_bert_generation.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.LayerNorm = nn....

[View in documentation](modeling_bert_generation.py_docs.md)

### `modeling_bert`

Occurrences: 10

Context: ..._name__)   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BertGeneration class Be...

[View in documentation](modeling_bert_generation.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bert_generation.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions,...

[View in documentation](modeling_bert_generation.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ntions, CausalLMOutputWithCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_bert_generation.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...: BertGenerationCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_bert_generation.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...nLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_bert_generation.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_bert_generation.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_bert_generation.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ..._ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0):         if input_ids is not None:            ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_bert_generation.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_bert_generation.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_bert_generation.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modeling_bert_generation.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_bert_generation.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_bert_generation.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_bert_generation.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_bert_generation.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...       cache_position=cache_position,             return_dict=True,             **kwargs,         )          hi...

[View in documentation](modeling_bert_generation.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lo, my dog is cute", return_token_type_ids=False, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_token_type_ids=False, return_tensors="pt")         >>> outputs =...

[View in documentation](modeling_bert_generation.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `self_attention_output`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = BertGenerationAttent...

[View in documentation](modeling_bert_generation.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_bert_generation.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs[0]          return BaseModelOut...

[View in documentation](modeling_bert_generation.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_bert_generation.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_bert_generation.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_bert_generation.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_bert_generation.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nerationConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_bert_generation.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_bert_generation.py_docs.md)

### `torch`

Occurrences: 66

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Ber...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertAttention with Bert->BertGeneration,BERT->BERT_GENERATION c...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertCrossAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->BertGeneration class BertGenerationCro...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.bert.modeling_bert.BertEncoder class BertEncoder(nn.Module):     def __init__(se...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...rn attention_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->BertGeneration class BertGenerationInt...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLayer with Bert->BertGeneration class BertGenerationLay...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...uts.past_key_values,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->BertGeneration class BertGenerationOut...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->BertGeneration class BertGenerationSel...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->BertGeneration class BertGenerationSel...

[View in documentation](modeling_bert_generation.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bert_generation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_bert_generation.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_bert_generation.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_bert_generation.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_bert_generation.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word and position embeddings."""      def __init__(sel...

[View in documentation](modeling_bert_generation.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_bert_generation.py_docs.md)

