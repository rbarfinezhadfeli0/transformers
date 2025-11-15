# Keywords: modeling_gpt2.py

**File**: `src/transformers/models/gpt2/modeling_gpt2.py`
**Keywords extracted**: 264

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN, get_activation from ...cache_utils import Cache,...

[View in documentation](modeling_gpt2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import Con...

[View in documentation](modeling_gpt2.py_docs.md)

### `AutoTokenizer`

Occurrences: 8

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_gpt2.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_gpt2.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Quest...

[View in documentation](modeling_gpt2.py_docs.md)

### `Cache`

Occurrences: 11

Context: ...ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_gpt2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_gpt2.py_docs.md)

### `Conv1D`

Occurrences: 8

Context: ...ONS, PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_gpt2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_gpt2.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ... get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_gpt2.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...n from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_gpt2.py_docs.md)

### `FloatTensor`

Occurrences: 37

Context: ...self,         hidden_states: Optional[tuple[torch.FloatTensor]],         past_key_values: Optional[Cache] = Non...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2Attention`

Occurrences: 4

Context: ... 2)      return attn_output, attn_weights   class GPT2Attention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2Block`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class GPT2Block(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2Config`

Occurrences: 4

Context: ...g,     logging, ) from .configuration_gpt2 import GPT2Config   logger = logging.get_logger(__name__)   def eag...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2DoubleHeadsModel`

Occurrences: 4

Context: ...index in the     input sequence).     """ ) class GPT2DoubleHeadsModel(GPT2PreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2DoubleHeadsModelOutput`

Occurrences: 3

Context: ...sentences are consecutive or not.     """ ) class GPT2DoubleHeadsModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2ForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPT2ForQuestionAnswering(GPT2PreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2ForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`GPT2ForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2ForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPT2ForTokenClassification(GPT2PreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2LMHeadModel`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class GPT2LMHeadModel(GPT2PreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2MLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class GPT2MLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2Model`

Occurrences: 7

Context: ...orch.FloatTensor]] = None   @auto_docstring class GPT2Model(GPT2PreTrainedModel):     _supports_param_buffer_...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2PreTrainedModel`

Occurrences: 8

Context: ...t)          return output   @auto_docstring class GPT2PreTrainedModel(PreTrainedModel):     config: GPT2Config     base...

[View in documentation](modeling_gpt2.py_docs.md)

### `GPT2SequenceSummary`

Occurrences: 2

Context: ...eling_xlm.XLMSequenceSummary with XLM->GPT2 class GPT2SequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_gpt2.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_gpt2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...tion_mask_for_sdpa from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_gpt2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2018 The OpenAI Team Authors and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_gpt2.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...None else 4 * hidden_size          self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)      ...

[View in documentation](modeling_gpt2.py_docs.md)

### `LlamaModel`

Occurrences: 1

Context: ..._attention_mask_with_cache_position() copied from LlamaModel         if attention_mask is not None and attenti...

[View in documentation](modeling_gpt2.py_docs.md)

### `LongTensor`

Occurrences: 45

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_gpt2.py_docs.md)

### `Megatron`

Occurrences: 3

Context: ...more efficient w/ alpha param for scaling -- from Megatron-LM)         bsz, num_heads, q_seq_len, dk = query...

