# Keywords: modeling_mctct.py

**File**: `src/transformers/models/deprecated/mctct/modeling_mctct.py`
**Keywords extracted**: 194

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...nitialization as init from ....activations import ACT2FN from ....file_utils import add_code_sample_docstr...

[View in documentation](modeling_mctct.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...eckpointingLayer from ....modeling_outputs import BaseModelOutput, CausalLMOutput from ....modeling_utils import Pr...

[View in documentation](modeling_mctct.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...lossary#input-ids)         attention_mask (`torch.FloatTensor` of shape `({0})`, *optional*):             Mask ...

[View in documentation](modeling_mctct.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...4d_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput,...

[View in documentation](modeling_mctct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mctct.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...oder_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_mctct.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...e_vocab_size, config.hidden_size)          # self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_mctct.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes the output length ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class MCTCTAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTConfig`

Occurrences: 7

Context: ...s import logging from .configuration_mctct import MCTCTConfig   logger = logging.get_logger(__name__)  _HIDDEN_...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTConv1dSubsampler`

Occurrences: 2

Context: ...is gospel."' _CTC_EXPECTED_LOSS = 1885.65   class MCTCTConv1dSubsampler(nn.Module):     """     Convolutional subsampler:...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTEmbeddings`

Occurrences: 1

Context: ...Time x Frame         return hidden_states   class MCTCTEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTEncoder`

Occurrences: 2

Context: ...delOutput`] instead of a plain tuple. """   class MCTCTEncoder(MCTCTPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTForCTC`

Occurrences: 3

Context: ...ion (CTC).""",     MCTCT_START_DOCSTRING, ) class MCTCTForCTC(MCTCTPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTIntermediate`

Occurrences: 2

Context: ...if we output them          return outputs   class MCTCTIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class MCTCTLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTLayerNorm`

Occurrences: 4

Context: ...s=config.layer_norm_eps)         self.LayerNorm = MCTCTLayerNorm()         self.dropout = nn.Dropout(config.hidden...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTModel`

Occurrences: 4

Context: ... attention mask is (precomputed for all layers in MCTCTModel forward() function)             attention_scores ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MCTCTOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTPreTrainedModel`

Occurrences: 5

Context: ...ntion_output)         return layer_output   class MCTCTPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class MCTCTSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mctct.py_docs.md)

### `MCTCTSelfOutput`

Occurrences: 2

Context: ...f.singleton_weight) + self.singleton_bias   class MCTCTSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mctct.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...         Whether or not to return a [`~file_utils.ModelOutput`] instead of a plain tuple. """   class MCTCTEnco...

[View in documentation](modeling_mctct.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ine 1 of forward().         self.conv_layers = nn.ModuleList(             nn.Conv1d(                 self.in_c...

[View in documentation](modeling_mctct.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...M-CTC-T model."""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_mctct.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...ut, CausalLMOutput from ....modeling_utils import PreTrainedModel from ....pytorch_utils import apply_chunking_to_f...

