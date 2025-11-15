# Keywords: modeling_seggpt.py

**File**: `src/transformers/models/seggpt/modeling_seggpt.py`
**Keywords extracted**: 215

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_seggpt.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...lues. Prompt pixel values can be obtained using [`AutoImageProcessor`]. See             [`SegGptImageProcessor.__call_...

[View in documentation](modeling_seggpt.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->SegGpt class SegGptDropPath(nn.Module)...

[View in documentation](modeling_seggpt.py_docs.md)

### `BoolTensor`

Occurrences: 7

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         embedding_type: Optional[str] = ...

[View in documentation](modeling_seggpt.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_seggpt.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ...convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->SegGpt class SegGptLayerNorm(nn.LayerNorm):     ...

[View in documentation](modeling_seggpt.py_docs.md)

### `ConvNextLayerNorm`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->SegGpt class SegGptLayerNorm(nn.La...

[View in documentation](modeling_seggpt.py_docs.md)

### `FloatTensor`

Occurrences: 40

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, patch_height, patch_width...

[View in documentation](modeling_seggpt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_seggpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_seggpt.py_docs.md)

### `Image`

Occurrences: 8

Context: ...rocessor, SegGptModel         >>> from PIL import Image         >>> import requests          >>> image_in...

[View in documentation](modeling_seggpt.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...      Additionally, each feature passes through a LayerNorm.     """      last_hidden_state: torch.FloatTenso...

[View in documentation](modeling_seggpt.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging, torch_int from .configu...

[View in documentation](modeling_seggpt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...n_layers, device="cpu")]         self.layers = nn.ModuleList([SegGptLayer(config, dpr[i]) for i in range(confi...

[View in documentation](modeling_seggpt.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_seggpt.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_seggpt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_seggpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SegGpt model."""  import collections.abc from dat...

[View in documentation](modeling_seggpt.py_docs.md)

### `SamPatchEmbeddings`

Occurrences: 1

Context: ... Copied from transformers.models.sam.modeling_sam.SamPatchEmbeddings with Sam->SegGpt class SegGptPatchEmbeddings(nn.M...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGpt`

Occurrences: 6

Context: ...s and # limitations under the License. """PyTorch SegGpt model."""  import collections.abc from dataclasse...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptAttention`

Occurrences: 3

Context: ...dings), dim=0)          return embeddings   class SegGptAttention(nn.Module):     """Multi-head Attention block wit...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptConfig`

Occurrences: 7

Context: ...ging, torch_int from .configuration_seggpt import SegGptConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptDecoder`

Occurrences: 2

Context: ...den_states)          return hidden_states   class SegGptDecoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptDecoderHead`

Occurrences: 2

Context: ...forward(features)         return features   class SegGptDecoderHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptDropPath`

Occurrences: 2

Context: ...odeling_beit.BeitDropPath with Beit->SegGpt class SegGptDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptEmbeddings`

Occurrences: 4

Context: ...ute(0, 2, 3, 1)         return embeddings   class SegGptEmbeddings(nn.Module):     """     Construct the embeddings ...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptEncoder`

Occurrences: 2

Context: ...tates,) + outputs          return outputs   class SegGptEncoder(nn.Module):     def __init__(self, config: SegGpt...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptEncoderOutput`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`SegGptEncoderOutput`].     """ ) class SegGptEncoderOutput(ModelOutpu...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptForImageSegmentation`

Occurrences: 4

Context: ... for one-shot image segmentation.     """ ) class SegGptForImageSegmentation(SegGptPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptImageProcessor`

Occurrences: 8

Context: ...d using [`AutoImageProcessor`]. See             [`SegGptImageProcessor.__call__`] for details.         prompt_masks (`to...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptImageSegmentationOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`SegGptImageSegmentationOutput`].     """ ) class SegGptImageSegmentationOutput(...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptLayer`

Occurrences: 3

Context: ...str:         return f"p={self.drop_prob}"   class SegGptLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptLayerNorm`

Occurrences: 3

Context: ...ext.ConvNextLayerNorm with ConvNext->SegGpt class SegGptLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptLoss`

Occurrences: 2

Context: ...h_width * patch_size))      return tensor   class SegGptLoss(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptMlp`

Occurrences: 3

Context: ...ls.sam.modeling_sam.SamMLPBlock with SamMLPBlock->SegGptMlp class SegGptMlp(nn.Module):     def __init__(self...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptModel`

Occurrences: 5

Context: ..._token_instance, std=std)   @auto_docstring class SegGptModel(SegGptPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptPatchEmbeddings`

Occurrences: 3

Context: ...ing_sam.SamPatchEmbeddings with Sam->SegGpt class SegGptPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_seggpt.py_docs.md)

### `SegGptPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class SegGptPreTrainedModel(PreTrainedModel):     config: SegGptConfig     ba...

[View in documentation](modeling_seggpt.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_seggpt.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...e consumed by a     Transformer.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_seggpt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...gs", "SegGptLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_seggpt.py_docs.md)

### `_reshape_hidden_states`

Occurrences: 2

Context: ...hidden_size         self.config = config      def _reshape_hidden_states(self, hidden_states: torch.FloatTensor) -> torch....

[View in documentation](modeling_seggpt.py_docs.md)

### `act_fct`

Occurrences: 2

Context: ...ta_format="channels_first"         )         self.act_fct = ACT2FN[config.hidden_act]         self.head = n...

[View in documentation](modeling_seggpt.py_docs.md)

### `add_decomposed_rel_pos`

Occurrences: 2

Context: ... rel_pos_resized[relative_coords.long()]      def add_decomposed_rel_pos(         self,         attn: torch.Tensor,       ...

[View in documentation](modeling_seggpt.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...,                 mode="bicubic",                 align_corners=False,             )              return patch_po...

[View in documentation](modeling_seggpt.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...  ) -> Union[tuple, SegGptEncoderOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_seggpt.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         inter...

[View in documentation](modeling_seggpt.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...t_attentions=output_attentions,         )         attention_output = self_attention_outputs[0]         outputs = sel...

[View in documentation](modeling_seggpt.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...            attn_weights_reshaped = None          attn_output = (attn_weights @ value).reshape(batch_size, self...

[View in documentation](modeling_seggpt.py_docs.md)

### `attn_weights`

Occurrences: 10

Context: ...ion_heads, height * width, -1).unbind(0)          attn_weights = (query * self.scale) @ key.transpose(-2, -1)   ...

[View in documentation](modeling_seggpt.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_attentio...

[View in documentation](modeling_seggpt.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging, torch_int from .configuration_seggpt im...

[View in documentation](modeling_seggpt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: SegGptConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_seggpt.py_docs.md)

### `batch_size`

Occurrences: 51

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, patch_height, patch_width, hidden_size)`):      ...

[View in documentation](modeling_seggpt.py_docs.md)

### `bool_masked_pos`

Occurrences: 25

Context: ...       prompt_pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         embed...

[View in documentation](modeling_seggpt.py_docs.md)

### `bool_masked_pos_ones`

Occurrences: 4

Context: ...rch.bool, device=pixel_values.device)             bool_masked_pos_ones = torch.ones(                 num_patches - num_p...

[View in documentation](modeling_seggpt.py_docs.md)

### `bool_masked_pos_zeros`

Occurrences: 4

Context: ...beddings.patch_embeddings.num_patches             bool_masked_pos_zeros = torch.zeros(num_patches // 2, dtype=torch.bool,...

[View in documentation](modeling_seggpt.py_docs.md)

### `channels_first`

Occurrences: 5

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_seggpt.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_seggpt.py_docs.md)

### `collections.abc`

Occurrences: 5

Context: ... the License. """PyTorch SegGpt model."""  import collections.abc from dataclasses import dataclass from typing imp...

[View in documentation](modeling_seggpt.py_docs.md)

### `configuration_seggpt`

Occurrences: 1

Context: ...lOutput, auto_docstring, logging, torch_int from .configuration_seggpt import SegGptConfig   logger = logging.get_logger...

[View in documentation](modeling_seggpt.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`SegGptEncoderOutput`].  ...

[View in documentation](modeling_seggpt.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_seggpt.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ..."  import collections.abc from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_seggpt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rch SegGpt model."""  import collections.abc from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_seggpt.py_docs.md)

