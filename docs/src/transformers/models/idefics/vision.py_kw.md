# Keywords: vision.py

**File**: `src/transformers/models/idefics/vision.py`
**Keywords extracted**: 136

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](vision.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...utils import (     ModelOutput,     can_r...

[View in documentation](vision.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](vision.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](vision.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...bject"""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](vision.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...n states.      Args:         image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](vision.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2021 The OpenAI Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](vision.py_docs.md)

### `IdeficsVision`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch IdeficsVision model: a copy of CLIPVisionModel using a simpler ...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class IdeficsVisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionConfig`

Occurrences: 7

Context: ...    logging, ) from .configuration_idefics import IdeficsVisionConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionEmbeddings`

Occurrences: 2

Context: ...els.clip.modeling_clip.CLIPVisionEmbeddings class IdeficsVisionEmbeddings(nn.Module):     def __init__(self, config: Idefic...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionEncoder`

Occurrences: 2

Context: ....AltCLIPEncoder with AltCLIP->IdeficsVision class IdeficsVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionEncoderLayer`

Occurrences: 3

Context: ...LIPEncoderLayer with AltCLIP->IdeficsVision class IdeficsVisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionMLP`

Occurrences: 2

Context: ...eling_clip.CLIPMLP with CLIP->IdeficsVision class IdeficsVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionModelOutput`

Occurrences: 1

Context: ...= logging.get_logger(__name__)   @dataclass class IdeficsVisionModelOutput(ModelOutput):     """     Base class for vision m...

[View in documentation](vision.py_docs.md)

### `IdeficsVisionTransformer`

Occurrences: 1

Context: ...ls.clip.modeling_clip.CLIPVisionTransformer class IdeficsVisionTransformer(nn.Module):     def __init__(self, config: Idefic...

[View in documentation](vision.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...onAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](vision.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...LL_ATTENTION_FUNCTIONS from ...utils import (     ModelOutput,     can_return_tuple,     logging, ) from .confi...

[View in documentation](vision.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([IdeficsVisionEncoderLayer(config) for _ in range...

[View in documentation](vision.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](vision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch IdeficsVision model: a copy of CLIPVisionModel us...

[View in documentation](vision.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...) != patch_pos_embed.shape[-1]:             raise ValueError(                 f"Number of patches for images (...

[View in documentation](vision.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...class IdeficsVisionEmbeddings(nn.Module):     def __init__(self, config: IdeficsVisionConfig):         super...

[View in documentation](vision.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](vision.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...sitions),             mode="bicubic",             align_corners=False,         )         if fp32_upcasting:      ...

[View in documentation](vision.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](vision.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](vision.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...usal = causal_attention_mask is not None          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](vision.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](vision.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](vision.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](vision.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](vision.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...TIONS from ...utils import (     ModelOutput,     can_return_tuple,     logging, ) from .configuration_idefics impor...

[View in documentation](vision.py_docs.md)

### `causal_attention_mask`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](vision.py_docs.md)

### `class`

Occurrences: 8

Context: ...ogger = logging.get_logger(__name__)   @dataclass class IdeficsVisionModelOutput(ModelOutput):     """   ...

[View in documentation](vision.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](vision.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](vision.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...ht == width:             return pos_embed         class_pos_embed = pos_embed[:, 0]         patch_pos_embed = pos_e...

[View in documentation](vision.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...sing a simpler config object"""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](vision.py_docs.md)

### `configuration_idefics`

Occurrences: 1

Context: ...utput,     can_return_tuple,     logging, ) from .configuration_idefics import IdeficsVisionConfig   logger = logging.get...

[View in documentation](vision.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](vision.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](vision.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](vision.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](vision.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](vision.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](vision.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](vision.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](vision.py_docs.md)

### `forward`

Occurrences: 7

Context: ...d.unsqueeze(0), patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](vision.py_docs.md)

### `from`

Occurrences: 20

Context: ...del using a simpler config object"""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](vision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ics import IdeficsVisionConfig   logger = logging.get_logger(__name__)   @dataclass class IdeficsVisionModelOu...

[View in documentation](vision.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](vision.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](vision.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](vision.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-states at the ...

[View in documentation](vision.py_docs.md)

### `hidden_states`

Occurrences: 47

Context: ...he output of the last layer of the model.         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](vision.py_docs.md)

### `https`

Occurrences: 3

Context: ...), persistent=False)      # Heavily inspired from https://github.com/huggingface/transformers/blob/v4.33....

[View in documentation](vision.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...ing of the last hidden states.      Args:         image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](vision.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](vision.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](vision.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](vision.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...turn_tuple     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](vision.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](vision.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 9

Context: ...ansformers/models/vit/modeling_vit.py#L82     def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](vision.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](vision.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](vision.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](vision.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...he projection layer to the pooler_output.         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](vision.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = IdeficsVisionMLP(config)     ...

[View in documentation](vision.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](vision.py_docs.md)

### `math`

Occurrences: 2

Context: ...ionModel using a simpler config object"""  import math from collections.abc import Callable from datacla...

[View in documentation](vision.py_docs.md)

### `modeling_altclip`

Occurrences: 2

Context: ...tates   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->IdeficsVision c...

[View in documentation](vision.py_docs.md)

### `modeling_clip`

Occurrences: 4

Context: ... = None   # Adapted from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings class IdeficsVisionEmbedding...

[View in documentation](vision.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](vision.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](vision.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...ddings   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](vision.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...utils impo...

[View in documentation](vision.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...sformers/blob/v4.33.0/src/transformers/models/vit/modeling_vit.py#L82     def interpolate_pos_encoding(self, emb...

[View in documentation](vision.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](vision.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](vision.py_docs.md)

### `num_h_patches`

Occurrences: 6

Context: ...         embed_dim = embeddings.shape[-1]         num_h_patches = height // self.config.patch_size         num_w_...

[View in documentation](vision.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](vision.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Ide...

[View in documentation](vision.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](vision.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](vision.py_docs.md)

### `num_w_patches`

Occurrences: 6

Context: ...atches = height // self.config.patch_size         num_w_patches = width // self.config.patch_size         # we ad...

[View in documentation](vision.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](vision.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](vision.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](vision.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](vision.py_docs.md)

### `output_hidden_states`

Occurrences: 18

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](vision.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](vision.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](vision.py_docs.md)

### `patch_pos_embed`

Occurrences: 20

Context: ...        class_pos_embed = pos_embed[:, 0]         patch_pos_embed = pos_embed[:, 1:]          embed_dim = embedding...

[View in documentation](vision.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](vision.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding: boo...

[View in documentation](vision.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ...   last_hidden_state = encoder_outputs[0]         pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](vision.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... obtained by applying the projection layer to the pooler_output.         last_hidden_state (`torch.FloatTensor` o...

[View in documentation](vision.py_docs.md)

### `pos_embed`

Occurrences: 5

Context: ...    num_patches = embeddings.shape[1] - 1         pos_embed = self.position_embedding(self.position_ids)     ...

[View in documentation](vision.py_docs.md)

### `position_embedding`

Occurrences: 3

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](vision.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](vision.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...coder = IdeficsVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](vision.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...gs = IdeficsVisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](vision.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](vision.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](vision.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](vision.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...rpolate(             patch_pos_embed,             scale_factor=(num_h_patches / sqrt_num_positions, num_w_patche...

[View in documentation](vision.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = IdeficsVisionAttention(config)         self.lay...

[View in documentation](vision.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](vision.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](vision.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-s...

[View in documentation](vision.py_docs.md)

### `sqrt_num_positions`

Occurrences: 5

Context: ... num_h_patches + 0.1, num_w_patches + 0.1         sqrt_num_positions = math.sqrt(num_positions)         patch_pos_embe...

[View in documentation](vision.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](vision.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...te_pos_encoding=True`"                 )          target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](vision.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](vision.py_docs.md)

### `torch`

Occurrences: 50

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](vision.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoder`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->IdeficsVision class IdeficsVisionEn...

[View in documentation](vision.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->IdeficsVision class IdeficsVisionEn...

[View in documentation](vision.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->IdeficsVision class IdeficsVisionMLP(n...

[View in documentation](vision.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings`

Occurrences: 1

Context: ...[torch.FloatTensor, ...]] = None   # Adapted from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings class IdeficsVisionEmbeddings(nn.Module):     def...

[View in documentation](vision.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionTransformer`

Occurrences: 2

Context: ...entions=all_attentions         )   # Adapted from transformers.models.clip.modeling_clip.CLIPVisionTransformer class IdeficsVisionTransformer(nn.Module):     de...

[View in documentation](vision.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionTransformer.forward`

Occurrences: 1

Context: ...m, eps=config.layer_norm_eps)      # Adapted from transformers.models.clip.modeling_clip.CLIPVisionTransformer.forward     def forward(         self,         pixel_valu...

[View in documentation](vision.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...n_ids)          return embeddings   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](vision.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](vision.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](vision.py_docs.md)

### `vision_transformer`

Occurrences: 1

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174         """          num_patches = embedd...

[View in documentation](vision.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t16         if fp32_upcasting:             logger.warning_once(                 "Upcasting patch_pos_embed to fp...

[View in documentation](vision.py_docs.md)

### `with_projection`

Occurrences: 1

Context: ...ptional* returned when model is initialized with `with_projection=True`):             The image embeddings obtained...

[View in documentation](vision.py_docs.md)

