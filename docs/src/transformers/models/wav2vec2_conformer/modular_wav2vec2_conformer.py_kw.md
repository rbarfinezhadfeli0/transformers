# Keywords: modular_wav2vec2_conformer.py

**File**: `src/transformers/models/wav2vec2_conformer/modular_wav2vec2_conformer.py`
**Keywords extracted**: 193

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...config)      def tie_weights(self):         raise AttributeError("Not needed for Wav2Vec2Conformer")      def free...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils i...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...when `sample_negative_indices` are passed, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...sdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...for 'SAME' padding")         self.layer_norm = nn.LayerNorm(config.hidden_size)         self.pointwise_conv1 ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ): ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ..wav2vec2.modeling...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList([Wav2Vec2ConformerEncoderLayer(config) for _ in r...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...wise_kernel_size - 1) % 2 == 1:             raise ValueError("`config.conv_depthwise_kernel_size` should be a ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerAdapter`

Occurrences: 2

Context: ...(Wav2Vec2GumbelVectorQuantizer):     pass   class Wav2Vec2ConformerAdapter(Wav2Vec2Adapter):     pass   class Wav2Vec2Confor...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerAdapterLayer`

Occurrences: 1

Context: ...nformerAdapter(Wav2Vec2Adapter):     pass   class Wav2Vec2ConformerAdapterLayer(Wav2Vec2AdapterLayer):     pass   @auto_docstring...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerConfig`

Occurrences: 4

Context: ..., ) from .configuration_wav2vec2_conformer import Wav2Vec2ConformerConfig   logger = logging.get_logger(__name__)  _HIDDEN_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerConvolutionModule`

Occurrences: 2

Context: ...eedForward(Wav2Vec2FeedForward):     pass   class Wav2Vec2ConformerConvolutionModule(nn.Module):     """Convolution block used in the ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerEncoder`

Occurrences: 2

Context: ...        return hidden_states, attn_weigts   class Wav2Vec2ConformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerEncoderLayer`

Occurrences: 2

Context: ...rt(self.head_size)          return scores   class Wav2Vec2ConformerEncoderLayer(GradientCheckpointingLayer):     """Conformer blo...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerFeatureEncoder`

Occurrences: 2

Context: ...      return relative_position_embeddings   class Wav2Vec2ConformerFeatureEncoder(Wav2Vec2FeatureEncoder):     pass   class Wav2Vec...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerFeatureProjection`

Occurrences: 3

Context: ...Encoder(Wav2Vec2FeatureEncoder):     pass   class Wav2Vec2ConformerFeatureProjection(Wav2Vec2FeatureProjection):     pass   class Wav2...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerFeedForward`

Occurrences: 3

Context: ...tion(Wav2Vec2FeatureProjection):     pass   class Wav2Vec2ConformerFeedForward(Wav2Vec2FeedForward):     pass   class Wav2Vec2Co...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForAudioFrameClassification`

Occurrences: 2

Context: ...config):         super().__init__(config)   class Wav2Vec2ConformerForAudioFrameClassification(Wav2Vec2ForAudioFrameClassification):     def __i...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForCTC`

Occurrences: 2

Context: ...Config):         super().__init__(config)   class Wav2Vec2ConformerForCTC(Wav2Vec2ForCTC):     def __init__(self, config, t...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForPreTraining`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`Wav2Vec2ConformerForPreTraining`], with potential hidden states and attentions.  ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForPreTrainingOutput`

Occurrences: 1

Context: ...ial hidden states and attentions.     """ ) class Wav2Vec2ConformerForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForSequenceClassification`

Occurrences: 2