### `decoder_embed`

Occurrences: 2

Context: ... config):         super().__init__()         self.decoder_embed = nn.Linear(             config.hidden_size * len...

[View in documentation](modeling_seggpt.py_docs.md)

### `decoder_hidden_size`

Occurrences: 8

Context: ...        self.conv = nn.Conv2d(             config.decoder_hidden_size,             config.decoder_hidden_size,         ...

[View in documentation](modeling_seggpt.py_docs.md)

### `decoder_pred`

Occurrences: 2

Context: ...ze,             bias=True,         )         self.decoder_pred = SegGptDecoderHead(config)         self.patch_si...

[View in documentation](modeling_seggpt.py_docs.md)

### `drop_path`

Occurrences: 6

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_seggpt.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...er):     def __init__(self, config: SegGptConfig, drop_path_rate: float) -> None:         super().__init__()      ...

[View in documentation](modeling_seggpt.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_seggpt.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...asked_pos = bool_masked_pos.unsqueeze(0)          embedding_output = self.embeddings(             pixel_values, prom...

[View in documentation](modeling_seggpt.py_docs.md)

### `embedding_type`

Occurrences: 15

Context: ...d_pos: Optional[torch.BoolTensor] = None,         embedding_type: Optional[str] = None,     ) -> torch.Tensor:    ...

[View in documentation](modeling_seggpt.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...ool_masked_pos=bool_masked_pos         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_seggpt.py_docs.md)

### `ensemble_cond`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         ensemble_cond: int,         feature_ensemble: bool = False,    ...

[View in documentation](modeling_seggpt.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...        inputs = inputs.mean(dim=1, keepdim=True).expand_as(inputs)                 inputs = inputs.reshape(*...

[View in documentation](modeling_seggpt.py_docs.md)

### `expected_dtype`

Occurrences: 3

Context: ... feature_ensemble is not None else False          expected_dtype = self.embeddings.patch_embeddings.projection.wei...

[View in documentation](modeling_seggpt.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_seggpt.py_docs.md)

### `feature_ensemble`

Occurrences: 15

Context: ...torch.Tensor,         ensemble_cond: int,         feature_ensemble: bool = False,         output_attentions: bool = ...

[View in documentation](modeling_seggpt.py_docs.md)

### `forward`

Occurrences: 15

Context: ...rnel_size=patch_size, stride=patch_size)      def forward(self, pixel_values):         batch_size, num_chan...

[View in documentation](modeling_seggpt.py_docs.md)

### `from`

Occurrences: 22

Context: ..."PyTorch SegGpt model."""  import collections.abc from dataclasses import dataclass from typing import O...

[View in documentation](modeling_seggpt.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...seggpt-vit-large"         >>> model = SegGptModel.from_pretrained(checkpoint)         >>> image_processor = SegGptI...

[View in documentation](modeling_seggpt.py_docs.md)

### `functional`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modeling_seggpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> SegGptPatchEmbeddings:         return se...

[View in documentation](modeling_seggpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_seggpt import SegGptConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_seggpt.py_docs.md)

### `get_rel_pos`

Occurrences: 3

Context: ....zeros(2 * input_size[1] - 1, head_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Te...

[View in documentation](modeling_seggpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...den_size, eps=config.layer_norm_eps)         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_seggpt.py_docs.md)

### `ground_truth`

Occurrences: 4

Context: ...s and the ground truth masks.         """         ground_truth = torch.cat((prompt_masks, labels), dim=2)       ...

[View in documentation](modeling_seggpt.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...size, image_size[1] // config.patch_size)         head_dim = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_seggpt.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...fig.hidden_size)         self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_seggpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def interpolate_pos_encoding(self, height: ...

[View in documentation](modeling_seggpt.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...of shape `(batch_size, patch_height, patch_width, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_seggpt.py_docs.md)

### `hidden_states`

Occurrences: 73

Context: ...at the output of the last layer of the model.     hidden_states (`tuple[torch.FloatTensor]`, `optional`, returned...

[View in documentation](modeling_seggpt.py_docs.md)

### `image_input`

Occurrences: 6

Context: ...nference/examples/hmbb_1_target.png"          >>> image_input = Image.open(requests.get(image_input_url, stream...

[View in documentation](modeling_seggpt.py_docs.md)

### `image_input_url`

Occurrences: 4

Context: ...rt Image         >>> import requests          >>> image_input_url = "https://raw.githubusercontent.com/baaivision/P...

[View in documentation](modeling_seggpt.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...gGptModel.from_pretrained(checkpoint)         >>> image_processor = SegGptImageProcessor.from_pretrained(checkpoint...

[View in documentation](modeling_seggpt.py_docs.md)

### `image_prompt`

Occurrences: 4

Context: ...et(image_input_url, stream=True).raw)         >>> image_prompt = Image.open(requests.get(image_prompt_url, strea...

[View in documentation](modeling_seggpt.py_docs.md)

### `image_prompt_url`

Occurrences: 4

Context: ...SegGPT_inference/examples/hmbb_2.jpg"         >>> image_prompt_url = "https://raw.githubusercontent.com/baaivision/P...

[View in documentation](modeling_seggpt.py_docs.md)

### `image_size`

Occurrences: 24

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_seggpt.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_seggpt.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, (nn.Linear, nn.Conv...

[View in documentation](modeling_seggpt.py_docs.md)

### `input_embeddings`

Occurrences: 9

Context: ...ional[str] = None,     ) -> torch.Tensor:         input_embeddings = self.patch_embeddings(pixel_values)         pro...

[View in documentation](modeling_seggpt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_seggpt.py_docs.md)

### `input_size`

Occurrences: 4

Context: ....Iterable) else (patch_size, patch_size)          input_size = (image_size[0] // config.patch_size, image_size...

[View in documentation](modeling_seggpt.py_docs.md)

### `intermediate_hidden_state_indices`

Occurrences: 4

Context: ....FloatTensor]`, *optional*, returned when `config.intermediate_hidden_state_indices` is set):         Tuple of `torch.FloatTensor` of...

[View in documentation](modeling_seggpt.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 12

Context: ... `(batch_size, num_heads, seq_len, seq_len)`.     intermediate_hidden_states (`tuple[torch.FloatTensor]`, *optional*, returned...

[View in documentation](modeling_seggpt.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def interpolate_pos_encoding(self, height: int, width: int) -> torch.Tensor:  ...

[View in documentation](modeling_seggpt.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...rks for dynamic input shapes         if torch.jit.is_tracing() or pretrain_patch_size != height or pretrain_pa...

[View in documentation](modeling_seggpt.py_docs.md)

### `k_coords`

Occurrences: 2

Context: ...ize)[:, None] * max(k_size / q_size, 1.0)         k_coords = torch.arange(k_size)[None, :] * max(q_size / k_...

[View in documentation](modeling_seggpt.py_docs.md)

### `k_size`

Occurrences: 11

Context: ...ead_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torch.Tensor:    ...

[View in documentation](modeling_seggpt.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_seggpt.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_seggpt.py_docs.md)

### `key_height`

Occurrences: 5

Context: ...             spatial sequence size of key k with (key_height, key_width).          Returns:             attn (...

[View in documentation](modeling_seggpt.py_docs.md)

### `key_width`

Occurrences: 5

Context: ... spatial sequence size of key k with (key_height, key_width).          Returns:             attn (`torch.Tens...

[View in documentation](modeling_seggpt.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...ss SegGptEncoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, patch...

[View in documentation](modeling_seggpt.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...  intermediate_hidden_states = []          for i, layer_module in enumerate(self.layers):             if output_...

[View in documentation](modeling_seggpt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_seggpt.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...f self.config.merge_index > i else 1              layer_outputs = layer_module(hidden_states, ensemble_cond, feat...

[View in documentation](modeling_seggpt.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_seggpt.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_seggpt.py_docs.md)

### `loss_fn`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fn = SegGptLoss(self.config)             loss = loss...

[View in documentation](modeling_seggpt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... SegGptConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_seggpt.py_docs.md)

### `mask`

Occurrences: 16

Context: ...um_channels, height, width)`):             Prompt mask. Prompt mask can be obtained using [`AutoImagePro...

[View in documentation](modeling_seggpt.py_docs.md)

### `mask_prompt`

Occurrences: 4

Context: ...t(image_prompt_url, stream=True).raw)         >>> mask_prompt = Image.open(requests.get(mask_prompt_url, stream...

[View in documentation](modeling_seggpt.py_docs.md)

### `mask_prompt_url`

Occurrences: 4

Context: ...SegGPT_inference/examples/hmbb_1.jpg"         >>> mask_prompt_url = "https://raw.githubusercontent.com/baaivision/P...

[View in documentation](modeling_seggpt.py_docs.md)

### `mask_token`

Occurrences: 7

Context: ...-> None:         super().__init__()          self.mask_token = nn.Parameter(torch.zeros(1, 1, 1, config.hidden...

[View in documentation](modeling_seggpt.py_docs.md)

### `max_rel_dist`

Occurrences: 3

Context: ...ording to relative positions.         """         max_rel_dist = int(2 * max(q_size, k_size) - 1)         # Inte...

[View in documentation](modeling_seggpt.py_docs.md)

### `merge_index`

Occurrences: 2

Context: ...mble             ensemble_cond = 2 if self.config.merge_index > i else 1              layer_outputs = layer_mod...

[View in documentation](modeling_seggpt.py_docs.md)

### `mlp_dim`

Occurrences: 2

Context: ... self.lin1 = nn.Linear(config.hidden_size, config.mlp_dim)         self.lin2 = nn.Linear(config.mlp_dim, co...

[View in documentation](modeling_seggpt.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ...n_states   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_seggpt.py_docs.md)

### `modeling_convnext`

Occurrences: 1

Context: ...   )   # Copied from transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->SegGpt class Seg...

[View in documentation](modeling_seggpt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_seggpt.py_docs.md)

### `modeling_sam`

Occurrences: 2

Context: ...]] = None   # Copied from transformers.models.sam.modeling_sam.SamPatchEmbeddings with Sam->SegGpt class SegGptP...

[View in documentation](modeling_seggpt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_seggpt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= ["SegGptEmbeddings", "SegGptLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_seggpt.py_docs.md)

### `normalized_shape`

Occurrences: 3

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...)         head_dim = config.hidden_size // config.num_attention_heads          self.num_attention_heads = config.num_at...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_channels`

Occurrences: 21

Context: ...masks (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):         The predicted masks.  ...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ne for each layer) of shape         `(batch_size, num_heads, seq_len, seq_len)`.     intermediate_hidden_stat...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...n torch.linspace(0, config.drop_path_rate, config.num_hidden_layers, device="cpu")]         self.layers = nn.ModuleLi...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_patches`

Occurrences: 18

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...beddings = SegGptPatchEmbeddings(config)          num_positions = (config.pretrain_image_size // config.patch_siz...

[View in documentation](modeling_seggpt.py_docs.md)

### `num_prompts`

Occurrences: 2

Context: ...           if ensemble_cond == 2:                 num_prompts = attention_output.shape[0] // 2                 ...

[View in documentation](modeling_seggpt.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ....FloatTensor]`, `optional`, returned when `config.output_attentions=True`):         Tuple of *torch.FloatTensor* (one...

[View in documentation](modeling_seggpt.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ....FloatTensor]`, `optional`, returned when `config.output_hidden_states=True`):         Tuple of `torch.FloatTensor` (one...

[View in documentation](modeling_seggpt.py_docs.md)

### `patch`

Occurrences: 4

Context: ...ht, width)` into the initial     `hidden_states` (patch embeddings) of shape `(batch_size, seq_length, hi...

[View in documentation](modeling_seggpt.py_docs.md)

### `patch_embeddings`

Occurrences: 7

Context: ...zeros(1, 1, 1, config.hidden_size))          self.patch_embeddings = SegGptPatchEmbeddings(config)          num_posi...

[View in documentation](modeling_seggpt.py_docs.md)

### `patch_height`

Occurrences: 19

Context: ...state (`torch.FloatTensor` of shape `(batch_size, patch_height, patch_width, hidden_size)`):         Sequence of...

[View in documentation](modeling_seggpt.py_docs.md)

### `patch_pos_embed`

Occurrences: 6

Context: ...height: int, width: int) -> torch.Tensor:         patch_pos_embed = self.position_embeddings[:, 1:]         num_pat...

[View in documentation](modeling_seggpt.py_docs.md)

### `patch_size`

Occurrences: 46

Context: ...):         super().__init__()         image_size, patch_size = config.image_size, config.patch_size         nu...

[View in documentation](modeling_seggpt.py_docs.md)

### `patch_width`

Occurrences: 19

Context: ...FloatTensor` of shape `(batch_size, patch_height, patch_width, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_seggpt.py_docs.md)

### `patchify`

Occurrences: 1

Context: ...,         )          return encoder_outputs   def patchify(tensor: torch.Tensor, patch_size: int) -> torch.T...

[View in documentation](modeling_seggpt.py_docs.md)

### `pixel_values`

Occurrences: 20

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_seggpt.py_docs.md)

### `pos_embed`

Occurrences: 3

Context: ...  # add positional encoding to each token         pos_embed = self.interpolate_pos_encoding(patch_height, pat...

[View in documentation](modeling_seggpt.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ..._size // config.patch_size) ** 2 + 1         self.position_embeddings = nn.Parameter(torch.randn(1, num_positions, conf...

[View in documentation](modeling_seggpt.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> SegGptPa...

[View in documentation](modeling_seggpt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...el(**inputs)         >>> result = image_processor.post_process_semantic_segmentation(outputs, target_sizes=[(image_input.height, image...

[View in documentation](modeling_seggpt.py_docs.md)

### `pred_masks`

Occurrences: 10

Context: ...labels` is provided):         The loss value.     pred_masks (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_seggpt.py_docs.md)

