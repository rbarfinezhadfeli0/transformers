# Keywords: modular_data2vec_audio.py

**File**: `src/transformers/models/data2vec/modular_data2vec_audio.py`
**Keywords extracted**: 89

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `AttributeError`

Occurrences: 5

Context: ... b=k)      def _get_adapters(self):         raise AttributeError("Not needed for Data2VecAudio")      def init_ada...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioAdapter`

Occurrences: 2

Context: ...ecAudioEncoder(Wav2Vec2Encoder):     pass   class Data2VecAudioAdapter(Wav2Vec2Adapter):     pass   class Data2VecAudioP...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioConfig`

Occurrences: 3

Context: ...ayer, ) from .configuration_data2vec_audio import Data2VecAudioConfig   class Data2VecAudioConvLayer(GradientCheckpoint...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioConvLayer`

Occurrences: 2

Context: ...data2vec_audio import Data2VecAudioConfig   class Data2VecAudioConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioEncoder`

Occurrences: 2

Context: ...tion(Wav2Vec2FeatureProjection):     pass   class Data2VecAudioEncoder(Wav2Vec2Encoder):     pass   class Data2VecAudioA...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioFeatureEncoder`

Occurrences: 2

Context: ...nspose(1, 2)         return hidden_states   class Data2VecAudioFeatureEncoder(Wav2Vec2FeatureEncoder):     def __init__(self, c...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioFeatureProjection`

Occurrences: 3

Context: ... False         self._requires_grad = True   class Data2VecAudioFeatureProjection(Wav2Vec2FeatureProjection):     pass   class Data...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioForAudioFrameClassification`

Occurrences: 2

Context: ...2Vec2ForSequenceClassification):     pass   class Data2VecAudioForAudioFrameClassification(Wav2Vec2ForAudioFrameClassification):     pass   ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioForCTC`

Occurrences: 3

Context: ...   return super().forward(**super_kwargs)   class Data2VecAudioForCTC(Data2VecAudioPreTrainedModel, Wav2Vec2ForCTC):   ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioForSequenceClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class Data2VecAudioForSequenceClassification(Wav2Vec2ForSequenceClassification):     pass   cl...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioForXVector`

Occurrences: 2

Context: ...ec2ForAudioFrameClassification):     pass   class Data2VecAudioForXVector(Wav2Vec2ForXVector):     pass   __all__ = [     "...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioModel`

Occurrences: 3

Context: ...BaseModelOutput = Wav2Vec2BaseModelOutput   class Data2VecAudioModel(Data2VecAudioPreTrainedModel, Wav2Vec2Model):    ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioPadLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Data2VecAudioPadLayer(Wav2Vec2SamePadLayer):     pass   class Data2VecA...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioPositionalConvEmbedding`

Occurrences: 1

Context: ...dden_states)         return hidden_states   class Data2VecAudioPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioPositionalConvLayer`

Occurrences: 3

Context: ...oPadLayer(Wav2Vec2SamePadLayer):     pass   class Data2VecAudioPositionalConvLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Data2VecAudioPreTrainedModel`

Occurrences: 6

Context: ...ecAudioAdapter(Wav2Vec2Adapter):     pass   class Data2VecAudioPreTrainedModel(PreTrainedModel, Wav2Vec2PreTrainedModel):     co...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import Wav2Vec2BaseModel...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             if module.bias is not None:       ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)      ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...      super().__init__()         self.layers = nn.ModuleList(             [Data2VecAudioPositionalConvLayer(co...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ..wav2vec2.modeling_wav2vec2 import (     Wa...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Data2VecText model."""  import math  import torch...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  if config.vocab_size is None:             raise ValueError(                 f"You are trying to instantiate ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `Wav2Vec2BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import Wav2Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...dioConvLayer(GradientCheckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `_get_adapters`

Occurrences: 1

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_adapters(self):         raise AttributeError("Not needed f...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `add_adapter`

Occurrences: 3

Context: ....adapter = Data2VecAudioAdapter(config) if config.add_adapter else None          # Initialize weights and apply...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rainedModel):     config: Data2VecAudioConfig     base_model_prefix = "data2vec_audio"     main_input_name = "input_v...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `conv_bias`

Occurrences: 1

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `conv_dim`

Occurrences: 2

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `conv_layers`

Occurrences: 1

Context: ...g):         nn.Module.__init__(self)         self.conv_layers = nn.ModuleList(             [Data2VecAudioConvLa...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `conv_pos_kernel_size`

Occurrences: 3

Context: ...onfig.hidden_size,             kernel_size=config.conv_pos_kernel_size,             padding=config.conv_pos_kernel_size ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `feat_extract_activation`

Occurrences: 2

Context: ...ine=True)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...config)         self.config = config         self.feature_extractor = Data2VecAudioFeatureEncoder(config)         sel...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ... Data2VecAudioFeatureEncoder(config)         self.feature_projection = Data2VecAudioFeatureProjection(config)         ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)          if config.vocab_size is None:          ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `forward`

Occurrences: 7

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...inal processing         self.post_init()      def freeze_base_model(self):         raise AttributeError("Not needed f...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ntiate the model as follows: `Data2VecAudioForCTC.from_pretrained(..., vocab_size=vocab_size)`. "                 "...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ....num_feat_extract_layers)]         )         self.gradient_checkpointing = False         self._requires_grad = True   clas...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `hidden_states`

Occurrences: 34

Context: ...g.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = self.conv(hidden_states...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...            k = math.sqrt(module.groups / (module.in_channels * module.kernel_size[0]))                 init.un...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `in_conv_dim`

Occurrences: 2

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `init_adapter_layers`

Occurrences: 1

Context: ...uteError("Not needed for Data2VecAudio")      def init_adapter_layers(self):         raise AttributeError("Not needed f...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_data2vec_audio.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...c_audio"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `input_values`

Occurrences: 1

Context: ..._prefix = "data2vec_audio"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...v_dim,             self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `layer_id`

Occurrences: 7

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...uteError("Not needed for Data2VecAudio")      def load_adapter(self):         raise AttributeError("Not needed f...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig     base_model_prefix = "data2vec_audio"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `math`

Occurrences: 3

Context: ...icense. """PyTorch Data2VecText model."""  import math  import torch from torch import nn  from ... impo...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import Wav2Vec2BaseModelOutput from ...modeling_u...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import Wav2Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ..wav2vec2.modeling_w...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...v_pos_kernel_size // 2,             groups=config.num_conv_pos_embedding_groups,         )          self.padding = Data2VecAudioP...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 1

Context: ...PositionalConvLayer(config) for _ in range(config.num_conv_pos_embeddings)]         )      def forward(self, hidden_states)...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 1

Context: ...nvLayer(config, layer_id=i) for i in range(config.num_feat_extract_layers)]         )         self.gradient_checkpointing =...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `out_conv_dim`

Occurrences: 3

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `output_hidden_size`

Occurrences: 3

Context: ...our model's configuration."             )         output_hidden_size = (             config.output_hidden_size if hasa...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `super_kwargs`

Occurrences: 4

Context: ...tor._freeze_parameters()      def forward(self, **super_kwargs):         return super().forward(**super_kwargs) ...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...uteError("Not needed for Data2VecAudio")      def tie_weights(self):         raise AttributeError("Not needed f...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `torch`

Occurrences: 4

Context: ...Torch Data2VecText model."""  import math  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_data2vec_audio.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ....Dropout(config.final_dropout)          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modular_data2vec_audio.py_docs.md)

