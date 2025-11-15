# Keywords: modeling_nat.py

**File**: `src/transformers/models/deprecated/nat/modeling_nat.py`
**Keywords extracted**: 178

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...from torch import nn  from ....activations import ACT2FN from ....modeling_outputs import BackboneOutput f...

[View in documentation](modeling_nat.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_nat.py_docs.md)

### `AutoImageProcessor`

Occurrences: 3

Context: ...ixel values. Pixel values can be obtained using [`AutoImageProcessor`]. See [`ViTImageProcessor.__call__`]            ...

[View in documentation](modeling_nat.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ..._backends, ) from ....utils.backbone_utils import BackboneMixin from .configuration_nat import NatConfig   if is_...

[View in documentation](modeling_nat.py_docs.md)

### `BackboneOutput`

Occurrences: 4

Context: ...ns import ACT2FN from ....modeling_outputs import BackboneOutput from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_nat.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_nat.py_docs.md)

### `FloatTensor`

Occurrences: 42

Context: ...ons.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_nat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SHI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_nat.py_docs.md)

### `Image`

Occurrences: 3

Context: ...k-224" _EXPECTED_OUTPUT_SHAPE = [1, 7, 7, 512]  # Image classification docstring _IMAGE_CLASS_CHECKPOINT ...

[View in documentation](modeling_nat.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.     """,     NAT_START_DOCSTRING, ) class NatFor...

[View in documentation](modeling_nat.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...atPatchEmbeddings(config)          self.norm = nn.LayerNorm(config.embed_dim)         self.dropout = nn.Dropo...

[View in documentation](modeling_nat.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_nat.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.",     NAT_START_DOCSTRING, ) class NatBackbone(N...

[View in documentation](modeling_nat.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...mport PreTrainedModel from ....utils import (     ModelOutput,     OptionalDependencyNotAvailable,     add_code...

[View in documentation](modeling_nat.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...m_channels)         self.hidden_states_norms = nn.ModuleDict(hidden_states_norms)          # Initialize weight...

[View in documentation](modeling_nat.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...g         self.dim = dim         self.layers = nn.ModuleList(             [                 NatLayer(         ...

[View in documentation](modeling_nat.py_docs.md)

### `NatBackbone`

Occurrences: 2

Context: ...nd MaskFormer.",     NAT_START_DOCSTRING, ) class NatBackbone(NatPreTrainedModel, BackboneMixin):     def __ini...

[View in documentation](modeling_nat.py_docs.md)

### `NatConfig`

Occurrences: 4

Context: ...port BackboneMixin from .configuration_nat import NatConfig   if is_natten_available():     from natten.funct...

[View in documentation](modeling_nat.py_docs.md)

### `NatDownsampler`

Occurrences: 2

Context: ...te(0, 2, 3, 1)          return embeddings   class NatDownsampler(nn.Module):     """     Convolutional Downsamplin...

[View in documentation](modeling_nat.py_docs.md)

### `NatDropPath`

Occurrences: 3

Context: ...S_EXPECTED_OUTPUT = "tiger cat"   # drop_path and NatDropPath are from the timm library.   @dataclass class Nat...

[View in documentation](modeling_nat.py_docs.md)

### `NatEmbeddings`

Occurrences: 3

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class NatEmbeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_nat.py_docs.md)

### `NatEncoder`

Occurrences: 3

Context: ..._outputs[1:]         return stage_outputs   class NatEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nat.py_docs.md)

### `NatEncoderOutput`

Occurrences: 3

Context: ...ath are from the timm library.   @dataclass class NatEncoderOutput(ModelOutput):     """     Nat encoder's outputs, ...

[View in documentation](modeling_nat.py_docs.md)

### `NatForImageClassification`

Occurrences: 2

Context: ...ageNet.     """,     NAT_START_DOCSTRING, ) class NatForImageClassification(NatPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_nat.py_docs.md)

### `NatImageClassifierOutput`

Occurrences: 4