### `pretrain_image_size`

Occurrences: 1

Context: ...beddings(config)          num_positions = (config.pretrain_image_size // config.patch_size) ** 2 + 1         self.posit...

[View in documentation](modeling_seggpt.py_docs.md)

### `pretrain_patch_size`

Occurrences: 5

Context: ...   num_patches = patch_pos_embed.shape[1]         pretrain_patch_size = torch_int(num_patches**0.5)          # always i...

[View in documentation](modeling_seggpt.py_docs.md)

### `prompt_embeddings`

Occurrences: 10

Context: ...ngs = self.patch_embeddings(pixel_values)         prompt_embeddings = self.patch_embeddings(prompt_pixel_values)     ...

[View in documentation](modeling_seggpt.py_docs.md)

### `prompt_images`

Occurrences: 2

Context: ... >>> inputs = image_processor(images=image_input, prompt_images=image_prompt, prompt_masks=mask_prompt, return_te...

[View in documentation](modeling_seggpt.py_docs.md)

### `prompt_masks`

Occurrences: 15

Context: ...       prompt_pixel_values: torch.Tensor,         prompt_masks: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_seggpt.py_docs.md)

### `prompt_pixel_values`

Occurrences: 13

Context: ...self,         pixel_values: torch.Tensor,         prompt_pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_seggpt.py_docs.md)