[View in documentation](modeling_gpt2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ch_utils import Conv1D from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configu...

[View in documentation](modeling_gpt2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([GPT2Block(config, layer_idx=i) for i in range(co...

[View in documentation](modeling_gpt2.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_gpt2.py_docs.md)

### `Optional`

Occurrences: 102

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_gpt2.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import Conv1D from ...utils...

[View in documentation](modeling_gpt2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 12

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_gpt2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch OpenAI GPT-2 model."""  import math from collecti...

[View in documentation](modeling_gpt2.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modeling_gpt2.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ...le-choice classification head on top e.g. for     RocStories/SWAG tasks. The two heads are two linear layers. ...

[View in documentation](modeling_gpt2.py_docs.md)

### `RuntimeError`

Occurrences: 5

Context: ...  # Need to be a tensor, otherwise we get error: `RuntimeError: expected scalar type float but found double`.   ...

[View in documentation](modeling_gpt2.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...Attentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_gpt2.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     mc_logits (`torch.FloatTensor` of shape `(b...

[View in documentation](modeling_gpt2.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_gpt2.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"`embed_dim` must be divisible ...

[View in documentation](modeling_gpt2.py_docs.md)

### `WhisperDecoder`

Occurrences: 1

Context: .../transformers/models/whisper/modeling_whisper.py::WhisperDecoder         if use_cache:             if past_key_val...

[View in documentation](modeling_gpt2.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...weights   class GPT2Attention(nn.Module):     def __init__(self, config, is_cross_attention=False, layer_idx...

[View in documentation](modeling_gpt2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...(*inputs, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_gpt2.py_docs.md)

### `_prepare_4d_attention_mask_for_sdpa`

Occurrences: 2

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask_for_sdpa from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_gpt2.py_docs.md)

### `_upcast_and_reordered_attn`

Occurrences: 2

Context: ... self.is_causal = not is_cross_attention      def _upcast_and_reordered_attn(self, query, key, value, attention_mask=None):   ...

[View in documentation](modeling_gpt2.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...termediate_size)         self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(config.resid_p...

[View in documentation](modeling_gpt2.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_gpt2.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ...eps=config.layer_norm_epsilon)          if config.add_cross_attention:             self.crossattention = GPT2Attention(...

[View in documentation](modeling_gpt2.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...t also!)         >>> num_added_tokens = tokenizer.add_special_tokens({"cls_token": "[CLS]"})         >>> # Update the ...

[View in documentation](modeling_gpt2.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_gpt2.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...self.config.add_cross_attention else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_gpt2.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...ut_shape[1:] + (hidden_states.size(-1),)          all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_gpt2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...lf.config._attn_implementation == "eager"         attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_gpt2.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ...ager_attention_forward(module, query, key, value, attention_mask, **kwargs):     attn_weights = torch.matmul(query...

[View in documentation](modeling_gpt2.py_docs.md)

### `attn_dropout`

Occurrences: 4

Context: ...ights.type(value.dtype)     attn_weights = module.attn_dropout(attn_weights)      attn_output = torch.matmul(att...

[View in documentation](modeling_gpt2.py_docs.md)

### `attn_output`

Occurrences: 20

Context: ..._weights = module.attn_dropout(attn_weights)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_gpt2.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...m)          self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.r...

[View in documentation](modeling_gpt2.py_docs.md)

### `attn_weights`

Occurrences: 49

Context: ...query, key, value, attention_mask, **kwargs):     attn_weights = torch.matmul(query, key.transpose(-1, -2))     ...

[View in documentation](modeling_gpt2.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...onv1D from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configuration_gpt2 import G...

[View in documentation](modeling_gpt2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: GPT2Config     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_gpt2.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...    hidden_states (`torch.FloatTensor` of shape `[batch_size, seq_len, hidden_size]`):                 The hid...

[View in documentation](modeling_gpt2.py_docs.md)

### `c_attn`

Occurrences: 4

Context: ...     if self.is_cross_attention:             self.c_attn = Conv1D(2 * self.embed_dim, self.embed_dim)     ...

[View in documentation](modeling_gpt2.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = Conv1D(intermediate_size, embed_dim)         se...

[View in documentation](modeling_gpt2.py_docs.md)

### `c_proj`

Occurrences: 5

Context: ...(3 * self.embed_dim, self.embed_dim)         self.c_proj = Conv1D(self.embed_dim, self.embed_dim)         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `cache`

Occurrences: 4

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_gpt2.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_gpt2.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...activations import ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_gpt2.py_docs.md)

### `causal_mask`

Occurrences: 8

Context: ...key_length = query.size(-2), key.size(-2)         causal_mask = module.bias[:, :, key_length - query_length : k...

[View in documentation](modeling_gpt2.py_docs.md)

### `classifier_dropout`

Occurrences: 7

Context: ...r = GPT2Model(config)         if hasattr(config, "classifier_dropout") and config.classifier_dropout is not None:     ...

[View in documentation](modeling_gpt2.py_docs.md)

### `cls_index`

Occurrences: 14

Context: ...n of all tokens hidden states                 - `"cls_index"` -- Supply a Tensor of classification token posi...

[View in documentation](modeling_gpt2.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...num_added_tokens = tokenizer.add_special_tokens({"cls_token": "[CLS]"})         >>> # Update the model embedd...

[View in documentation](modeling_gpt2.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ... >>> cls_token_location = [tokens.index(tokenizer.cls_token_id) for tokens in encoded_choices]          >>> inpu...

[View in documentation](modeling_gpt2.py_docs.md)

### `cls_token_location`

Occurrences: 2

Context: ...tokenizer.encode(s) for s in choices]         >>> cls_token_location = [tokens.index(tokenizer.cls_token_id) for token...

[View in documentation](modeling_gpt2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."PyTorch OpenAI GPT-2 model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_gpt2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_gpt2.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_gpt2.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...      attentions=all_self_attentions,             cross_attentions=all_cross_attentions,         )   @auto_docstring...

[View in documentation](modeling_gpt2.py_docs.md)

### `cross_attn_output`

Occurrences: 2

Context: ...s = self.ln_cross_attn(hidden_states)             cross_attn_output, cross_attn_weights = self.crossattention(       ...

[View in documentation](modeling_gpt2.py_docs.md)

### `cross_attn_weights`

Occurrences: 2

Context: ...ttn(hidden_states)             cross_attn_output, cross_attn_weights = self.crossattention(                 hidden_sta...

[View in documentation](modeling_gpt2.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_gpt2.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...onfig.n_layer))   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of models predicti...

[View in documentation](modeling_gpt2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_gpt2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_gpt2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def eager_attention_forward(module, query, key, value, attention_mask, **kwar...

[View in documentation](modeling_gpt2.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...embed_dim)          self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([GPT2Block(config...

[View in documentation](modeling_gpt2.py_docs.md)

### `embed_dim`

Occurrences: 22

Context: ...rch.tensor(-1e4), persistent=False)          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_gpt2.py_docs.md)

### `embedding_layer`

Occurrences: 1

Context: ...beddings with the new vocabulary size         >>> embedding_layer = model.resize_token_embeddings(len(tokenizer))  ...

[View in documentation](modeling_gpt2.py_docs.md)

### `encoded_choices`

Occurrences: 3

Context: ...CLS]", "Hello, my cat is cute [CLS]"]         >>> encoded_choices = [tokenizer.encode(s) for s in choices]         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 18

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_gpt2.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_gpt2.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_gpt2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_gpt2.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_gpt2.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_gpt2.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_gpt2.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_gpt2.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... hidden_states = self.ln_2(hidden_states)         feed_forward_hidden_states = self.mlp(hidden_states)         # residual conn...

[View in documentation](modeling_gpt2.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_gpt2.py_docs.md)

### `forward`

Occurrences: 10

Context: ...        return attn_output, attn_weights      def forward(         self,         hidden_states: Optional[tu...

[View in documentation](modeling_gpt2.py_docs.md)

### `from`

Occurrences: 24

Context: ...e. """PyTorch OpenAI GPT-2 model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_gpt2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...HeadsModel          >>> tokenizer = AutoTokenizer.from_pretrained("openai-community/gpt2")         >>> model = GPT2...

[View in documentation](modeling_gpt2.py_docs.md)

### `full_like`

Occurrences: 1

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_gpt2.py_docs.md)

### `get_activation`

Occurrences: 2

Context: ...zation as init from ...activations import ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_gpt2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_gpt2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_gpt2 import GPT2Config   logger = logging.get_logger(__name__)   def eager_attention_forward(module, q...

[View in documentation](modeling_gpt2.py_docs.md)

### `get_seq_length`

Occurrences: 7

Context: ...lues` is `None` else             `past_key_values.get_seq_length()` (`sequence_length` of input past key value sta...

[View in documentation](modeling_gpt2.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py         if isinstance(module, PreTrainedModel)...

[View in documentation](modeling_gpt2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...dim, eps=config.layer_norm_epsilon)          self.gradient_checkpointing = False         self._attn_implementation = confi...

[View in documentation](modeling_gpt2.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         self.s...

[View in documentation](modeling_gpt2.py_docs.md)

### `hidden_dropout`

Occurrences: 3

Context: ....classifier_dropout         elif hasattr(config, "hidden_dropout") and config.hidden_dropout is not None:         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...ersistent=False)          self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_hea...

[View in documentation](modeling_gpt2.py_docs.md)

### `hidden_states`

Occurrences: 80

Context: ...n_weights      def forward(         self,         hidden_states: Optional[tuple[torch.FloatTensor]],         past...

[View in documentation](modeling_gpt2.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_gpt2.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_gpt2.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, get_ac...

[View in documentation](modeling_gpt2.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...         hidden_size = config.hidden_size         inner_dim = config.n_inner if config.n_inner is not None el...

[View in documentation](modeling_gpt2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_gpt2.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_gpt2.py_docs.md)

### `input_ids_length`

Occurrences: 14

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_gpt2.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_gpt2.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_gpt2.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ... class GPT2MLP(nn.Module):     def __init__(self, intermediate_size, config):         super().__init__()         embe...

[View in documentation](modeling_gpt2.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...2":                 encoder_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_gpt2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...out = nn.Dropout(config.resid_pdrop)         self.is_causal = not is_cross_attention      def _upcast_and_reo...

[View in documentation](modeling_gpt2.py_docs.md)

### `is_cross_attention`

Occurrences: 16

Context: ... / float(module.layer_idx + 1)      if not module.is_cross_attention:         # if only "normal" attention layer imple...

[View in documentation](modeling_gpt2.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...key_values, EncoderDecoderCache):                 is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_gpt2.py_docs.md)

### `k_seq_len`

Occurrences: 4

Context: ...heads, q_seq_len, dk = query.size()         _, _, k_seq_len, _ = key.size()          # Preallocate attn_weigh...

[View in documentation](modeling_gpt2.py_docs.md)

### `key_length`

Occurrences: 8

Context: ...ayer implements causal mask         query_length, key_length = query.size(-2), key.size(-2)         causal_mas...

[View in documentation](modeling_gpt2.py_docs.md)

### `key_states`

Occurrences: 13

Context: ...alues is not None and is_updated:                 key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_gpt2.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_gpt2.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_gpt2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_gpt2.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `layer_idx`

Occurrences: 16

Context: ...       attn_weights = attn_weights / float(module.layer_idx + 1)      if not module.is_cross_attention:      ...

[View in documentation](modeling_gpt2.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ... self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)         self.attn = GPT2Attention(config=config,...

[View in documentation](modeling_gpt2.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_gpt2.py_docs.md)

### `lm_logits`

Occurrences: 6

Context: ...input_ids, mc_token_ids=mc_token_ids)         >>> lm_logits = outputs.logits         >>> mc_logits = outputs....

[View in documentation](modeling_gpt2.py_docs.md)

### `lm_loss`

Occurrences: 5

Context: ... mc_logits.size(-1)), mc_labels.view(-1))         lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_gpt2.py_docs.md)

### `ln_cross_attn`

Occurrences: 2

Context: ...ntion=True, layer_idx=layer_idx)             self.ln_cross_attn = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_gpt2.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.ln_f = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_gpt2.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_gpt2.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...one         if mc_labels is not None:             loss_fct = CrossEntropyLoss()             mc_loss = loss_f...

[View in documentation](modeling_gpt2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...     # Flatten the tokens             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_gpt2.py_docs.md)

### `mask_value`

Occurrences: 8

Context: ...- query_length : key_length, :key_length]         mask_value = torch.finfo(attn_weights.dtype).min         # N...

[View in documentation](modeling_gpt2.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ...nt=False,         )         self.register_buffer("masked_bias", torch.tensor(-1e4), persistent=False)          ...

[View in documentation](modeling_gpt2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_attn_m...

[View in documentation](modeling_gpt2.py_docs.md)

### `math`

Occurrences: 2

Context: ...icense. """PyTorch OpenAI GPT-2 model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_gpt2.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...lf.config = config         max_positions = config.max_position_embeddings         self.register_buffer(             "bias",...

[View in documentation](modeling_gpt2.py_docs.md)

### `max_positions`

Occurrences: 5

Context: ...).__init__()         self.config = config         max_positions = config.max_position_embeddings         self.reg...

[View in documentation](modeling_gpt2.py_docs.md)

### `mc_labels`

Occurrences: 5

Context: ...nsor` of shape `(1,)`, *optional*, returned when `mc_labels` is provided):         Multiple choice classifica...

[View in documentation](modeling_gpt2.py_docs.md)

### `mc_logits`

Occurrences: 10

Context: ...es for each vocabulary token before SoftMax).     mc_logits (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_gpt2.py_docs.md)

### `mc_loss`

Occurrences: 8

Context: ...is provided):         Language modeling loss.     mc_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_gpt2.py_docs.md)

### `mc_token_ids`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         mc_token_ids: Optional[torch.LongTensor] = None,         label...

[View in documentation](modeling_gpt2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask_for_sdpa from ....

[View in documentation](modeling_gpt2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...mport _prepare_4d_attention_mask_for_sdpa from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_gpt2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_gpt2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_gpt2.py_docs.md)

### `modeling_whisper`

Occurrences: 1

Context: ...d on pattern from src/transformers/models/whisper/modeling_whisper.py::WhisperDecoder         if use_cache:         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `modeling_xlm`

Occurrences: 1

Context: ...n outputs   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->GPT2 class GPT2Seque...

[View in documentation](modeling_gpt2.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_gpt2.py_docs.md)

### `multiple_choice_head`

Occurrences: 2

Context: ...embd, config.vocab_size, bias=False)         self.multiple_choice_head = GPT2SequenceSummary(config)          # Initiali...

[View in documentation](modeling_gpt2.py_docs.md)

### `n_embd`

Occurrences: 3

Context: ...l(config)         self.lm_head = nn.Linear(config.n_embd, config.vocab_size, bias=False)          # Initia...

[View in documentation](modeling_gpt2.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...e = config.hidden_size         inner_dim = config.n_inner if config.n_inner is not None else 4 * hidden_siz...

[View in documentation](modeling_gpt2.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...fig.initializer_range / math.sqrt(2 * self.config.n_layer))   @dataclass @auto_docstring(     custom_intro=...

[View in documentation](modeling_gpt2.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...eTrainedModel):             for name, p in module.named_parameters():                 if name == "c_proj.weight":   ...

[View in documentation](modeling_gpt2.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      @auto_do...

[View in documentation](modeling_gpt2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...  super().__init__(*inputs, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_gpt2.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_added_tokens`

Occurrences: 1

Context: ...vocabulary (we should train it also!)         >>> num_added_tokens = tokenizer.add_special_tokens({"cls_token": "[CL...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_choices, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...2Block(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.ln_f = nn.LayerNorm(self.embed_di...

[View in documentation](modeling_gpt2.py_docs.md)

### `num_labels`

Occurrences: 23

Context: ...) -- If `True`, the projection outputs to `config.num_labels` classes               (otherwise to `config.hidd...

[View in documentation](modeling_gpt2.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_gpt2.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_gpt2.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...hidden_states = self.drop(hidden_states)          output_shape = (-1,) + input_shape[1:] + (hidden_states.size(-...

[View in documentation](modeling_gpt2.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_gpt2.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_gpt2.py_docs.md)

### `past_key_values`

Occurrences: 72

Context: ...ates: Optional[tuple[torch.FloatTensor]],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_gpt2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gpt2.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_gpt2.py_docs.md)

### `position_embeds`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          position_embeds = self.wpe(position_ids)         hidden_states = ...

[View in documentation](modeling_gpt2.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_gpt2.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_gpt2.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_gpt2.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     ModelOut...

[View in documentation](modeling_gpt2.py_docs.md)

### `q_attn`

Occurrences: 4

Context: ... self.embed_dim, self.embed_dim)             self.q_attn = Conv1D(self.embed_dim, self.embed_dim)         ...

[View in documentation](modeling_gpt2.py_docs.md)

### `q_seq_len`

Occurrences: 4

Context: ...ling -- from Megatron-LM)         bsz, num_heads, q_seq_len, dk = query.size()         _, _, k_seq_len, _ = k...

[View in documentation](modeling_gpt2.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...self.transformer = GPT2Model(config)         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modeling_gpt2.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...l" attention layer implements causal mask         query_length, key_length = query.size(-2), key.size(-2)       ...

[View in documentation](modeling_gpt2.py_docs.md)

### `query_states`

Occurrences: 7

Context: ..._attention=True)`."                 )             query_states = self.q_attn(hidden_states)             attentio...

[View in documentation](modeling_gpt2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ons = config.max_position_embeddings         self.register_buffer(             "bias",             torch.tril(torch...

[View in documentation](modeling_gpt2.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 3

Context: ...x         self.layer_idx = layer_idx         self.reorder_and_upcast_attn = config.reorder_and_upcast_attn          if self...

[View in documentation](modeling_gpt2.py_docs.md)

### `resid_dropout`

Occurrences: 2

Context: ...pout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.resid_pdrop)         self.is_...

[View in documentation](modeling_gpt2.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...p)         self.resid_dropout = nn.Dropout(config.resid_pdrop)         self.is_causal = not is_cross_attention ...

[View in documentation](modeling_gpt2.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...cabulary size         >>> embedding_layer = model.resize_token_embeddings(len(tokenizer))          >>> choices = ["Hello, m...

[View in documentation](modeling_gpt2.py_docs.md)

### `return_dict`

Occurrences: 40

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_gpt2.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...     # Layer-wise attention scaling     if module.scale_attn_by_inverse_layer_idx:         attn_weights = attn_weights / float(modu...

[View in documentation](modeling_gpt2.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ...tmul(query, key.transpose(-1, -2))      if module.scale_attn_weights:         attn_weights = attn_weights / torch.full...

[View in documentation](modeling_gpt2.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...y.device)          # Compute Scale Factor         scale_factor = 1.0         if self.scale_attn_weights:        ...

[View in documentation](modeling_gpt2.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_gpt2.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...s = self.ln_1(hidden_states)         attn_output, self_attn_weights = self.attn(             hidden_states,          ...

[View in documentation](modeling_gpt2.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `[batch_size, seq_len, hidden_size]`):                 The hidden state...

[View in documentation](modeling_gpt2.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... to make broadcastable to [batch_size, num_heads, seq_length, seq_length]         _use_sdpa = self._attn_imple...

[View in documentation](modeling_gpt2.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ....FloatTensor` of shape `(batch_size, num_choices, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_gpt2.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_gpt2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_gpt2.py_docs.md)

### `shape_kv`

Occurrences: 6

Context: ...es).split(self.split_size, dim=2)                 shape_kv = (*key_states.shape[:-1], -1, self.head_dim)    ...

[View in documentation](modeling_gpt2.py_docs.md)

### `shape_q`

Occurrences: 2

Context: ...ue_states.view(shape_kv).transpose(1, 2)          shape_q = (*query_states.shape[:-1], -1, self.head_dim)  ...

[View in documentation](modeling_gpt2.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...= lm_logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             loss_f...

[View in documentation](modeling_gpt2.py_docs.md)

### `shift_logits`

Occurrences: 3

Context: ... labels = labels.to(lm_logits.device)             shift_logits = lm_logits[..., :-1, :].contiguous()            ...

[View in documentation](modeling_gpt2.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_gpt2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...  hidden_states = transformer_outputs[0]          slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gpt2.py_docs.md)

### `split_size`

Occurrences: 3

Context: ...m = self.embed_dim // self.num_heads         self.split_size = self.embed_dim         if self.head_dim * self....

[View in documentation](modeling_gpt2.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_gpt2.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_gpt2.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_gpt2.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_gpt2.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_gpt2.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_gpt2.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_gpt2.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_gpt2.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_gpt2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...2Config     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["GPT2Block"]     ...

[View in documentation](modeling_gpt2.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ncoder_attention_mask, dtype=inputs_embeds.dtype, tgt_len=input_shape[-1]                 )             eli...

[View in documentation](modeling_gpt2.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_gpt2.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...       if token_type_ids is not None:             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_gpt2.py_docs.md)

### `token_type_ids`

Occurrences: 21

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_gpt2.py_docs.md)

### `torch`

Occurrences: 129

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_gpt2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_gpt2.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_gpt2.py_docs.md)

### `transformer_outputs`

Occurrences: 24

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_gpt2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...weights,)          return outputs   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with X...

[View in documentation](modeling_gpt2.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->GPT2 class GPT2SequenceSummary(nn.Modul...

[View in documentation](modeling_gpt2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_gpt2.py_docs.md)

### `use_cache`

Occurrences: 30

Context: ...mask: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_gpt2.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_gpt2.py_docs.md)

### `using_eager`

Occurrences: 2

Context: ...values.is_updated[self.layer_idx] = True          using_eager = self.config._attn_implementation == "eager"    ...

[View in documentation](modeling_gpt2.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_gpt2.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...alues.layers[self.layer_idx].keys                 value_states = curr_past_key_values.layers[self.layer_idx].val...

[View in documentation](modeling_gpt2.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...(batch_size, num_choices, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_gpt2.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_gpt2.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_gpt2.py_docs.md)

### `with`

Occurrences: 15

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_gpt2.py_docs.md)