Context: ...orch.FloatTensor, ...]] = None   @dataclass class NatImageClassifierOutput(ModelOutput):     """     Nat outputs for image c...

[View in documentation](modeling_nat.py_docs.md)

### `NatIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class NatIntermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_nat.py_docs.md)

### `NatLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class NatLayer(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_nat.py_docs.md)

### `NatModel`

Occurrences: 3

Context: ...c head on top.",     NAT_START_DOCSTRING, ) class NatModel(NatPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_nat.py_docs.md)

### `NatModelOutput`

Occurrences: 4

Context: ...orch.FloatTensor, ...]] = None   @dataclass class NatModelOutput(ModelOutput):     """     Nat model's outputs tha...

[View in documentation](modeling_nat.py_docs.md)

### `NatOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class NatOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_nat.py_docs.md)

### `NatPatchEmbeddings`

Occurrences: 2

Context: ...per().__init__()          self.patch_embeddings = NatPatchEmbeddings(config)          self.norm = nn.LayerNorm(config....

[View in documentation](modeling_nat.py_docs.md)

### `NatPreTrainedModel`

Occurrences: 5

Context: ...tes=all_reshaped_hidden_states,         )   class NatPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_nat.py_docs.md)

### `NatStage`

Occurrences: 2

Context: ...yer_output,)         return layer_outputs   class NatStage(nn.Module):     def __init__(self, config, dim, d...

[View in documentation](modeling_nat.py_docs.md)

### `NeighborhoodAttention`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class NeighborhoodAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_nat.py_docs.md)

### `NeighborhoodAttentionModule`

Occurrences: 2

Context: ...den_states)          return hidden_states   class NeighborhoodAttentionModule(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_nat.py_docs.md)

### `NeighborhoodAttentionOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class NeighborhoodAttentionOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_nat.py_docs.md)

### `Optional`

Occurrences: 38

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_nat.py_docs.md)

### `OptionalDependencyNotAvailable`

Occurrences: 3