Context: ...Error("Not needed for Wav2Vec2Conformer")   class Wav2Vec2ConformerForSequenceClassification(Wav2Vec2ForSequenceClassification):     def __ini...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForXVector`

Occurrences: 2

Context: ...config):         super().__init__(config)   class Wav2Vec2ConformerForXVector(Wav2Vec2ForXVector):     def __init__(self, confi...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerGumbelVectorQuantizer`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class Wav2Vec2ConformerGumbelVectorQuantizer(Wav2Vec2GumbelVectorQuantizer):     pass   class ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerModel`

Occurrences: 2

Context: ...BaseModelOutput = Wav2Vec2BaseModelOutput   class Wav2Vec2ConformerModel(Wav2Vec2ConformerPreTrainedModel, Wav2Vec2Model):...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerPositionalConvEmbedding`

Occurrences: 3

Context: ..._loss: Optional[torch.FloatTensor] = None   class Wav2Vec2ConformerPositionalConvEmbedding(Wav2Vec2PositionalConvEmbedding):     pass   clas...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerPreTrainedModel`

Occurrences: 4

Context: ...c2AdapterLayer):     pass   @auto_docstring class Wav2Vec2ConformerPreTrainedModel(PreTrainedModel):     config: Wav2Vec2ConformerCo...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerRelPositionalEmbedding`

Occurrences: 2

Context: ...n self.cached_rotary_positional_embedding   class Wav2Vec2ConformerRelPositionalEmbedding(nn.Module):     """Relative positional encoding m...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerRotaryPositionalEmbedding`

Occurrences: 2

Context: ...av2Vec2PositionalConvEmbedding):     pass   class Wav2Vec2ConformerRotaryPositionalEmbedding(nn.Module):     """Rotary positional embedding   ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerSelfAttention`

Occurrences: 4

Context: ...nspose(1, 2)         return hidden_states   class Wav2Vec2ConformerSelfAttention(nn.Module):     """Construct an Wav2Vec2Conformer...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...huggingface.co/papers/2104.09864     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `_apply_relative_embeddings`

Occurrences: 2

Context: ...ce.co/papers/1901.02860             scores = self._apply_relative_embeddings(                 query=query, key=key, relative_p...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `_apply_rotary_embedding`

Occurrences: 2

Context: ...            )             query_key_states = self._apply_rotary_embedding(query_key_states, relative_position_embeddings)  ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `_conv_out_length`

Occurrences: 3

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 1

Context: ...er_stride)          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `adapter_stride`

Occurrences: 1

Context: ... = _conv_out_length(input_lengths, 1, self.config.adapter_stride)          return input_lengths      def _get_feat...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `add_adapter`

Occurrences: 10

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...size)          self.dropout = nn.Dropout(p=config.attention_dropout)          if self.position_embeddings_type == "re...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 35

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         relative_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `attn_weigts`

Occurrences: 2

Context: ..._layer_norm(hidden_states)         hidden_states, attn_weigts = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from ..wav2vec2.modeling_wav2vec2 import...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...edModel):     config: Wav2Vec2ConformerConfig     base_model_prefix = "wav2vec2_conformer"     main_input_name = "inp...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...e,             bias=False,         )         self.batch_norm = nn.BatchNorm1d(config.hidden_size)         self...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ... projected_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`): ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `cached_rotary_positional_embedding`

Occurrences: 5

Context: ...  self.cached_sequence_length = None         self.cached_rotary_positional_embedding = None      def forward(self, hidden_states):    ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `cached_sequence_length`

Occurrences: 3

Context: ...egister_buffer("inv_freq", inv_freq)         self.cached_sequence_length = None         self.cached_rotary_positional_embe...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `codevector_perplexity`

Occurrences: 2

Context: ...         target vectors for contrastive loss.     codevector_perplexity (`torch.FloatTensor` of shape `(1,)`):         Th...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `conformer_conv_dropout`

Occurrences: 1

