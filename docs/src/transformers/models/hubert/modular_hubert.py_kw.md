# Keywords: modular_hubert.py

**File**: `src/transformers/models/hubert/modular_hubert.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modular_hubert.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...  def freeze_feature_encoder(self):         raise AttributeError("Not needed for Hubert")      def forward(       ...

[View in documentation](modular_hubert.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, HubertModel         >>> from datasets import loa...

[View in documentation](modular_hubert.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...eed_zero3_enabled from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_hubert.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_hubert.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...= None,         mask_time_indices: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modular_hubert.py_docs.md)

### `GatheredParameters`

Occurrences: 3

Context: ...rt deepspeed                  with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modular_hubert.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm, nn.BatchNorm1d)):             init.zeros_(module...

[View in documentation](modular_hubert.py_docs.md)

### `HubertConfig`

Occurrences: 3

Context: ...SamePadLayer, ) from .configuration_hubert import HubertConfig   _HIDDEN_STATES_START_POSITION = 1   class Huber...

[View in documentation](modular_hubert.py_docs.md)

### `HubertEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class HubertEncoder(Wav2Vec2Encoder):     pass   class HubertEncoderS...

[View in documentation](modular_hubert.py_docs.md)

### `HubertEncoderStableLayerNorm`

Occurrences: 2

Context: ... HubertEncoder(Wav2Vec2Encoder):     pass   class HubertEncoderStableLayerNorm(Wav2Vec2EncoderStableLayerNorm):     pass   @auto...

[View in documentation](modular_hubert.py_docs.md)

### `HubertFeatureEncoder`

Occurrences: 2

Context: ...ePadLayer(Wav2Vec2SamePadLayer):     pass   class HubertFeatureEncoder(Wav2Vec2FeatureEncoder):     pass   class HubertF...

[View in documentation](modular_hubert.py_docs.md)

### `HubertFeatureProjection`

Occurrences: 2

Context: ...Encoder(Wav2Vec2FeatureEncoder):     pass   class HubertFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_hubert.py_docs.md)

### `HubertForCTC`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class HubertForCTC(Wav2Vec2ForCTC):     pass   class HubertForSequen...

[View in documentation](modular_hubert.py_docs.md)

### `HubertForSequenceClassification`

Occurrences: 3

Context: ...asked_spec_embed)         elif isinstance(module, HubertForSequenceClassification):             if hasattr(module, "layer_weights")...

[View in documentation](modular_hubert.py_docs.md)

### `HubertModel`

Occurrences: 5

Context: ...ros_(module.bias)         elif isinstance(module, HubertModel):             if hasattr(module, "masked_spec_emb...

[View in documentation](modular_hubert.py_docs.md)

### `HubertPositionalConvEmbedding`

Occurrences: 1

Context: ...onfig   _HIDDEN_STATES_START_POSITION = 1   class HubertPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_hubert.py_docs.md)

### `HubertPreTrainedModel`

Occurrences: 3

Context: ...tableLayerNorm):     pass   @auto_docstring class HubertPreTrainedModel(PreTrainedModel):     config: HubertConfig     ba...

[View in documentation](modular_hubert.py_docs.md)

### `HubertSamePadLayer`

Occurrences: 2

Context: ...nv, name="weight", dim=2)          self.padding = HubertSamePadLayer(config.num_conv_pos_embeddings)         self.acti...

[View in documentation](modular_hubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_hubert.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...proj_layer_norm:             self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)  ...