[View in documentation](modeling_mctct.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...be obtained using [`Wav2Vec2CTCTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mctct.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch M-CTC-T model."""  import math from typing import...

[View in documentation](modeling_mctct.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...nfig.conv_channels is None:                 raise ValueError(                     "Need to specify `conv_chann...

[View in documentation](modeling_mctct.py_docs.md)

### `__init__`

Occurrences: 25

Context: ...uggingface.co/papers/1911.08460)     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_mctct.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 3

Context: ...      init.zeros_(module.singleton_bias)      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_mctct.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...runc") + 1          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length, attention_mask):    ...

[View in documentation](modeling_mctct.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mctct.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...d_module from ....modeling_attn_mask_utils import _prepare_4d_attention_mask from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_mctct.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 3

Context: ...ivations import ACT2FN from ....file_utils import add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_mo...

[View in documentation](modeling_mctct.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: .......file_utils import add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_model_forward from ....i...

[View in documentation](modeling_mctct.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 3

Context: ...add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_model_forward from ....integrations.deepspeed import is_deepspe...

[View in documentation](modeling_mctct.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          sync...

[View in documentation](modeling_mctct.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...ead_size = config.attention_head_dim         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_mctct.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ort PreTrainedModel from ....pytorch_utils import apply_chunking_to_forward from ....utils import logging from .configuration...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_head_dim`

Occurrences: 1

Context: ...n_heads         self.attention_head_size = config.attention_head_dim         self.all_head_size = self.num_attention_h...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = config.attention_head_dim         self.all_head...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_mask`

Occurrences: 44

Context: ...ard(         self,         hidden_states,         attention_mask=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...=False)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.max_position_embeddings = config.m...

[View in documentation](modeling_mctct.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_mctct.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...     models.     """      config: MCTCTConfig     base_model_prefix = "mctct"     main_input_name = "input_features" ...

[View in documentation](modeling_mctct.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...s_to_model_forward(MCTCT_INPUTS_DOCSTRING.format("batch_size, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_mctct.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 2

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_mctct.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 2

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_mctct.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...it__()          self.seq_len_dim = 1         self.chunk_size_feed_forward = config.chunk_size_feed_forward          self.in...

[View in documentation](modeling_mctct.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...DOC,         output_type=BaseModelOutput,         config_class=_CONFIG_FOR_DOC,         modality="audio",       ...

[View in documentation](modeling_mctct.py_docs.md)

### `configuration_mctct`

Occurrences: 1

Context: ...ng_to_forward from ....utils import logging from .configuration_mctct import MCTCTConfig   logger = logging.get_logger(...

[View in documentation](modeling_mctct.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_mctct.py_docs.md)

### `conv_channels`

Occurrences: 3

Context: ...    if self.num_layers > 1:             if config.conv_channels is None:                 raise ValueError(       ...

[View in documentation](modeling_mctct.py_docs.md)

### `conv_dropout`

Occurrences: 1

Context: ...glu_dim          self.dropout = nn.Dropout(config.conv_dropout)          self.num_layers = config.num_conv_layer...

[View in documentation](modeling_mctct.py_docs.md)

### `conv_glu_dim`

Occurrences: 1

Context: ...elf.config = config         self.glu_dim = config.conv_glu_dim          self.dropout = nn.Dropout(config.conv_dr...

[View in documentation](modeling_mctct.py_docs.md)

### `conv_kernel`

Occurrences: 2

Context: ...ing GLU halving         self.kernel_size = config.conv_kernel         self.stride = config.conv_stride         ...

[View in documentation](modeling_mctct.py_docs.md)

### `conv_layers`

Occurrences: 2

Context: ...he padding like line 1 of forward().         self.conv_layers = nn.ModuleList(             nn.Conv1d(          ...

[View in documentation](modeling_mctct.py_docs.md)

### `conv_stride`

Occurrences: 2

Context: ...= config.conv_kernel         self.stride = config.conv_stride          # NOTE: MCTCT by construction only uses ...

[View in documentation](modeling_mctct.py_docs.md)

### `ctc_head`

Occurrences: 2

Context: ...ut_hidden_size = config.hidden_size          self.ctc_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_mctct.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_mctct.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_mctct.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_mctct.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...ngs = config.max_position_embeddings         self.distance_embedding = nn.Embedding(2 * config.max_position_embeddings...

[View in documentation](modeling_mctct.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_mctct.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_mctct.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... or is_fsdp_managed_module(self)         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_mctct.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...r("You have to specify input_features.")          encoder_outputs = self.encoder(             input_features,      ...

[View in documentation](modeling_mctct.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mctct.py_docs.md)

### `expected_loss`

Occurrences: 1

Context: ...    expected_output=_CTC_EXPECTED_OUTPUT,         expected_loss=_CTC_EXPECTED_LOSS,     )     def forward(       ...

[View in documentation](modeling_mctct.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...CONFIG_FOR_DOC,         modality="audio",         expected_output=_EXPECTED_OUTPUT_SHAPE,     )     def forward(   ...

[View in documentation](modeling_mctct.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length, attention_mask):         # generate creates 3D a...

[View in documentation](modeling_mctct.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_mctct.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ... init from ....activations import ACT2FN from ....file_utils import add_code_sample_docstrings, add_start_docs...

[View in documentation](modeling_mctct.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_mctct.py_docs.md)

### `forward`

Occurrences: 14

Context: ...evant when considering the padding like line 1 of forward().         self.conv_layers = nn.ModuleList(     ...

[View in documentation](modeling_mctct.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  MCTCT_IN...

[View in documentation](modeling_mctct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_mctct import MCTCTConfig   logger = logging.get_logger(__name__)  _HIDDEN_STATES_START_POSITION = 1  _CO...

[View in documentation](modeling_mctct.py_docs.md)

### `glu_dim`

Occurrences: 2

Context: ...nit__()         self.config = config         self.glu_dim = config.conv_glu_dim          self.dropout = nn....

[View in documentation](modeling_mctct.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...n range(config.num_hidden_layers)])          self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_mctct.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...te_size, bias=False)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_mctct.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...erNorm()         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_mctct.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...annels = None          self.out_channels = config.hidden_size * 2  # considering GLU halving         self.kerne...

[View in documentation](modeling_mctct.py_docs.md)

### `hidden_state`

Occurrences: 5

Context: ..., 3, 1)  # e.g. [10, 1839, 14, 4]          batch, hidden_state, seq_len, heads = scores.shape          # e.g. [1...

[View in documentation](modeling_mctct.py_docs.md)

### `hidden_states`

Occurrences: 59

Context: ... (0, 0, padding, padding), "constant", 0)         hidden_states = input_features.transpose(1, 2).contiguous()  # ...

[View in documentation](modeling_mctct.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ....num_layers = config.num_conv_layers         self.in_channels = config.input_feat_per_channel * config.input_ch...

[View in documentation](modeling_mctct.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch from torch import nn  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_mctct.py_docs.md)

### `input_channels`

Occurrences: 1

Context: ...channels = config.input_feat_per_channel * config.input_channels          if self.num_layers > 1:             if c...

[View in documentation](modeling_mctct.py_docs.md)

### `input_feat_per_channel`

Occurrences: 1

Context: ...num_conv_layers         self.in_channels = config.input_feat_per_channel * config.input_channels          if self.num_laye...

[View in documentation](modeling_mctct.py_docs.md)

### `input_features`

Occurrences: 22

Context: ...elf.kernel_size)         )      def forward(self, input_features):         # NOTE: in reference to the NOTE in __i...

[View in documentation](modeling_mctct.py_docs.md)

### `input_lengths`

Occurrences: 9

Context: ...)      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modeling_mctct.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...eds=None, past_key_values_length=0     ):         input_shape = input_features.size() if input_features is not ...

[View in documentation](modeling_mctct.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_mctct.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ...res=None, token_type_ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0     ):         inp...

[View in documentation](modeling_mctct.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mctct.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_mctct.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size, bias=False)         if isinstance(config.hidden_...

[View in documentation](modeling_mctct.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...ings - 1, self.attention_head_size)          self.is_decoder = config.is_decoder      def transpose_for_scores...

[View in documentation](modeling_mctct.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...el_forward from ....integrations.deepspeed import is_deepspeed_zero3_enabled from ....integrations.fsdp import is_fsdp_managed...

[View in documentation](modeling_mctct.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...d_zero3_enabled from ....integrations.fsdp import is_fsdp_managed_module from ....modeling_attn_mask_utils import _prepare...

[View in documentation](modeling_mctct.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ..._size * 2  # considering GLU halving         self.kernel_size = config.conv_kernel         self.stride = config...

[View in documentation](modeling_mctct.py_docs.md)

### `kernel_sz`

Occurrences: 3

Context: ...s         """         dilation = 1         for _, kernel_sz, stride in zip(             range(self.config.num...

[View in documentation](modeling_mctct.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...er / math.sqrt(self.attention_head_size)          key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_mctct.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_mctct.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_mctct.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...t_prob = config.hidden_dropout_prob          self.layer_norm = MCTCTLayerNorm()         self.conv = MCTCTConv1...

[View in documentation](modeling_mctct.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.LayerNorm = MCTCTLayerNorm()       ...

[View in documentation](modeling_mctct.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_mctct.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = encoder_layer(                     hidden_state...

[View in documentation](modeling_mctct.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_mctct.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_mctct.py_docs.md)

### `logging`

Occurrences: 2

Context: ...t apply_chunking_to_forward from ....utils import logging from .configuration_mctct import MCTCTConfig   lo...

[View in documentation](modeling_mctct.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: MCTCTConfig     base_model_prefix = "mctct"     main_input_name = "input_features"     supports_gradient_checkpoi...

[View in documentation](modeling_mctct.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_mctct.py_docs.md)

### `math`

Occurrences: 2

Context: ...the License. """PyTorch M-CTC-T model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mctct.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_mctct.py_docs.md)

### `mid_channels`

Occurrences: 4

Context: ...   " layers."                 )              self.mid_channels = config.conv_channels         else:             ...

[View in documentation](modeling_mctct.py_docs.md)

### `mixed_query_layer`

Occurrences: 4

Context: ...,         output_attentions=False,     ):         mixed_query_layer = self.query(hidden_states)         mixed_query_l...

[View in documentation](modeling_mctct.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...tions.fsdp import is_fsdp_managed_module from ....modeling_attn_mask_utils import _prepare_4d_attention_mask from ....modeli...

[View in documentation](modeling_mctct.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._utils import _prepare_4d_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_mctct.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput, CausalLMOutput from ....m...

[View in documentation](modeling_mctct.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...s import BaseModelOutput, CausalLMOutput from ....modeling_utils import PreTrainedModel from ....pytorch_utils imp...

[View in documentation](modeling_mctct.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...r      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_mctct.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mctct.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_mctct.py_docs.md)

### `num_conv_layers`

Occurrences: 2

Context: ...g.conv_dropout)          self.num_layers = config.num_conv_layers         self.in_channels = config.input_feat_per_...

[View in documentation](modeling_mctct.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([MCTCTLayer(config) for _ in range(config.num_hidden_layers)])          self.gradient_checkpointing = False  ...

[View in documentation](modeling_mctct.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...t = nn.Dropout(config.conv_dropout)          self.num_layers = config.num_conv_layers         self.in_channels...

[View in documentation](modeling_mctct.py_docs.md)

### `out_channels`

Occurrences: 2

Context: ...           self.mid_channels = None          self.out_channels = config.hidden_size * 2  # considering GLU halvi...

[View in documentation](modeling_mctct.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...dden_states,         attention_mask=None,         output_attentions=False,     ):         mixed_query_layer = self.qu...

[View in documentation](modeling_mctct.py_docs.md)

### `output_hidden_size`

Occurrences: 2

Context: ...our model's configuration."             )         output_hidden_size = config.hidden_size          self.ctc_head = nn....

[View in documentation](modeling_mctct.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ...rned             tensors for more detail.         output_hidden_states (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mctct.py_docs.md)

### `output_type`

Occurrences: 2

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutput,         config_class=_CONFIG_FOR...

[View in documentation](modeling_mctct.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_mctct.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_mctct.py_docs.md)

### `past_key_values_length`

Occurrences: 3

Context: ..._ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0     ):         input_shape = input_features.siz...

[View in documentation](modeling_mctct.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_mctct.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_mctct.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...       # relative key position embeddings         positional_embedding = self.distance_embedding.weight         relative...

[View in documentation](modeling_mctct.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @add_start_docstrings_to_model_forward(MCT...

[View in documentation](modeling_mctct.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ......modeling_utils import PreTrainedModel from ....pytorch_utils import apply_chunking_to_forward from ....utils i...

[View in documentation](modeling_mctct.py_docs.md)

### `query_layer`

Occurrences: 3

Context: ...se_for_scores(self.value(hidden_states))          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_mctct.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_mctct.py_docs.md)

### `relative_position_embedding_rotate`

Occurrences: 2

Context: ...)).permute(*reversed(range(len(shape))))      def relative_position_embedding_rotate(self, scores):         # NOTE: should re-evaluate...

[View in documentation](modeling_mctct.py_docs.md)

### `relative_position_scores`

Occurrences: 4

Context: ...mbedding = self.distance_embedding.weight         relative_position_scores = torch.einsum("lh, bche -> bcle", positional_emb...

[View in documentation](modeling_mctct.py_docs.md)

### `reshape_fortran`

Occurrences: 3

Context: ...pe)         return x.permute(0, 2, 1, 3)      def reshape_fortran(self, x, shape):         if len(x.shape) > 0:    ...

[View in documentation](modeling_mctct.py_docs.md)

### `return_dict`

Occurrences: 20

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mctct.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ... input_lengths = torch.div(input_lengths, stride, rounding_mode="trunc") + 1          return input_lengths      d...

[View in documentation](modeling_mctct.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_attention_outputs = self.attention(hidden_states, attention_mask, o...

[View in documentation](modeling_mctct.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_mctct.py_docs.md)

### `seq_len`

Occurrences: 11

Context: .... [10, 1839, 14, 4]          batch, hidden_state, seq_len, heads = scores.shape          # e.g. [10, 1853, ...

[View in documentation](modeling_mctct.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...Config):         super().__init__()          self.seq_len_dim = 1         self.chunk_size_feed_forward = config...

[View in documentation](modeling_mctct.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ... not None else inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_mctct.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...orward(MCTCT_INPUTS_DOCSTRING.format("batch_size, sequence_length"))     @add_code_sample_docstrings(         check...

[View in documentation](modeling_mctct.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_mctct.py_docs.md)

### `singleton_bias`

Occurrences: 3

Context: ...weight = nn.Parameter(torch.ones(1))         self.singleton_bias = nn.Parameter(torch.zeros(1))      def forward(s...

[View in documentation](modeling_mctct.py_docs.md)

### `singleton_weight`

Occurrences: 3

Context: ...__(self):         super().__init__()         self.singleton_weight = nn.Parameter(torch.ones(1))         self.single...

[View in documentation](modeling_mctct.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_mctct.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_mctct.py_docs.md)

### `start_dim`

Occurrences: 1

Context: ...layer = context_layer.permute(0, 2, 1, 3).flatten(start_dim=-2)          outputs = (context_layer, attention_...

[View in documentation](modeling_mctct.py_docs.md)

### `subsampled_lengths`

Occurrences: 3

Context: ...ention_mask = attention_mask[:, :, -1]          # subsampled_lengths = attention_mask.sum(-1)         subsampled_lengt...

[View in documentation](modeling_mctct.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...mctct"     main_input_name = "input_features"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_mctct.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...ions = () if output_attentions else None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_mctct.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_mctct.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_mctct.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_mctct.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_mctct.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_mctct.py_docs.md)

### `token_type_ids`

Occurrences: 10

Context: ...     )         self.register_buffer(             "token_type_ids",             torch.zeros(self.position_ids.size(...

[View in documentation](modeling_mctct.py_docs.md)

### `torch`

Occurrences: 38

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from .... import initializa...

[View in documentation](modeling_mctct.py_docs.md)

### `transpose_for_scores`

Occurrences: 4

Context: ...     self.is_decoder = config.is_decoder      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_mctct.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          # self.LayerNorm = ...

[View in documentation](modeling_mctct.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e. """PyTorch M-CTC-T model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mctct.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          input_features = self.layer_norm(input_f...

[View in documentation](modeling_mctct.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_mctct.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_mctct.py_docs.md)

### `with`

Occurrences: 8

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_mctct.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_mctct.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_mctct.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_mctct.py_docs.md)