Context: ...       )         self.dropout = nn.Dropout(config.conformer_conv_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `contrastive_loss`

Occurrences: 2

Context: ...sed to measure the diversity of the codebook.     contrastive_loss (*optional*, returned when `sample_negative_indic...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 4

Context: ...g):         super().__init__()         if (config.conv_depthwise_kernel_size - 1) % 2 == 1:             raise ValueError("`con...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...       for kernel_size, stride in zip(self.config.conv_kernel, self.config.conv_stride):             input_leng...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `conv_module`

Occurrences: 2

Context: ...ig)          # Conformer Convolution         self.conv_module = Wav2Vec2ConformerConvolutionModule(config)     ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...tride in zip(self.config.conv_kernel, self.config.conv_stride):             input_lengths = _conv_out_length(in...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `cos_embeddings`

Occurrences: 2

Context: ...ings = torch.cat((freqs, freqs), dim=-1)          cos_embeddings = embeddings.cos()[:, None, None, :]         sin_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...RT_POSITION = 2   @dataclass @auto_docstring(     custom_intro="""     Output type of [`Wav2Vec2ConformerForPreT...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...ax_len = config.max_source_positions         self.d_model = config.hidden_size         self.pe = None      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...  )         self.glu = nn.GLU(dim=1)         self.depthwise_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `div_term`

Occurrences: 5

Context: ..., dtype=torch.int64).float().unsqueeze(1)         div_term = torch.exp(             torch.arange(0, self.d_m...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `diversity_loss`

Occurrences: 2

Context: ...r](https://huggingface.co/papers/2006.11477).     diversity_loss (*optional*, returned when `sample_negative_indic...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...self, config):         super().__init__()         embed_dim = config.hidden_size         dropout = config.att...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `embed_positions`

Occurrences: 5

Context: ...n_embeddings_type == "relative":             self.embed_positions = Wav2Vec2ConformerRelPositionalEmbedding(config)...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ....size(1) // 2 - hidden_states.size(1) + 1         end_idx = self.pe.size(1) // 2 + hidden_states.size(1)   ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `expand_attention_mask`

Occurrences: 2

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `extend_pe`

Occurrences: 3

Context: ...g.hidden_size         self.pe = None         self.extend_pe(torch.tensor(0.0).expand(1, self.max_len))      d...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...config)         self.config = config         self.feature_extractor = Wav2Vec2ConformerFeatureEncoder(config)        ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ...2Vec2ConformerFeatureEncoder(config)         self.feature_projection = Wav2Vec2ConformerFeatureProjection(config)     ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...Wav2Vec2ConformerFeedForward(config)         self.final_layer_norm = nn.LayerNorm(embed_dim)      def forward(      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `forward`

Occurrences: 8

Context: ...ached_rotary_positional_embedding = None      def forward(self, hidden_states):         sequence_length = h...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...rror("Not needed for Wav2Vec2Conformer")      def freeze_base_model(self):         raise AttributeError("Not needed f...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `from`

Occurrences: 14

Context: ...import math from dataclasses import dataclass from typing import O...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import Wav2Vec2ConformerConfig   logger = logging.get_logger(__name__)  _HIDDEN_STATES_START_POSITION = 2   @d...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `head_size`

Occurrences: 14

Context: ...config):         super().__init__()          self.head_size = config.hidden_size // config.num_attention_head...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...den_size)         self.activation = ACT2FN[config.hidden_act]         self.pointwise_conv2 = nn.Conv1d(       ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout)         self.layers = nn.ModuleList([Wav2Vec2Con...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...:         super().__init__()         dim = config.hidden_size // config.num_attention_heads         base = conf...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `hidden_states`

Occurrences: 106

Context: ...erplexity: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `https`

Occurrences: 12

Context: ...s (L_d) as stated in the [official         paper](https://huggingface.co/papers/2006.11477).     projecte...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `input_len`

Occurrences: 1

Context: ... parts             # the length of self.pe is 2 * input_len - 1             if self.pe.size(1) >= x.size(1) *...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...ne else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `input_lengths`

Occurrences: 6

Context: ...f _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optio...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...nformer"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...fix = "wav2vec2_conformer"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ...     base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2, dtype=t...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `kernel_size`

Occurrences: 8

Context: ...,             2 * config.hidden_size,             kernel_size=1,             stride=1,             padding=0,  ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...be a odd number for 'SAME' padding")         self.layer_norm = nn.LayerNorm(config.hidden_size)         self.p...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_k = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_out = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `linear_pos`

Occurrences: 2

Context: ...ormation for positional encoding             self.linear_pos = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ...e = config.position_embeddings_type          self.linear_q = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_v = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...     base_model_prefix = "wav2vec2_conformer"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `math`

Occurrences: 7

Context: ...import math from dataclasses import dataclass from typing imp...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `max_len`

Occurrences: 2

Context: ... config):         super().__init__()         self.max_len = config.max_source_positions         self.d_mode...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ... super().__init__()         self.max_len = config.max_source_positions         self.d_model = config.hidden_size        ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, Wav2Vec2BaseModelOutput f...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... BaseModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `num_adapter_layers`

Occurrences: 1

Context: ...d_adapter:             for _ in range(self.config.num_adapter_layers):                 input_lengths = _conv_out_lengt...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...it__()         dim = config.hidden_size // config.num_attention_heads         base = config.rotary_embedding_base      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...n_size // config.num_attention_heads         self.num_heads = config.num_attention_heads         self.positio...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...nformerEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...mbeddings: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `pe_negative`

Occurrences: 6

Context: ...ve = torch.zeros(x.size(1), self.d_model)         pe_negative = torch.zeros(x.size(1), self.d_model)         po...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `pe_positive`

Occurrences: 6

Context: ...ative relative positions otherwise (i<j).         pe_positive = torch.zeros(x.size(1), self.d_model)         pe...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `pos_bias_u`

Occurrences: 4

Context: ...co/papers/1901.02860 Section 3.3             self.pos_bias_u = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `pos_bias_v`

Occurrences: 4

Context: ...self.num_heads, self.head_size))             self.pos_bias_v = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...        self.embed_positions = None          self.pos_conv_embed = Wav2Vec2ConformerPositionalConvEmbedding(config...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `position_embeddings_type`

Occurrences: 9

Context: ...m_heads = config.num_attention_heads         self.position_embeddings_type = config.position_embeddings_type          self.l...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()   class Wav2Vec2ConformerForPreTraining(Wav2Vec...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `proj_codevector_dim`

Occurrences: 4

Context: ...r` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-states of the model projected ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `proj_relative_position_embeddings`

Occurrences: 8

Context: ...       # => (batch, head, 2*time1-1, d_k)         proj_relative_position_embeddings = self.linear_pos(relative_position_embeddings)  ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `project_hid`

Occurrences: 1

Context: ...2Vec2ConformerForPreTraining):             module.project_hid.reset_parameters()             module.project_q.r...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `project_q`

Occurrences: 1

Context: ...project_hid.reset_parameters()             module.project_q.reset_parameters()         # gumbel softmax requi...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `projected_quantized_states`

Occurrences: 2

Context: ...he masked         projected quantized states.     projected_quantized_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `projected_states`

Occurrences: 2

Context: ...r](https://huggingface.co/papers/2006.11477).     projected_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `q_with_bias_u`

Occurrences: 2

Context: ..._k)         query = query.transpose(1, 2)         q_with_bias_u = (query + self.pos_bias_u).transpose(1, 2)      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `q_with_bias_v`

Occurrences: 2

Context: ...(query + self.pos_bias_u).transpose(1, 2)         q_with_bias_v = (query + self.pos_bias_v).transpose(1, 2)      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `query_key_states`

Occurrences: 6

Context: ...e query/key states can be != value states         query_key_states = hidden_states         value_states = hidden_sta...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ..., dtype=torch.int64).float() / dim))         self.register_buffer("inv_freq", inv_freq)         self.cached_sequenc...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `relative_position_embeddings`

Occurrences: 24

Context: ...f.pe.size(1) // 2 + hidden_states.size(1)         relative_position_embeddings = self.pe[:, start_idx:end_idx]          return r...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `reset_parameters`

Occurrences: 2

Context: ...erForPreTraining):             module.project_hid.reset_parameters()             module.project_q.reset_parameters()...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `rotary_embedding_base`

Occurrences: 1

Context: ... config.num_attention_heads         base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `rotated_states`

Occurrences: 2

Context: ...hidden_states[..., self.head_size // 2 :]         rotated_states = torch.cat((-rotated_states_end, rotated_states_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `rotated_states_begin`

Occurrences: 3

Context: ...en_states = hidden_states.transpose(0, 1)         rotated_states_begin = hidden_states[..., : self.head_size // 2]      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `rotated_states_end`

Occurrences: 2

Context: ...hidden_states[..., : self.head_size // 2]         rotated_states_end = hidden_states[..., self.head_size // 2 :]      ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `sample_negative_indices`

Occurrences: 3

Context: ...t):     r"""     loss (*optional*, returned when `sample_negative_indices` are passed, `torch.FloatTensor` of shape `(1,)`)...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `scores_ac`

Occurrences: 2

Context: ...         # => (batch, head, time1, time2)         scores_ac = torch.matmul(q_with_bias_u, key.transpose(-2, -...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `scores_bd`

Occurrences: 14

Context: ...     # => (batch, head, time1, 2*time1-1)         scores_bd = torch.matmul(q_with_bias_v, proj_relative_posit...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `scores_bd_padded`

Occurrences: 4

Context: ...=scores_bd.device, dtype=scores_bd.dtype)         scores_bd_padded = torch.cat([zero_pad, scores_bd], dim=-1)       ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `scores_bd_padded_shape`

Occurrences: 2

Context: ... torch.cat([zero_pad, scores_bd], dim=-1)         scores_bd_padded_shape = scores_bd.size()[:2] + (scores_bd.shape[3] + 1,...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...f_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wav2Vec2ConformerSelfAttention(config)         ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `self_attn_dropout`

Occurrences: 2

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wa...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...rd(config)          # Self-Attention         self.self_attn_layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-st...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `sin_embeddings`

Occurrences: 2

Context: ...ings = embeddings.cos()[:, None, None, :]         sin_embeddings = embeddings.sin()[:, None, None, :]         # Co...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...r):         self.extend_pe(hidden_states)         start_idx = self.pe.size(1) // 2 - hidden_states.size(1) + ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...     relative_position_embeddings = None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `target_lang`

Occurrences: 2

Context: ...C(Wav2Vec2ForCTC):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...    """         super().__init__(config)      def tie_weights(self):         raise AttributeError("Not needed f...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `time_stamps`

Occurrences: 2

Context: ...ted in the dtype of the inv_freq constant         time_stamps = torch.arange(sequence_length).type_as(self.inv_...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `torch`

Occurrences: 66

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...      time_stamps = torch.arange(sequence_length).type_as(self.inv_freq)         freqs = torch.einsum("i,j-...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `value_states`

Occurrences: 3

Context: ...         query_key_states = hidden_states         value_states = hidden_states          if self.position_embeddi...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `view_as`

Occurrences: 1

Context: ...e)         scores_bd = scores_bd_padded[:, :, 1:].view_as(scores_bd)         scores_bd = scores_bd[:, :, :,...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `weight_proj`

Occurrences: 2

Context: ...VectorQuantizer):             init.normal_(module.weight_proj.weight, mean=0.0, std=1)             init.zeros_(...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...sattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.pos_bias_u)             if hasattr(module,...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

### `zero_pad`

Occurrences: 2

Context: ...         # 5. shift matrix b and matrix d         zero_pad = torch.zeros((*scores_bd.size()[:3], 1), device=...

[View in documentation](modular_wav2vec2_conformer.py_docs.md)