[View in documentation](modular_hubert.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...t_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """         Computes the output l...

[View in documentation](modular_hubert.py_docs.md)

### `Optional`

Occurrences: 7

Context: .... """PyTorch Hubert model."""  from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_hubert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring from ..wav2ve...

[View in documentation](modular_hubert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Hubert model."""  from typing import Optional, Un...

[View in documentation](modular_hubert.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...HubertPositionalConvEmbedding(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_hubert.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modular_hubert.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...0 / (self.config.num_hidden_layers + 1))      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modular_hubert.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...e, stride)          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask:...

[View in documentation](modular_hubert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_hubert.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ..._attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         output_lengths = self...

[View in documentation](modular_hubert.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import auto_docstring from ..wav2vec2.modeling_wav2vec2 import (     Wa...

[View in documentation](modular_hubert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: HubertConfig     base_model_prefix = "hubert"     main_input_name = "input_values"  ...

[View in documentation](modular_hubert.py_docs.md)

### `batch_norm`

Occurrences: 4

Context: ...onv_pos_embedding_groups,         )          self.batch_norm = None         if config.conv_pos_batch_norm:    ...

[View in documentation](modular_hubert.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...hs(attention_mask.sum(-1)).to(torch.long)         batch_size = attention_mask.shape[0]          attention_mask...

[View in documentation](modular_hubert.py_docs.md)

### `configuration_hubert`

Occurrences: 1

Context: ... Wav2Vec2Model,     Wav2Vec2SamePadLayer, ) from .configuration_hubert import HubertConfig   _HIDDEN_STATES_START_POSITI...

[View in documentation](modular_hubert.py_docs.md)

### `conv_dim`

Occurrences: 2

Context: ...            self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.proj...

[View in documentation](modular_hubert.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...       for kernel_size, stride in zip(self.config.conv_kernel, self.config.conv_stride):             input_leng...

[View in documentation](modular_hubert.py_docs.md)

### `conv_pos_batch_norm`

Occurrences: 1

Context: ...         self.batch_norm = None         if config.conv_pos_batch_norm:             self.batch_norm = nn.BatchNorm1d(con...

[View in documentation](modular_hubert.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...tride in zip(self.config.conv_kernel, self.config.conv_stride):             input_lengths = _conv_out_length(in...

[View in documentation](modular_hubert.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...mport AutoProcessor, HubertModel         >>> from datasets import load_dataset          >>> processor = Auto...

[View in documentation](modular_hubert.py_docs.md)

### `deepspeed`

Occurrences: 8

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...modelin...

[View in documentation](modular_hubert.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 1

Context: ...onfig.hidden_size).uniform_())          if config.do_stable_layer_norm:             self.encoder = HubertEncoderStableLa...

[View in documentation](modular_hubert.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...es, mask_time_indices=mask_time_indices)          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modular_hubert.py_docs.md)

### `extract_features`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modular_hubert.py_docs.md)

### `feat_extract_activation`

Occurrences: 1

Context: ...beddings)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modular_hubert.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modular_hubert.py_docs.md)

### `feat_proj_layer_norm`

Occurrences: 4

Context: ... config):         super().__init__()         self.feat_proj_layer_norm = config.feat_proj_layer_norm         if self.fea...

[View in documentation](modular_hubert.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...config)         self.config = config         self.feature_extractor = HubertFeatureEncoder(config)         self.featu...

[View in documentation](modular_hubert.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...actor = HubertFeatureEncoder(config)         self.feature_projection = HubertFeatureProjection(config)          if con...

[View in documentation](modular_hubert.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modular_hubert.py_docs.md)

### `forward`

Occurrences: 3

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = hid...

[View in documentation](modular_hubert.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...lf.post_init()          del self.adapter      def freeze_feature_encoder(self):         raise AttributeError("Not needed f...

[View in documentation](modular_hubert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ad_dataset          >>> processor = AutoProcessor.from_pretrained("facebook/hubert-large-ls960-ft")         >>> mod...

[View in documentation](modular_hubert.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modular_hubert.py_docs.md)

### `hidden_states`

Occurrences: 32

Context: ...g.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = hidden_states.transpose...

[View in documentation](modular_hubert.py_docs.md)

### `https`

Occurrences: 1

Context: ...er output length formula taken             # from https://pytorch.org/docs/stable/generated/torch.nn.Conv...

[View in documentation](modular_hubert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_hubert.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modular_hubert.py_docs.md)

### `input_length`

Occurrences: 2

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modular_hubert.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """      ...

[View in documentation](modular_hubert.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."hubert"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_hubert.py_docs.md)

### `input_values`

Occurrences: 6

Context: ...se_model_prefix = "hubert"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_hubert.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modular_hubert.py_docs.md)

### `kaiming_normal_`

Occurrences: 3

Context: ...], modifier_rank=0):                         init.kaiming_normal_(module.weight)                 else:             ...

[View in documentation](modular_hubert.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...size,             config.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             paddi...

[View in documentation](modular_hubert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...1         >>> hidden_states = model(input_values).last_hidden_state         ```"""         output_attentions = output...

[View in documentation](modular_hubert.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...   if self.feat_proj_layer_norm:             self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.la...

[View in documentation](modular_hubert.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modular_hubert.py_docs.md)

### `layer_weights`

Occurrences: 2

Context: ...eClassification):             if hasattr(module, "layer_weights"):                 init.constant_(module.layer_we...

[View in documentation](modular_hubert.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> ds = d...

[View in documentation](modular_hubert.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...sor, HubertModel         >>> from datasets import load_dataset          >>> processor = AutoProcessor.from_pretr...

[View in documentation](modular_hubert.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...HubertConfig     base_model_prefix = "hubert"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_hubert.py_docs.md)

### `map_to_array`

Occurrences: 2

Context: ...acebook/hubert-large-ls960-ft")           >>> def map_to_array(example):         ...     example["speech"] = exa...

[View in documentation](modular_hubert.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modular_hubert.py_docs.md)

### `mask_time_indices`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         mask_time_indices: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modular_hubert.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...ubertFeatureProjection(config)          if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modular_hubert.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ...le, HubertModel):             if hasattr(module, "masked_spec_embed"):                 init.uniform_(module.masked_sp...

[View in documentation](modular_hubert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...epspeed import is_deepspeed_zero3_enabled from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modular_hubert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modular_hubert.py_docs.md)

### `modifier_rank`

Occurrences: 3

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                     self.conv = weight_norm(s...

[View in documentation](modular_hubert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_hubert.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          self.batch_norm = None       ...

[View in documentation](modular_hubert.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 3

Context: ...onfig.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             padding=config.num_conv_pos_embeddin...

[View in documentation](modular_hubert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...onstant_(module.layer_weights, 1.0 / (self.config.num_hidden_layers + 1))      def _get_feat_extract_output_lengths(s...

[View in documentation](modular_hubert.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...ices: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_hubert.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_hubert.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...: int, attention_mask: torch.LongTensor):         output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modular_hubert.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()          del self.adapter      def freeze_featu...

[View in documentation](modular_hubert.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.          Example:          ```python     ...

[View in documentation](modular_hubert.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...self.conv.weight_v                 deepspeed.zero.register_external_parameter(self, weight_v)                 deepspeed.zero.re...

[View in documentation](modular_hubert.py_docs.md)

### `return_dict`

Occurrences: 7

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modular_hubert.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    >>> input_values = processor(ds["speech"][0], return_tensors="pt").input_values  # Batch size 1         >>> hi...

[View in documentation](modular_hubert.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modular_hubert.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...ndices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optional*):             Indices to mask extra...

[View in documentation](modular_hubert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_hubert.py_docs.md)

### `torch`

Occurrences: 15

Context: ...l."""  from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_hubert.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_hubert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoProcessor, HubertModel         >>> fro...

[View in documentation](modular_hubert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...er the License. """PyTorch Hubert model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_hubert.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modular_hubert.py_docs.md)

### `weight_g`

Occurrences: 6

Context: ...lf.conv, "parametrizations"):                     weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modular_hubert.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ...m1d(config.hidden_size)         else:             weight_norm = nn.utils.weight_norm             if hasattr(nn....

[View in documentation](modular_hubert.py_docs.md)

### `weight_v`

Occurrences: 6

Context: ...metrizations.weight.original0                     weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modular_hubert.py_docs.md)