Context: ...odel from ....utils import (     ModelOutput,     OptionalDependencyNotAvailable,     add_code_sample_docstrings,     add_start_do...

[View in documentation](modeling_nat.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...ort BackboneOutput from ....modeling_utils import PreTrainedModel from ....utils import (     ModelOutput,     Opti...

[View in documentation](modeling_nat.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Neighborhood Attention Transformer model."""  imp...

[View in documentation](modeling_nat.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).         hidden_states (`tuple(torch.FloatTensor...

[View in documentation](modeling_nat.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... Support arbitrary patch sizes.             raise ValueError("Dinat only supports patch size of 4 at the momen...

[View in documentation](modeling_nat.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...e patch and position embeddings.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_nat.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... return self.embeddings.patch_embeddings      def _prune_heads(self, heads_to_prune):         """         Prunes...

[View in documentation](modeling_nat.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 3

Context: ...elOutput,     OptionalDependencyNotAvailable,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_nat.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...h_size, hidden_size)`, *optional*, returned when `add_pooling_layer=True` is passed):             Average pooling of ...

[View in documentation](modeling_nat.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ...NotAvailable,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     i...

[View in documentation](modeling_nat.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 4

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     is_natten_available,     logging,     replac...

[View in documentation](modeling_nat.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_nat.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...     ) -> Union[tuple, NatEncoderOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_nat.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_nat.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_nat.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_nat.py_docs.md)

### `attention_output`

Occurrences: 8

Context: ...lf.self(hidden_states, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_nat.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ..._pad, width_pad, _ = hidden_states.shape          attention_outputs = self.attention(hidden_states, output_attentions...

[View in documentation](modeling_nat.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_nat.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         ...

[View in documentation](modeling_nat.py_docs.md)

### `attention_scores`

Occurrences: 2

Context: ...ores, and add relative positional biases.         attention_scores = natten2dqkrpb(query_layer, key_layer, self.rpb,...

[View in documentation](modeling_nat.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...cstrings,     requires_backends, ) from ....utils.backbone_utils import BackboneMixin from .configuration_nat impo...

[View in documentation](modeling_nat.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ed     models.     """      config: NatConfig     base_model_prefix = "nat"     main_input_name = "pixel_values"   NA...

[View in documentation](modeling_nat.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Seq...

[View in documentation](modeling_nat.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...ate=0.0):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.ker...

[View in documentation](modeling_nat.py_docs.md)

### `class`

Occurrences: 25

Context: ...tDropPath are from the timm library.   @dataclass class NatEncoderOutput(ModelOutput):     """     Nat en...

[View in documentation](modeling_nat.py_docs.md)

### `config_class`

Occurrences: 3

Context: ..._DOC,         output_type=NatModelOutput,         config_class=_CONFIG_FOR_DOC,         modality="vision",      ...

[View in documentation](modeling_nat.py_docs.md)

### `configuration_nat`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_nat import NatConfig   if is_natten_available():     ...

[View in documentation](modeling_nat.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = natten2dav(attention_probs, value_layer, self.k...

[View in documentation](modeling_nat.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...er model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_nat.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...Attention Transformer model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_nat.py_docs.md)

### `drop_path`

Occurrences: 6

Context: ...4" _IMAGE_CLASS_EXPECTED_OUTPUT = "tiger cat"   # drop_path and NatDropPath are from the timm library.   @dat...

[View in documentation](modeling_nat.py_docs.md)

### `drop_path_rate`

Occurrences: 8

Context: ...):     def __init__(self, config, dim, num_heads, drop_path_rate=0.0):         super().__init__()         self.chu...

[View in documentation](modeling_nat.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...nput_feature   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_nat.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...(config)          self.norm = nn.LayerNorm(config.embed_dim)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_nat.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values)          encoder_...

[View in documentation](modeling_nat.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...g_output = self.embeddings(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_nat.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...ONFIG_FOR_DOC,         modality="vision",         expected_output=_EXPECTED_OUTPUT_SHAPE,     )     def forward(   ...

[View in documentation](modeling_nat.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_nat.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ...       >>> outputs = model(**inputs)          >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_nat.py_docs.md)

### `forward`

Occurrences: 15

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def forward(self, pixel_values: Optional[torch.FloatTensor]) ...

[View in documentation](modeling_nat.py_docs.md)

### `from`

Occurrences: 14

Context: ...hood Attention Transformer model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_nat.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """   NAT_INP...

[View in documentation](modeling_nat.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_nat.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tionalDependencyNotAvailable()   logger = logging.get_logger(__name__)  # General docstring _CONFIG_FOR_DOC = ...

[View in documentation](modeling_nat.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...ings.patch_embeddings      def _prune_heads(self, heads_to_prune):         """         Prunes heads of the model. ...

[View in documentation](modeling_nat.py_docs.md)

### `height_pad`

Occurrences: 1

Context: ...ybe_pad(hidden_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape          atte...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...bed_dim)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, pixel_values: Optional[to...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-states at the ...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...tes          feature_maps = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_states`

Occurrences: 78

Context: ...he output of the last layer of the model.         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_states_before_downsampling`

Occurrences: 6

Context: ...        hidden_states = layer_outputs[0]          hidden_states_before_downsampling = hidden_states         if self.downsample is not...

[View in documentation](modeling_nat.py_docs.md)

### `hidden_states_norms`

Occurrences: 5

Context: ...er norms to hidden states of out_features         hidden_states_norms = {}         for stage, num_channels in zip(self....

[View in documentation](modeling_nat.py_docs.md)

### `i_layer`

Occurrences: 7

Context: ...                    dim=int(config.embed_dim * 2**i_layer),                     depth=config.depths[i_layer...

[View in documentation](modeling_nat.py_docs.md)

### `input_feature`

Occurrences: 6

Context: ...norm = norm_layer(2 * dim)      def forward(self, input_feature: torch.Tensor) -> torch.Tensor:         input_fea...

[View in documentation](modeling_nat.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_nat.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_nat.py_docs.md)

### `is_natten_available`

Occurrences: 2

Context: ...s,     add_start_docstrings_to_model_forward,     is_natten_available,     logging,     replace_return_docstrings,     ...

[View in documentation](modeling_nat.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_nat.py_docs.md)

### `kernel_size`

Occurrences: 17

Context: ...   nn.Conv2d(self.num_channels, hidden_size // 2, kernel_size=(3, 3), stride=(2, 2), padding=(1, 1)),          ...

[View in documentation](modeling_nat.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ose_for_scores(self.query(hidden_states))         key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_nat.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ... hidden states and attentions.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_nat.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...t, width, _ = hidden_states.size()         for i, layer_module in enumerate(self.layers):             layer_outp...

[View in documentation](modeling_nat.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.attention = NeighborhoodAttentionMo...

[View in documentation](modeling_nat.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_nat.py_docs.md)

### `layer_output`

Occurrences: 9

Context: ...rtcut + self.drop_path(attention_output)          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_nat.py_docs.md)

### `layer_outputs`

Occurrences: 9

Context: ...en_states + self.drop_path(layer_output)          layer_outputs = (layer_output, attention_outputs[1]) if output_...

[View in documentation](modeling_nat.py_docs.md)

### `layer_scale_init_value`

Occurrences: 2

Context: ...le_parameters = (             nn.Parameter(config.layer_scale_init_value * torch.ones((2, dim)), requires_grad=True)      ...

[View in documentation](modeling_nat.py_docs.md)

### `layer_scale_parameters`

Occurrences: 5

Context: ...self.output = NatOutput(config, dim)         self.layer_scale_parameters = (             nn.Parameter(config.layer_scale_i...

[View in documentation](modeling_nat.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_nat.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...elf.kernel_size = config.kernel_size         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_nat.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_nat.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: NatConfig     base_model_prefix = "nat"     main_input_name = "pixel_values"   NAT_START_DOCSTRING = r"""    ...

[View in documentation](modeling_nat.py_docs.md)

### `math`

Occurrences: 2

Context: ...ghborhood Attention Transformer model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_nat.py_docs.md)

### `maybe_pad`

Occurrences: 2

Context: ...alue > 0             else None         )      def maybe_pad(self, hidden_states, height, width):         wind...

[View in documentation](modeling_nat.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_nat.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...t nn  from ....activations import ACT2FN from ....modeling_outputs import BackboneOutput from ....modeling_utils imp...

[View in documentation](modeling_nat.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BackboneOutput from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_nat.py_docs.md)

### `natten.functional`

Occurrences: 1

Context: ...rt NatConfig   if is_natten_available():     from natten.functional import natten2dav, natten2dqkrpb else:      def n...

[View in documentation](modeling_nat.py_docs.md)

### `natten2dav`

Occurrences: 3

Context: ...en_available():     from natten.functional import natten2dav, natten2dqkrpb else:      def natten2dqkrpb(*args...

[View in documentation](modeling_nat.py_docs.md)

### `natten2dqkrpb`

Occurrences: 3

Context: ...():     from natten.functional import natten2dav, natten2dqkrpb else:      def natten2dqkrpb(*args, **kwargs):   ...

[View in documentation](modeling_nat.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...layer.permute(0, 2, 3, 1, 4).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_nat.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_nat.py_docs.md)

### `norm_layer`

Occurrences: 4

Context: ...`):             Number of input channels.         norm_layer (`nn.Module`, *optional*, defaults to `nn.LayerNo...

[View in documentation](modeling_nat.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_nat.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_nat.py_docs.md)

### `num_features`

Occurrences: 4

Context: ...self.num_levels = len(config.depths)         self.num_features = int(config.embed_dim * 2 ** (self.num_levels - ...

[View in documentation](modeling_nat.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ...nsor` (one for each stage) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](modeling_nat.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...          Classification (or regression if config.num_labels==1) loss.         logits (`torch.FloatTensor` of ...

[View in documentation](modeling_nat.py_docs.md)

### `num_levels`

Occurrences: 5

Context: ... config):         super().__init__()         self.num_levels = len(config.depths)         self.config = config...

[View in documentation](modeling_nat.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...)]          # Add layer norms to hidden states of out_features         hidden_states_norms = {}         for stag...

[View in documentation](modeling_nat.py_docs.md)

### `output_attentions`

Occurrences: 39

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_nat.py_docs.md)

### `output_hidden_states`

Occurrences: 37

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_nat.py_docs.md)

### `output_hidden_states_before_downsampling`

Occurrences: 4

Context: ...ut_hidden_states: Optional[bool] = False,         output_hidden_states_before_downsampling: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_nat.py_docs.md)

