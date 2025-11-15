# Keywords: modeling_vit_mae.py

**File**: `src/transformers/models/vit_mae/modeling_vit_mae.py`
**Keywords extracted**: 212

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, ViTMAEModel         >>> from PIL import Image   ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_vit_mae.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from copy import deepcopy from dataclasses import...

[View in documentation](modeling_vit_mae.py_docs.md)

### `FloatTensor`

Occurrences: 31

Context: ...delOutput(ModelOutput):     r"""     mask (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_vit_mae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 Facebook AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vit_mae.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rocessor, ViTMAEModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_vit_mae.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...1) and which are not (0).     ids_restore (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, tor...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([ViTMAELayer(config) for _ in range(config.num_hi...

[View in documentation](modeling_vit_mae.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...m dataclasses import dataclass from typing import Optional  import numpy as np import torch from torch impor...

[View in documentation](modeling_vit_mae.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_vit_mae.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViT MAE (masked autoencoder) model."""  import co...

[View in documentation](modeling_vit_mae.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_vit_mae.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ..., grid):     if embed_dim % 2 != 0:         raise ValueError("embed_dim must be even")      # use half of dime...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEAttention`

Occurrences: 2

Context: ....modeling_vit.ViTAttention with ViT->ViTMAE class ViTMAEAttention(nn.Module):     def __init__(self, config: ViTMAE...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEConfig`

Occurrences: 11

Context: ...k_model_inputs from .configuration_vit_mae import ViTMAEConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEDecoder`

Occurrences: 4

Context: ...uto_docstring(     custom_intro="""     Class for ViTMAEDecoder's outputs, with potential hidden states and atten...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEDecoderOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class ViTMAEDecoderOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEEmbeddings`

Occurrences: 3

Context: ...mb_cos], axis=1)  # (M, D)     return emb   class ViTMAEEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEEncoder`

Occurrences: 2

Context: ...it.modeling_vit.ViTEncoder with ViT->ViTMAE class ViTMAEEncoder(nn.Module):     def __init__(self, config: ViTMAE...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEForPreTraining`

Occurrences: 5

Context: ...uto_docstring(     custom_intro="""     Class for ViTMAEForPreTraining's outputs, with potential hidden states and atten...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEForPreTrainingOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class ViTMAEForPreTrainingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEIntermediate`

Occurrences: 2

Context: ...it.modeling_vit.ViTIntermediate ViT->ViTMAE class ViTMAEIntermediate(nn.Module):     def __init__(self, config: ViTMAE...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAELayer`

Occurrences: 6

Context: ...    """     The residual connection is defined in ViTMAELayer instead of here (as is the case with other models...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEModel`

Occurrences: 6

Context: ...uto_docstring(     custom_intro="""     Class for ViTMAEModel's outputs, with potential hidden states and atten...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEModelOutput`

Occurrences: 4

Context: ...ial hidden states and attentions.     """ ) class ViTMAEModelOutput(ModelOutput):     r"""     mask (`torch.FloatTens...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEOutput`

Occurrences: 2

Context: ...dels.vit.modeling_vit.ViTOutput ViT->ViTMAE class ViTMAEOutput(nn.Module):     def __init__(self, config: ViTMAE...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEPatchEmbeddings`

Occurrences: 2

Context: ...fig.hidden_size))         self.patch_embeddings = ViTMAEPatchEmbeddings(config)         self.num_patches = self.patch_emb...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAEPreTrainedModel`

Occurrences: 4

Context: ...dden_state=hidden_states)   @auto_docstring class ViTMAEPreTrainedModel(PreTrainedModel):     config: ViTMAEConfig     ba...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAESelfAttention`

Occurrences: 3

Context: ...t.modeling_vit.ViTSelfAttention ViT->ViTMAE class ViTMAESelfAttention(nn.Module):     def __init__(self, config: ViTMAE...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ViTMAESelfOutput`

Occurrences: 2

Context: ...modeling_vit.ViTSelfOutput with ViT->ViTMAE class ViTMAESelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vit_mae.py_docs.md)

### `__init__`

Occurrences: 24

Context: ... position and patch embeddings.      """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_vit_mae.py_docs.md)

### `add_cls_token`

Occurrences: 5

Context: ...def get_2d_sincos_pos_embed(embed_dim, grid_size, add_cls_token=False):     """     Create 2D sin/cos positional ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_vit_mae.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_vit_mae.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_vit_mae.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: ViTMAEConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `batch_size`

Occurrences: 33

Context: ...    r"""     mask (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Tensor indicating wh...

[View in documentation](modeling_vit_mae.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vit_mae i...

[View in documentation](modeling_vit_mae.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...nt from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vit_mae import ViTMAEConfig  ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...EConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_vit_mae.py_docs.md)

### `class_pos_embed`

Occurrences: 4

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_vit_mae.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...config):         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vit_mae.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...cls_token + position_embeddings[:, :1, :]         cls_tokens = cls_token.expand(embeddings.shape[0], -1, -1)  ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...ch ViT MAE (masked autoencoder) model."""  import collections.abc from collections.abc import Callable from copy im...

[View in documentation](modeling_vit_mae.py_docs.md)

### `configuration_vit_mae`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_vit_mae import ViTMAEConfig   logger = logging.get_logger...

[View in documentation](modeling_vit_mae.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_vit_mae.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Class for ViTMAEModel's outputs, with pot...

[View in documentation](modeling_vit_mae.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...from copy import deepcopy from dataclasses import dataclass from typing import Optional  import numpy as np i...

[View in documentation](modeling_vit_mae.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...bc import Callable from copy import deepcopy from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_config`

Occurrences: 7

Context: ...lse         )  # fixed sin-cos embedding          decoder_config = deepcopy(config)         decoder_config.hidden_...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_embed`

Occurrences: 2

Context: ...es: int):         super().__init__()         self.decoder_embed = nn.Linear(config.hidden_size, config.decoder_hi...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_hidden_size`

Occurrences: 6

Context: ...oder_embed = nn.Linear(config.hidden_size, config.decoder_hidden_size, bias=True)         self.mask_token = nn.Paramete...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 1

Context: ...        decoder_config.intermediate_size = config.decoder_intermediate_size         self.decoder_layers = nn.ModuleList(     ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...e = config.decoder_intermediate_size         self.decoder_layers = nn.ModuleList(             [ViTMAELayer(decoder...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_norm`

Occurrences: 2

Context: ...coder_num_hidden_layers)]         )          self.decoder_norm = nn.LayerNorm(config.decoder_hidden_size, eps=co...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...      decoder_config.num_attention_heads = config.decoder_num_attention_heads         decoder_config.intermediate_size = config...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 2

Context: ...        decoder_config.num_hidden_layers = config.decoder_num_hidden_layers         decoder_config.num_attention_heads = conf...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_outputs`

Occurrences: 2

Context: ....ids_restore         mask = outputs.mask          decoder_outputs: ViTMAEDecoderOutput = self.decoder(             ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_pos_embed`

Occurrences: 13

Context: ...module.mask_token)             init.zeros_(module.decoder_pos_embed)   @auto_docstring class ViTMAEModel(ViTMAEPreTra...

[View in documentation](modeling_vit_mae.py_docs.md)

### `decoder_pred`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.decoder_pred = nn.Linear(             config.decoder_hidden_si...

[View in documentation](modeling_vit_mae.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... collections.abc import Callable from copy import deepcopy from dataclasses import dataclass from typing imp...

[View in documentation](modeling_vit_mae.py_docs.md)

### `dimension`

Occurrences: 7

Context: ...         embed_dim (`int`):             Embedding dimension.         grid_size (`int`):             The grid ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_vit_mae.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vit_mae.py_docs.md)

### `emb_cos`

Occurrences: 2

Context: ...roduct      emb_sin = np.sin(out)  # (M, D/2)     emb_cos = np.cos(out)  # (M, D/2)      emb = np.concatena...

[View in documentation](modeling_vit_mae.py_docs.md)

### `emb_h`

Occurrences: 2

Context: ...    # use half of dimensions to encode grid_h     emb_h = get_1d_sincos_pos_embed_from_grid(embed_dim // ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `emb_sin`

Occurrences: 2

Context: ...>md", pos, omega)  # (M, D/2), outer product      emb_sin = np.sin(out)  # (M, D/2)     emb_cos = np.cos(ou...

[View in documentation](modeling_vit_mae.py_docs.md)

### `emb_w`

Occurrences: 2

Context: ...m_grid(embed_dim // 2, grid[0])  # (H*W, D/2)     emb_w = get_1d_sincos_pos_embed_from_grid(embed_dim // ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `embed_dim`

Occurrences: 17

Context: ...loatTensor]] = None   def get_2d_sincos_pos_embed(embed_dim, grid_size, add_cls_token=False):     """     Cre...

[View in documentation](modeling_vit_mae.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output, mask, ids_restore = self.embeddings(            ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `embeddings_positions`

Occurrences: 2

Context: ... we later append it without interpolation         embeddings_positions = embeddings.shape[1] - 1          # Separation o...

[View in documentation](modeling_vit_mae.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_vit_mae.py_docs.md)

### `forward`

Occurrences: 14

Context: ...urn sequence_unmasked, mask, ids_restore      def forward(self, pixel_values, noise=None, interpolate_pos_e...

[View in documentation](modeling_vit_mae.py_docs.md)

### `forward_loss`

Occurrences: 2

Context: ...e,         )         return pixel_values      def forward_loss(self, pixel_values, pred, mask, interpolate_pos_e...

[View in documentation](modeling_vit_mae.py_docs.md)

### `from`

Occurrences: 29

Context: ...ed autoencoder) model."""  import collections.abc from collections.abc import Callable from copy import ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...       init.copy_(self.position_embeddings, torch.from_numpy(pos_embed).float().unsqueeze(0))          # initi...

[View in documentation](modeling_vit_mae.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/vit-mae-base")         >>> model = ViTM...

[View in documentation](modeling_vit_mae.py_docs.md)

### `get_1d_sincos_pos_embed_from_grid`

Occurrences: 3

Context: ...e half of dimensions to encode grid_h     emb_h = get_1d_sincos_pos_embed_from_grid(embed_dim // 2, grid[0])  # (H*W, D/2)     emb_w ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `get_2d_sincos_pos_embed`

Occurrences: 3

Context: ...: Optional[tuple[torch.FloatTensor]] = None   def get_2d_sincos_pos_embed(embed_dim, grid_size, add_cls_token=False):     "...

[View in documentation](modeling_vit_mae.py_docs.md)

### `get_2d_sincos_pos_embed_from_grid`

Occurrences: 2

Context: ...ape([2, 1, grid_size, grid_size])     pos_embed = get_2d_sincos_pos_embed_from_grid(embed_dim, grid)     if add_cls_token:         po...

[View in documentation](modeling_vit_mae.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_vit_mae.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_vit_mae import ViTMAEConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_vit_mae.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_vit_mae.py_docs.md)

### `grid_h`

Occurrences: 3

Context: ...with or without classification token)     """     grid_h = np.arange(grid_size, dtype=np.float32)     grid...

[View in documentation](modeling_vit_mae.py_docs.md)

### `grid_size`

Occurrences: 10

Context: ...] = None   def get_2d_sincos_pos_embed(embed_dim, grid_size, add_cls_token=False):     """     Create 2D sin/...

[View in documentation](modeling_vit_mae.py_docs.md)

### `grid_w`

Occurrences: 2

Context: ...id_h = np.arange(grid_size, dtype=np.float32)     grid_w = np.arange(grid_size, dtype=np.float32)     grid...

[View in documentation](modeling_vit_mae.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_vit_mae.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_vit_mae.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_size))         self.patch_embeddings = ViTMAEPatchEmbe...

[View in documentation](modeling_vit_mae.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...ds_restore: Optional[torch.LongTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_vit_mae.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ids_keep`

Occurrences: 2

Context: ....device)          # keep the first subset         ids_keep = ids_shuffle[:, :len_keep]         sequence_unma...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ids_restore`

Occurrences: 22

Context: ...patches are masked (1) and which are not (0).     ids_restore (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_vit_mae.py_docs.md)

### `ids_shuffle`

Occurrences: 3

Context: ... 1]          # sort noise for each sample         ids_shuffle = torch.argsort(noise, dim=1).to(sequence.device)...

[View in documentation](modeling_vit_mae.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("facebook/vi...

[View in documentation](modeling_vit_mae.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_vit_mae.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vit_mae.py_docs.md)

### `initialize_weights`

Occurrences: 4

Context: ....patch_size         self.config = config      def initialize_weights(self):         if getattr(self.patch_embeddings.p...

[View in documentation](modeling_vit_mae.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...     init.normal_(self.cls_token, std=self.config.initializer_range)      # Copied from transformers.models.vit.model...

[View in documentation](modeling_vit_mae.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vit_mae.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vit_mae.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 32

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vit_mae.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_vit_mae.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_vit_mae.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_vit_mae.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...ex of the (shuffled) masked patches.     """      last_hidden_state: Optional[torch.FloatTensor] = None     mask: Opt...

[View in documentation](modeling_vit_mae.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...        >>> outputs = model(**inputs)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_vit_mae.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_vit_mae.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_vit_mae.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit_mae.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...  self.output = ViTMAEOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit_mae.py_docs.md)

### `len_keep`

Occurrences: 3

Context: ...ch_size, seq_length, dim = sequence.shape         len_keep = int(seq_length * (1 - self.config.mask_ratio)) ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...g: ViTMAEConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `mask_ratio`

Occurrences: 2

Context: ...     len_keep = int(seq_length * (1 - self.config.mask_ratio))          if noise is None:             noise = ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...e, ViTMAEDecoder):             init.zeros_(module.mask_token)             init.zeros_(module.decoder_pos_embed...

[View in documentation](modeling_vit_mae.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ...         # Append mask tokens to sequence         mask_tokens = self.mask_token.repeat(x.shape[0], ids_restore....

[View in documentation](modeling_vit_mae.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...return x   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_vit_mae.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vit_mae.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_vit_mae.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_vit_mae.py_docs.md)

### `modeling_vit`

Occurrences: 8

Context: ...range)      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_vit_mae.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vit_mae.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_vit_mae.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_vit_mae.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_vit_mae.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...tentions": ViTMAESelfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_vit_mae.py_docs.md)

### `norm_pix_loss`

Occurrences: 1

Context: ...=interpolate_pos_encoding)         if self.config.norm_pix_loss:             mean = target.mean(dim=-1, keepdim=T...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_channels`

Occurrences: 29

Context: ... `(batch_size, sequence_length, patch_size ** 2 * num_channels)`):         Pixel reconstruction logits.     """ ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...leList([ViTMAELayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_patches`

Occurrences: 20

Context: ...ings = ViTMAEPatchEmbeddings(config)         self.num_patches = self.patch_embeddings.num_patches         # fix...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_patches_h`

Occurrences: 8

Context: ...       batch_size = pixel_values.shape[0]         num_patches_h = pixel_values.shape[2] // patch_size         num...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_patches_w`

Occurrences: 8

Context: ...s_h = pixel_values.shape[2] // patch_size         num_patches_w = pixel_values.shape[3] // patch_size         pat...

[View in documentation](modeling_vit_mae.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort dataclass from typing import Optional  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_vit_mae.py_docs.md)

### `original_height`

Occurrences: 2

Context: ...e_size, self.config.image_size)         )         original_height, original_width = original_image_size         num...

[View in documentation](modeling_vit_mae.py_docs.md)

### `original_image_size`

Occurrences: 6

Context: ...    def unpatchify(self, patchified_pixel_values, original_image_size: Optional[tuple[int, int]] = None):         """  ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `original_width`

Occurrences: 2

Context: ...ig.image_size)         )         original_height, original_width = original_image_size         num_patches_h = ori...

[View in documentation](modeling_vit_mae.py_docs.md)

### `patch_embeddings`

Occurrences: 9

Context: ...rch.zeros(1, 1, config.hidden_size))         self.patch_embeddings = ViTMAEPatchEmbeddings(config)         self.num_...

[View in documentation](modeling_vit_mae.py_docs.md)

### `patch_pos_embed`

Occurrences: 21

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `patch_size`

Occurrences: 41

Context: ...atTensor` of shape `(batch_size, sequence_length, patch_size ** 2 * num_channels)`):         Pixel reconstruct...

[View in documentation](modeling_vit_mae.py_docs.md)

### `patchified_pixel_values`

Occurrences: 16

Context: ...s_w = pixel_values.shape[3] // patch_size         patchified_pixel_values = pixel_values.reshape(             batch_size, n...

[View in documentation](modeling_vit_mae.py_docs.md)

### `patchify`

Occurrences: 3

Context: ...urn self.vit.embeddings.patch_embeddings      def patchify(self, pixel_values, interpolate_pos_encoding: boo...

[View in documentation](modeling_vit_mae.py_docs.md)

### `pixel_values`

Occurrences: 30

Context: ...nmasked, mask, ids_restore      def forward(self, pixel_values, noise=None, interpolate_pos_encoding: bool = Fal...

[View in documentation](modeling_vit_mae.py_docs.md)

### `pos_embed`

Occurrences: 6

Context: ... = grid.reshape([2, 1, grid_size, grid_size])     pos_embed = get_2d_sincos_pos_embed_from_grid(embed_dim, gr...

[View in documentation](modeling_vit_mae.py_docs.md)

### `position_embeddings`

Occurrences: 12

Context: ...es         # fixed sin-cos embedding         self.position_embeddings = nn.Parameter(             torch.zeros(1, self.n...

[View in documentation](modeling_vit_mae.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_vit_mae.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_vit_mae.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vit_mae.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vit_mae.py_docs.md)

### `random_masking`

Occurrences: 2

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def random_masking(self, sequence, noise=None):         """         ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_vit_mae.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ros(1, self.num_patches + 1, config.hidden_size), requires_grad=False         )         self.patch_size = config....

[View in documentation](modeling_vit_mae.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_vit_mae.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ViTMAEAttention(conf...

[View in documentation](modeling_vit_mae.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...e reproducibility         """         batch_size, seq_length, dim = sequence.shape         len_keep = int(seq_...

[View in documentation](modeling_vit_mae.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ... mask (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Tensor indicating which patches are m...

[View in documentation](modeling_vit_mae.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...elOutput = self.encoder(embedding_output)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_vit_mae.py_docs.md)

### `sequence_unmasked`

Occurrences: 2

Context: ...     ids_keep = ids_shuffle[:, :len_keep]         sequence_unmasked = torch.gather(sequence, dim=1, index=ids_keep.un...

[View in documentation](modeling_vit_mae.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_vit_mae.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _supports_sdpa = True     _supports_fl...

[View in documentation](modeling_vit_mae.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `token`

Occurrences: 10

Context: ...     Whether or not to add a classification (CLS) token.      Returns:         (`torch.FloatTensor` of sh...

[View in documentation](modeling_vit_mae.py_docs.md)

### `torch`

Occurrences: 91

Context: ...typing import Optional  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vit_mae.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...put, TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...self.config.initializer_range)      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ....transpose(1, 2)         return x   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->ViTMAE class ViTMAEAttention(nn.Module)...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...self.config.initializer_range)      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEncoder`

Occurrences: 1

Context: ...tes)          return layer_output   # Copied from transformers.models.vit.modeling_vit.ViTEncoder with ViT->ViTMAE class ViTMAEEncoder(nn.Module): ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate ViT->ViTMAE class ViTMAEIntermediate(nn.Module): ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViT->ViTMAE,VIT->VITMAE class ViTMAELayer(Gr...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput ViT->ViTMAE class ViTMAEOutput(nn.Module):     de...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention ViT->ViTMAE class ViTMAESelfAttention(nn.Module):...

[View in documentation](modeling_vit_mae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->ViTMAE class ViTMAESelfOutput(nn.Module...

[View in documentation](modeling_vit_mae.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...form_(w.view([w.shape[0], -1]))          # timm's trunc_normal_(std=.02) is effectively normal_(std=0.02) as cuto...

[View in documentation](modeling_vit_mae.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_vit_mae.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t deepcopy from dataclasses import dataclass from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_vit_mae.py_docs.md)

### `unpatchify`

Occurrences: 2

Context: ...)         return patchified_pixel_values      def unpatchify(self, patchified_pixel_values, original_image_siz...

[View in documentation](modeling_vit_mae.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vit_mae.py_docs.md)

### `vision_transformer`

Occurrences: 3

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_vit_mae.py_docs.md)

### `xavier_uniform_`

Occurrences: 1

Context: ...f.patch_embeddings.projection.weight         init.xavier_uniform_(w.view([w.shape[0], -1]))          # timm's trunc...

[View in documentation](modeling_vit_mae.py_docs.md)