### `q_coords`

Occurrences: 2

Context: ...ngth if shapes for q and k are different.         q_coords = torch.arange(q_size)[:, None] * max(k_size / q_...

[View in documentation](modeling_seggpt.py_docs.md)

### `q_size`

Occurrences: 10

Context: ...ize[1] - 1, head_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torc...

[View in documentation](modeling_seggpt.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ....hidden_size, config.hidden_size * 3, bias=config.qkv_bias)         self.proj = nn.Linear(config.hidden_size...

[View in documentation](modeling_seggpt.py_docs.md)

### `query_height`

Occurrences: 7

Context: ... q in the attention layer with shape (batch_size, query_height * query_width, channel).             rel_pos_h (`...

[View in documentation](modeling_seggpt.py_docs.md)

### `query_width`

Occurrences: 7

Context: ...tion layer with shape (batch_size, query_height * query_width, channel).             rel_pos_h (`torch.Tensor`)...

[View in documentation](modeling_seggpt.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_seggpt.py_docs.md)

### `rel_h`

Occurrences: 2

Context: ...tch_size, query_height, query_width, dim)         rel_h = torch.einsum("bhwc,hkc->bhwk", reshaped_query, ...

[View in documentation](modeling_seggpt.py_docs.md)

### `rel_pos`

Occurrences: 4

Context: ...  def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](modeling_seggpt.py_docs.md)

### `rel_pos_h`

Occurrences: 6

Context: ...e relative positional embeddings             self.rel_pos_h = nn.Parameter(torch.zeros(2 * input_size[0] - 1,...

[View in documentation](modeling_seggpt.py_docs.md)

### `rel_pos_resized`

Occurrences: 4

Context: ...size) - 1)         # Interpolate rel pos.         rel_pos_resized = F.interpolate(             rel_pos.reshape(1, r...

[View in documentation](modeling_seggpt.py_docs.md)

### `rel_pos_w`

Occurrences: 6

Context: ... * input_size[0] - 1, head_dim))             self.rel_pos_w = nn.Parameter(torch.zeros(2 * input_size[1] - 1,...

[View in documentation](modeling_seggpt.py_docs.md)

### `rel_w`

Occurrences: 2

Context: ...reshaped_query, relative_position_height)         rel_w = torch.einsum("bhwc,wkc->bhwk", reshaped_query, ...

[View in documentation](modeling_seggpt.py_docs.md)

### `relative_coords`

Occurrences: 2

Context: ...ize)[None, :] * max(q_size / k_size, 1.0)         relative_coords = (q_coords - k_coords) + (k_size - 1) * max(q_si...

[View in documentation](modeling_seggpt.py_docs.md)

### `relative_position_height`

Occurrences: 2

Context: ...ze         key_height, key_width = k_size         relative_position_height = self.get_rel_pos(query_height, key_height, rel_...

[View in documentation](modeling_seggpt.py_docs.md)

### `relative_position_width`

Occurrences: 2

Context: ..._pos(query_height, key_height, rel_pos_h)         relative_position_width = self.get_rel_pos(query_width, key_width, rel_po...

[View in documentation](modeling_seggpt.py_docs.md)

### `requests`

Occurrences: 8

Context: ...     >>> from PIL import Image         >>> import requests          >>> image_input_url = "https://raw.githu...

[View in documentation](modeling_seggpt.py_docs.md)

### `reshaped_query`

Occurrences: 3

Context: ...         batch_size, _, dim = query.shape         reshaped_query = query.reshape(batch_size, query_height, query_w...

[View in documentation](modeling_seggpt.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, SegGptEncoder...

[View in documentation](modeling_seggpt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...pt_images=image_prompt, prompt_masks=mask_prompt, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_seggpt.py_docs.md)

### `segment_token_input`

Occurrences: 3

Context: ....zeros(1, 1, 1, config.hidden_size))         self.segment_token_input = nn.Parameter(torch.zeros(1, 1, 1, config.hidden...

[View in documentation](modeling_seggpt.py_docs.md)

### `segment_token_prompt`

Occurrences: 3

Context: ....zeros(1, 1, 1, config.hidden_size))         self.segment_token_prompt = nn.Parameter(torch.zeros(1, 1, 1, config.hidden...

[View in documentation](modeling_seggpt.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         self_attention_outputs = self.attention(             self.layernorm_befo...

[View in documentation](modeling_seggpt.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ... layer) of shape         `(batch_size, num_heads, seq_len, seq_len)`.     intermediate_hidden_states (`tupl...

[View in documentation](modeling_seggpt.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_seggpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["SegGptEmbeddings...

[View in documentation](modeling_seggpt.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...essor.post_process_semantic_segmentation(outputs, target_sizes=[(image_input.height, image_input.width)])[0]    ...

[View in documentation](modeling_seggpt.py_docs.md)

### `torch`

Occurrences: 127

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_seggpt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modeling_seggpt.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...tils import ModelOutput, auto_docstring, logging, torch_int from .configuration_seggpt import SegGptConfig   ...

[View in documentation](modeling_seggpt.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.sam.modeling_sam.SamPatchEmbeddings with S...

[View in documentation](modeling_seggpt.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->SegGpt class SegGptDropPath(nn.Module)...

[View in documentation](modeling_seggpt.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_seggpt.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextLayerNorm`

Occurrences: 1

Context: ...rmediate_hidden_states,         )   # Copied from transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->SegGpt class SegGptLayerNorm(nn.La...

[View in documentation](modeling_seggpt.py_docs.md)

### `transformers.models.sam.modeling_sam.SamMLPBlock`

Occurrences: 1

Context: ...tn_output, attn_weights_reshaped)   # Copied from transformers.models.sam.modeling_sam.SamMLPBlock with SamMLPBlock->SegGptMlp class SegGptMlp(nn.Mo...

[View in documentation](modeling_seggpt.py_docs.md)

### `transformers.models.sam.modeling_sam.SamPatchEmbeddings`

Occurrences: 1

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.sam.modeling_sam.SamPatchEmbeddings with Sam->SegGpt class SegGptPatchEmbeddings(nn.M...

[View in documentation](modeling_seggpt.py_docs.md)

### `trunc_normal_`

Occurrences: 4

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=std)             if ...

[View in documentation](modeling_seggpt.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_seggpt.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...k_token         w = bool_masked_pos.unsqueeze(-1).type_as(mask_token).reshape(-1, patch_height, patch_width...

[View in documentation](modeling_seggpt.py_docs.md)

### `type_embedding`

Occurrences: 4

Context: ...     if embedding_type == "semantic":             type_embedding = self.type_token_semantic         elif embedding...

[View in documentation](modeling_seggpt.py_docs.md)

### `type_token_instance`

Occurrences: 3

Context: ....zeros(1, 1, 1, config.hidden_size))         self.type_token_instance = nn.Parameter(torch.zeros(1, 1, 1, config.hidden...

[View in documentation](modeling_seggpt.py_docs.md)

### `type_token_semantic`

Occurrences: 3

Context: ...size))         # token for seg types         self.type_token_semantic = nn.Parameter(torch.zeros(1, 1, 1, config.hidden...

[View in documentation](modeling_seggpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ctions.abc from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_seggpt.py_docs.md)

### `unpatchify`

Occurrences: 2

Context: ...dth, patch_size**2 * 3))      return tensor   def unpatchify(tensor: torch.Tensor, patch_height: int, patch_wi...

[View in documentation](modeling_seggpt.py_docs.md)

### `use_relative_position_embeddings`

Occurrences: 4

Context: ...ig.hidden_size, config.hidden_size)          self.use_relative_position_embeddings = config.use_relative_position_embeddings        ...

[View in documentation](modeling_seggpt.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         feature_ensemble = feature_ensemble if fe...

[View in documentation](modeling_seggpt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...s None and labels is not None:             logger.warning_once(                 "Labels were provided, but bool_...

[View in documentation](modeling_seggpt.py_docs.md)