### `output_type`

Occurrences: 3

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=NatModelOutput,         config_class=_CONFIG_FOR_...

[View in documentation](modeling_nat.py_docs.md)

### `pad_b`

Occurrences: 2

Context: ...  pad_r = max(0, window_size - width)             pad_b = max(0, window_size - height)             pad_va...

[View in documentation](modeling_nat.py_docs.md)

### `pad_l`

Occurrences: 2

Context: ...< window_size or width < window_size:             pad_l = pad_t = 0             pad_r = max(0, window_siz...

[View in documentation](modeling_nat.py_docs.md)

### `pad_r`

Occurrences: 2

Context: ...w_size:             pad_l = pad_t = 0             pad_r = max(0, window_size - width)             pad_b =...

[View in documentation](modeling_nat.py_docs.md)

### `pad_t`

Occurrences: 2

Context: ..._size or width < window_size:             pad_l = pad_t = 0             pad_r = max(0, window_size - widt...

[View in documentation](modeling_nat.py_docs.md)

### `pad_values`

Occurrences: 7

Context: ...):         window_size = self.kernel_size         pad_values = (0, 0, 0, 0, 0, 0)         if height < window_s...

[View in documentation](modeling_nat.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...config):         super().__init__()          self.patch_embeddings = NatPatchEmbeddings(config)          self.norm =...

[View in documentation](modeling_nat.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...self, config):         super().__init__()         patch_size = config.patch_size         num_channels, hidden_...

[View in documentation](modeling_nat.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...onfig.hidden_dropout_prob)      def forward(self, pixel_values: Optional[torch.FloatTensor]) -> tuple[torch.Tens...

[View in documentation](modeling_nat.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...output = self.layernorm(sequence_output)          pooled_output = None         if self.pooler is not None:       ...

[View in documentation](modeling_nat.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...he output of the last layer of the model.         pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_nat.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_nat.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...:             self.encoder.layer[layer].attention.prune_heads(heads)      @add_start_docstrings_to_model_forwar...

[View in documentation](modeling_nat.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_nat.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         query_layer = self.transpose_for_scores(self.query(hidden_sta...

[View in documentation](modeling_nat.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_nat.py_docs.md)

### `replace_return_docstrings`

Occurrences: 2

Context: ...orward,     is_natten_available,     logging,     replace_return_docstrings,     requires_backends, ) from ....utils.backbone...

[View in documentation](modeling_nat.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_nat.py_docs.md)

### `requires_backends`

Occurrences: 4

Context: ...,     logging,     replace_return_docstrings,     requires_backends, ) from ....utils.backbone_utils import BackboneM...

[View in documentation](modeling_nat.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...ig.layer_scale_init_value * torch.ones((2, dim)), requires_grad=True)             if config.layer_scale_init_valu...

[View in documentation](modeling_nat.py_docs.md)

### `reshaped_hidden_state`

Occurrences: 6

Context: ...       # rearrange b h w c -> b c h w             reshaped_hidden_state = hidden_states.permute(0, 3, 1, 2)             a...

[View in documentation](modeling_nat.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 12

Context: ... in the self-attention             heads.         reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_nat.py_docs.md)

### `return_dict`

Occurrences: 23

Context: ...ore_downsampling: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Nat...

[View in documentation](modeling_nat.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     ... )          >>> inputs = processor(image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_nat.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, output_attentions)    ...

[View in documentation](modeling_nat.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-s...

[View in documentation](modeling_nat.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_nat.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_nat.py_docs.md)

### `stage_outputs`

Occurrences: 3

Context: ...ample(hidden_states_before_downsampling)          stage_outputs = (hidden_states, hidden_states_before_downsampli...

[View in documentation](modeling_nat.py_docs.md)

### `torch`

Occurrences: 80

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ....activations import...

[View in documentation](modeling_nat.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >...

[View in documentation](modeling_nat.py_docs.md)

### `transpose_for_scores`

Occurrences: 4

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_nat.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_nat.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_nat.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_nat.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_nat.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ... attention_output = attention_outputs[0]          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_nat.py_docs.md)

### `width_pad`

Occurrences: 1

Context: ...en_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape          attention_outpu...

[View in documentation](modeling_nat.py_docs.md)

### `window_size`

Occurrences: 5

Context: ..._pad(self, hidden_states, height, width):         window_size = self.kernel_size         pad_values = (0, 0, 0,...

[View in documentation](modeling_nat.py_docs.md)

### `with`

Occurrences: 9

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_nat.py_docs.md)

