# Keywords: modeling_groupvit.py

**File**: `src/transformers/models/groupvit/modeling_groupvit.py`
**Keywords extracted**: 284

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4...

[View in documentation](modeling_groupvit.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, GroupViTVisionModel          >>> processor = Aut...

[View in documentation](modeling_groupvit.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_groupvit.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 13

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_groupvit.py_docs.md)

### `CLIPTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import CLIPTokenizer, GroupViTTextModel          >>> tokenizer = CLIPT...

[View in documentation](modeling_groupvit.py_docs.md)

### `FloatTensor`

Occurrences: 29

Context: ...   """     Args:         attentions (`tuple(torch.FloatTensor)`: tuple of attention maps returned by `GroupViTV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTAssignAttention`

Occurrences: 2

Context: ...   x = self.norm_post(x)         return x   class GroupViTAssignAttention(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTAttention`

Occurrences: 4

Context: ...):         super().__init__()         self.attn = GroupViTAttention(config)         self.norm2 = nn.LayerNorm(config....

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTConfig`

Occurrences: 5

Context: ...ng, torch_int from .configuration_groupvit import GroupViTConfig, GroupViTTextConfig, GroupViTVisionConfig   logge...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTCrossAttentionLayer`

Occurrences: 2

Context: ... attn_maps[-1]      return final_grouping   class GroupViTCrossAttentionLayer(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTEncoderLayer`

Occurrences: 4

Context: ...token = None         self.layers = nn.ModuleList([GroupViTEncoderLayer(config) for _ in range(depth)])          if num_g...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTMLP`

Occurrences: 6

Context: ...ze, eps=config.layer_norm_eps)         self.mlp = GroupViTMLP(config)         self.norm_post = nn.LayerNorm(con...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTMixerMLP`

Occurrences: 3

Context: ...r x in assign_mlp_ratio]         self.mlp_inter = GroupViTMixerMLP(config, num_group_token, tokens_dim, num_output_g...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTModel`

Occurrences: 8

Context: ...ct=return_dict,         )   @auto_docstring class GroupViTModel(GroupViTPreTrainedModel):     config: GroupViTCon...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTModelOutput`

Occurrences: 3

Context: ...ens, attention   @dataclass @auto_docstring class GroupViTModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTPatchEmbeddings`

Occurrences: 3

Context: ...           for k in self.keys()         )   class GroupViTPatchEmbeddings(nn.Module):     """     Image to Patch Embedding....

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTPreTrainedModel`

Occurrences: 5

Context: ...)          return outputs   @auto_docstring class GroupViTPreTrainedModel(PreTrainedModel):     config: GroupViTConfig     ...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTStage`

Occurrences: 2

Context: ...ion_embeddings          return embeddings   class GroupViTStage(nn.Module):     """This corresponds to the `Group...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTTextEmbeddings`

Occurrences: 3

Context: ...clip.CLIPTextEmbeddings with CLIP->GroupViT class GroupViTTextEmbeddings(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTTextEncoder`

Occurrences: 2

Context: ...tates, attentions=all_groupings         )   class GroupViTTextEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTTextModel`

Occurrences: 7

Context: ...rojection layer to the pooled output of         [`GroupViTTextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTTextTransformer`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class GroupViTTextTransformer(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTTokenAssign`

Occurrences: 2

Context: ....proj(out)          return out, soft_attn   class GroupViTTokenAssign(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTVisionEmbeddings`

Occurrences: 2

Context: ...atten(2).transpose(1, 2)         return x   class GroupViTVisionEmbeddings(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTVisionEncoder`

Occurrences: 2

Context: ...rmal_(module.fc2.weight, std=in_proj_std)   class GroupViTVisionEncoder(nn.Module):     def __init__(self, config: GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTVisionModel`

Occurrences: 7

Context: ...rojection layer to the pooled output of         [`GroupViTVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupViTVisionTransformer`

Occurrences: 4

Context: ...oatTensor)`: tuple of attention maps returned by `GroupViTVisionTransformer`         hw_shape (`tuple(int)`): height and widt...

[View in documentation](modeling_groupvit.py_docs.md)

### `GroupingLayer`

Occurrences: 1

Context: ...Stage(nn.Module):     """This corresponds to the `GroupingLayer` class in the GroupViT implementation."""      de...

[View in documentation](modeling_groupvit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 NVIDIA and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_groupvit.py_docs.md)

### `Image`

Occurrences: 5

Context: ...s GroupViTPatchEmbeddings(nn.Module):     """     Image to Patch Embedding.     """      def __init__(   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...GroupViTAttention(config)         self.norm2 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_groupvit.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, filter_out_non_signature_kwargs,...

[View in documentation](modeling_groupvit.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ... self.group_token = None         self.layers = nn.ModuleList([GroupViTEncoderLayer(config) for _ in range(dept...

[View in documentation](modeling_groupvit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_groupvit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GroupViT model."""  import collections.abc from d...

[View in documentation](modeling_groupvit.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...xt_config, GroupViTTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_groupvit.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...idth != self.image_size[1]:                 raise ValueError(                     f"Input image size ({height}...

[View in documentation](modeling_groupvit.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...s GroupViTCrossAttentionLayer(nn.Module):     def __init__(self, config: GroupViTVisionConfig):         supe...

[View in documentation](modeling_groupvit.py_docs.md)

### `_create_4d_causal_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare_4d_attention_mask from ...modeling_laye...

[View in documentation](modeling_groupvit.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_groupvit.py_docs.md)

### `_shape`

Occurrences: 6

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_groupvit.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         hidden_size =...

[View in documentation](modeling_groupvit.py_docs.md)

### `align_corner`

Occurrences: 1

Context: ...         align_corners (`bool`, *optional*): the `align_corner` argument for `nn.functional.interpolate`.      R...

[View in documentation](modeling_groupvit.py_docs.md)

### `align_corners`

Occurrences: 5

Context: ...f resize_attention_map(attentions, height, width, align_corners=False):     """     Args:         attentions (`to...

[View in documentation](modeling_groupvit.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_groupvit.py_docs.md)

### `all_groupings`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_groupings = () if output_attentions else None          grou...

[View in documentation](modeling_groupvit.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ot None else self.config.use_return_dict          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_groupvit.py_docs.md)

### `assign_eps`

Occurrences: 3

Context: ...fig.hidden_size, config.hidden_size)         self.assign_eps = config.assign_eps      def get_attn(self, attn,...

[View in documentation](modeling_groupvit.py_docs.md)

### `assign_mlp_ratio`

Occurrences: 6

Context: ...g.hidden_size, eps=config.layer_norm_eps)         assign_mlp_ratio = (             config.assign_mlp_ratio          ...

[View in documentation](modeling_groupvit.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_groupvit.py_docs.md)

### `attention_mask`

Occurrences: 30

Context: ...f shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`): attention mask of size    ...

[View in documentation](modeling_groupvit.py_docs.md)

### `attn_maps`

Occurrences: 3

Context: ... [batch_size, groups, height, width]     """      attn_maps = []     with torch.no_grad():         prev_attn_...

[View in documentation](modeling_groupvit.py_docs.md)

### `attn_masks`

Occurrences: 5

Context: ...rad():         prev_attn_masks = None         for attn_masks in attentions:             # [batch_size, num_gro...

[View in documentation](modeling_groupvit.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_groupvit.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_groupvit.py_docs.md)

### `attn_weights`

Occurrences: 20

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_groupvit.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_groupvit.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, filter_out_non_signature_kwargs, logging, torch_...

[View in documentation](modeling_groupvit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: GroupViTConfig     base_model_prefix = "groupvit"     input_modalities = ["image", "te...

[View in documentation](modeling_groupvit.py_docs.md)

### `batch_size`

Occurrences: 34

Context: ...entions (`torch.Tensor`): attention map of shape [batch_size, groups, feat_height*feat_width]         height (...

[View in documentation](modeling_groupvit.py_docs.md)

### `batch_size_image`

Occurrences: 7

Context: ...on:             # grouped features             # [batch_size_image, num_group, hidden_size]             image_group_...

[View in documentation](modeling_groupvit.py_docs.md)

### `batch_size_text`

Occurrences: 4

Context: ...rue)             # [batch_size_image x num_group, batch_size_text]             logits_per_image_group = torch.matmu...

[View in documentation](modeling_groupvit.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_groupvit.py_docs.md)

### `cat_x`

Occurrences: 4

Context: ..._token = None          x = hidden_states          cat_x = self.concat_x(x, group_token)         for layer...

[View in documentation](modeling_groupvit.py_docs.md)

### `causal_attention_mask`

Occurrences: 16

Context: ...    layer_out = layer(cat_x, attention_mask=None, causal_attention_mask=None)             cat_x = layer_out[0]          x...

[View in documentation](modeling_groupvit.py_docs.md)

### `channels_dim`

Occurrences: 2

Context: ...g.assign_mlp_ratio)         )         tokens_dim, channels_dim = [int(x * config.hidden_size) for x in assign_ml...

[View in documentation](modeling_groupvit.py_docs.md)

### `clip_loss`

Occurrences: 1

Context: ...opied from transformers.models.clip.modeling_clip.clip_loss with clip->groupvit def groupvit_loss(similarity:...

[View in documentation](modeling_groupvit.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...he License. """PyTorch GroupViT model."""  import collections.abc from dataclasses import dataclass from typing imp...

[View in documentation](modeling_groupvit.py_docs.md)

### `concat_x`

Occurrences: 2

Context: ...        else:             return x, None      def concat_x(self, x: torch.Tensor, group_token: Optional[torc...

[View in documentation](modeling_groupvit.py_docs.md)

### `configuration_groupvit`

Occurrences: 1

Context: ...ut_non_signature_kwargs, logging, torch_int from .configuration_groupvit import GroupViTConfig, GroupViTTextConfig, GroupV...

[View in documentation](modeling_groupvit.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...ning/loss%20function/gpu/2021/03/07/CLIP.html def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return...

[View in documentation](modeling_groupvit.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_groupvit.py_docs.md)

### `cur_attn_map`

Occurrences: 2

Context: ...atch_size, num_groups, height, width]             cur_attn_map = resize_attention_map(prev_attn_masks.permute(0,...

[View in documentation](modeling_groupvit.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ..."  import collections.abc from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modeling_groupvit.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...h GroupViT model."""  import collections.abc from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_groupvit.py_docs.md)

### `embed_dim`

Occurrences: 33

Context: ...nt]] = 16,         num_channels: int = 3,         embed_dim: int = 768,     ):         super().__init__()    ...

[View in documentation](modeling_groupvit.py_docs.md)

### `embeddings`

Occurrences: 29

Context: ...hape `(batch_size, output_dim`):         The text embeddings obtained by applying the projection layer to the ...

[View in documentation](modeling_groupvit.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_groupvit.py_docs.md)

### `encoder_hidden_states`

Occurrences: 5

Context: ...       x = query         x = x + self.attn(query, encoder_hidden_states=key)[0]         x = x + self.mlp(self.norm2(x))  ...

[View in documentation](modeling_groupvit.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_groupvit.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ...ask(attention_mask, hidden_states.dtype)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_groupvit.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_groupvit.py_docs.md)

### `eos_token_id`

Occurrences: 10

Context: ...   # For `pooled_output` computation         self.eos_token_id = config.eos_token_id      @auto_docstring     de...

[View in documentation](modeling_groupvit.py_docs.md)

### `eot_token`

Occurrences: 1

Context: ...          # take features from the eot embedding (eot_token is the highest number in each sequence)          ...

[View in documentation](modeling_groupvit.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_groupvit.py_docs.md)

### `feat_height`

Occurrences: 5

Context: ...or`): attention map of shape [batch_size, groups, feat_height*feat_width]         height (`int`): height of the...

[View in documentation](modeling_groupvit.py_docs.md)

### `feat_width`

Occurrences: 5

Context: ...ion map of shape [batch_size, groups, feat_height*feat_width]         height (`int`): height of the output att...

[View in documentation](modeling_groupvit.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...from ...utils import ModelOutput, auto_docstring, filter_out_non_signature_kwargs, logging, torch_int from .configuration_groupvit ...

[View in documentation](modeling_groupvit.py_docs.md)

### `final_grouping`

Occurrences: 2

Context: ...    # [batch_size, num_groups, height, width]     final_grouping = attn_maps[-1]      return final_grouping   clas...

[View in documentation](modeling_groupvit.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...ncoder = GroupViTTextEncoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_groupvit.py_docs.md)

### `flatten_grouping`

Occurrences: 2

Context: ...age, batch_size_text, height x width]             flatten_grouping = grouping.reshape(grouping.shape[0], grouping.sh...

[View in documentation](modeling_groupvit.py_docs.md)

### `forward`

Occurrences: 19

Context: ....hidden_size, eps=config.layer_norm_eps)      def forward(self, query, key):         x = query         x = ...

[View in documentation](modeling_groupvit.py_docs.md)

### `from`

Occurrences: 27

Context: ...yTorch GroupViT model."""  import collections.abc from dataclasses import dataclass from typing import A...

[View in documentation](modeling_groupvit.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...TTextModel          >>> tokenizer = CLIPTokenizer.from_pretrained("nvidia/groupvit-gcc-yfcc")         >>> model = G...

[View in documentation](modeling_groupvit.py_docs.md)

### `get_attn`

Occurrences: 3

Context: ...     self.assign_eps = config.assign_eps      def get_attn(self, attn, gumbel=True, hard=True):         if g...

[View in documentation](modeling_groupvit.py_docs.md)

### `get_grouping_from_attentions`

Occurrences: 2

Context: ...s=align_corners     )     return attentions   def get_grouping_from_attentions(attentions, hw_shape):     """     Args:         ...

[View in documentation](modeling_groupvit.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(self, pixel_values: torch.Tensor) -> torch.FloatT...

[View in documentation](modeling_groupvit.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_groupvit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...xtConfig, GroupViTVisionConfig   logger = logging.get_logger(__name__)   # contrastive loss function, adapted ...

[View in documentation](modeling_groupvit.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_groupvit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...fig.depths))             ]         )         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_groupvit.py_docs.md)

### `group_projector`

Occurrences: 4

Context: ...ken > 0 and num_group_token > 0:             self.group_projector = nn.Sequential(                 nn.LayerNorm(con...

[View in documentation](modeling_groupvit.py_docs.md)

### `group_token`

Occurrences: 15

Context: ...         if num_group_token > 0:             self.group_token = nn.Parameter(torch.zeros(1, num_group_token, co...

[View in documentation](modeling_groupvit.py_docs.md)

### `group_tokens`

Occurrences: 12

Context: ...output_group = num_output_group         # norm on group_tokens         self.norm_tokens = nn.LayerNorm(config.hi...

[View in documentation](modeling_groupvit.py_docs.md)

### `groupvit_loss`

Occurrences: 2

Context: ...p.modeling_clip.clip_loss with clip->groupvit def groupvit_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_groupvit.py_docs.md)

### `gumbel_dist`

Occurrences: 2

Context: ...tps://github.com/pytorch/pytorch/issues/41663     gumbel_dist = torch.distributions.gumbel.Gumbel(         torc...

[View in documentation](modeling_groupvit.py_docs.md)

### `gumbel_softmax`

Occurrences: 2

Context: ... - y_soft.detach() + y_soft      return ret   def gumbel_softmax(logits: torch.Tensor, tau: float = 1, hard: bool ...

[View in documentation](modeling_groupvit.py_docs.md)

### `hard_softmax`

Occurrences: 2

Context: ...   return (caption_loss + image_loss) / 2.0   def hard_softmax(logits: torch.Tensor, dim: int):     y_soft = log...

[View in documentation](modeling_groupvit.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_groupvit.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         hidden_size = hidden_size if hidden_size...

[View in documentation](modeling_groupvit.py_docs.md)

### `hidden_size`

Occurrences: 43

Context: ...(config)         self.norm2 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.mlp = Gr...

[View in documentation](modeling_groupvit.py_docs.md)

### `hidden_states`

Occurrences: 64

Context: ...], dim=1)      def forward(         self,         hidden_states: torch.Tensor,         prev_group_token: Optional...

[View in documentation](modeling_groupvit.py_docs.md)

### `hw_shape`

Occurrences: 3

Context: ...ns   def get_grouping_from_attentions(attentions, hw_shape):     """     Args:         attentions (`tuple(to...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_embeds`

Occurrences: 16

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_group_embeds`

Occurrences: 8

Context: ...h_size_image, num_group, hidden_size]             image_group_embeds = vision_outputs[0]             # [batch_size_ima...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_size`

Occurrences: 16

Context: ...     """      def __init__(         self,         image_size: int = 224,         patch_size: Union[int, tuple[...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_tokens`

Occurrences: 6

Context: ...urn projected_group_tokens      def forward(self, image_tokens, group_tokens):         """         Args:        ...

[View in documentation](modeling_groupvit.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssor, GroupViTModel         >>> from transformers.image_utils import load_image          >>> model = GroupViTMo...

[View in documentation](modeling_groupvit.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_groupvit.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_groupvit.py_docs.md)

### `init_range`

Occurrences: 2

Context: ...e):         """Initialize the weights"""          init_range = self.config.initializer_range         if isinst...

[View in documentation](modeling_groupvit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_groupvit.py_docs.md)

### `initializer_factor`

Occurrences: 3

Context: ...nes_(module.weight)          factor = self.config.initializer_factor         if isinstance(module, GroupViTTextEmbeddi...

[View in documentation](modeling_groupvit.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ... the weights"""          init_range = self.config.initializer_range         if isinstance(module, (nn.Linear, nn.Conv...

[View in documentation](modeling_groupvit.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_groupvit.py_docs.md)

### `input_length`

Occurrences: 1

Context: ...rch.Tensor`): image tokens, of shape [batch_size, input_length, channels]             group_tokens (`torch.Tenso...

[View in documentation](modeling_groupvit.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...pViTConfig     base_model_prefix = "groupvit"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_groupvit.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...ueError("You have to specify input_ids")          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_groupvit.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_groupvit.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...       hidden_size: Optional[int] = None,         intermediate_size: Optional[int] = None,         output_size: Optio...

[View in documentation](modeling_groupvit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 8

Context: ...    def forward(self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = False) -> torch.Tensor:         batch_siz...

[View in documentation](modeling_groupvit.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...tgt_len, embed_dim = hidden_states.size()         is_cross_attention = encoder_hidden_states is not None          # ge...

[View in documentation](modeling_groupvit.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_groupvit.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.k_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_groupvit.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...f.projection = nn.Conv2d(num_channels, embed_dim, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_groupvit.py_docs.md)

### `key_length`

Occurrences: 3

Context: ...uery = self.q_proj(query)          # [batch_size, key_length, channels]         key = self.k_proj(key)        ...

[View in documentation](modeling_groupvit.py_docs.md)

### `key_states`

Occurrences: 6

Context: ....scale         if is_cross_attention:             key_states = self._shape(self.k_proj(encoder_hidden_states),...

[View in documentation](modeling_groupvit.py_docs.md)

### `last_hidden_state`

Occurrences: 27

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_groupvit.py_docs.md)

### `layer_norm_eps`

Occurrences: 12

Context: ...rm2 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.mlp = GroupViTMLP(config)         s...

[View in documentation](modeling_groupvit.py_docs.md)

### `layer_out`

Occurrences: 2

Context: ...en)         for layer in self.layers:             layer_out = layer(cat_x, attention_mask=None, causal_attent...

[View in documentation](modeling_groupvit.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = stage(hidden_states, group_tokens, output_atten...

[View in documentation](modeling_groupvit.py_docs.md)

### `legacy_contiguous_format`

Occurrences: 2

Context: ...rd = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_format).scatter_(dim, index, 1.0)     ret = y_hard - y_s...

[View in documentation](modeling_groupvit.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = GroupViTModel.from_pretraine...

[View in documentation](modeling_groupvit.py_docs.md)

### `logit_scale`

Occurrences: 6

Context: ...rojection_dim, bias=True),         )         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_groupvit.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          # Initialize weights and apply final p...

[View in documentation](modeling_groupvit.py_docs.md)

### `logits_height`

Occurrences: 1

Context: ...Tensor` of shape `(batch_size, config.num_labels, logits_height, logits_width)`):         Classification scores f...

[View in documentation](modeling_groupvit.py_docs.md)

### `logits_per_image`

Occurrences: 10

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_groupvit.py_docs.md)

### `logits_per_image_group`

Occurrences: 4

Context: ...e_image x num_group, batch_size_text]             logits_per_image_group = torch.matmul(image_group_embeds, text_embeds.t(...

[View in documentation](modeling_groupvit.py_docs.md)

### `logits_per_text`

Occurrences: 9

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_groupvit.py_docs.md)

### `logits_width`

Occurrences: 1

Context: ...e `(batch_size, config.num_labels, logits_height, logits_width)`):         Classification scores for each pixel....

[View in documentation](modeling_groupvit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ainedModel):     config: GroupViTVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_groupvit.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_groupvit.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_groupvit.py_docs.md)

### `memory_format`

Occurrences: 2

Context: ...im=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_format).scatter_(dim, ind...

[View in documentation](modeling_groupvit.py_docs.md)

### `mlp_channels`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.mlp_channels = GroupViTMLP(config, config.hidden_size, channel...

[View in documentation](modeling_groupvit.py_docs.md)

### `mlp_inter`

Occurrences: 2

Context: ...den_size) for x in assign_mlp_ratio]         self.mlp_inter = GroupViTMixerMLP(config, num_group_token, token...

[View in documentation](modeling_groupvit.py_docs.md)

### `modeling_altclip`

Occurrences: 1

Context: ...haped   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->GroupViT class ...

[View in documentation](modeling_groupvit.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare...

[View in documentation](modeling_groupvit.py_docs.md)

### `modeling_clip`

Occurrences: 2

Context: ...device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->groupvit def groupvit_loss(s...

[View in documentation](modeling_groupvit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ttention_mask, _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_groupvit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_groupvit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_groupvit.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...ings          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_groupvit.py_docs.md)

### `new_image_tokens`

Occurrences: 6

Context: ...ttn(projected_group_tokens, image_tokens)         new_image_tokens, attention = self.assign(projected_group_tokens, ...

[View in documentation](modeling_groupvit.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_groupvit.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...width]     """      attn_maps = []     with torch.no_grad():         prev_attn_masks = None         for att...

[View in documentation](modeling_groupvit.py_docs.md)

### `norm_new_x`

Occurrences: 2

Context: ...gn = GroupViTAssignAttention(config)         self.norm_new_x = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_groupvit.py_docs.md)

### `norm_post`

Occurrences: 2

Context: ...      self.mlp = GroupViTMLP(config)         self.norm_post = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_groupvit.py_docs.md)

### `norm_post_tokens`

Occurrences: 2

Context: ...token, tokens_dim, num_output_group)         self.norm_post_tokens = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_groupvit.py_docs.md)

### `norm_tokens`

Occurrences: 2

Context: ...group         # norm on group_tokens         self.norm_tokens = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_groupvit.py_docs.md)

### `norm_x`

Occurrences: 2

Context: ....layer_norm_eps)         # norm on x         self.norm_x = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...h_size: Union[int, tuple[int, int]] = 16,         num_channels: int = 3,         embed_dim: int = 768,     ):   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_group`

Occurrences: 5

Context: ...grouped features             # [batch_size_image, num_group, hidden_size]             image_group_embeds = vi...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_group_token`

Occurrences: 15

Context: ... def __init__(self, config: GroupViTVisionConfig, num_group_token, num_output_group):         super().__init__()   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_group_tokens`

Occurrences: 4

Context: ...tokens (torch.Tensor): group tokens, [batch_size, num_group_tokens, channels]          Returns:             projecte...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_groups`

Occurrences: 6

Context: ...n_masks in attentions:             # [batch_size, num_groups, height x width] -> [batch_size, height x width, ...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_heads`

Occurrences: 19

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...`torch.FloatTensor` of shape `(batch_size, config.num_labels, logits_height, logits_width)`):         Classifi...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_output_group`

Occurrences: 8

Context: ...f, config: GroupViTVisionConfig, num_group_token, num_output_group):         super().__init__()         self.num_out...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_output_groups`

Occurrences: 5

Context: ...ojected_group_tokens (torch.Tensor): [batch_size, num_output_groups, channels]         """         # [B, num_output_g...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...        num_patches = embeddings.shape[1]         num_positions = self.position_embeddings.shape[1]          # al...

[View in documentation](modeling_groupvit.py_docs.md)

### `num_prev_group_token`

Occurrences: 4

Context: ...GroupViTVisionConfig,         depth: int,         num_prev_group_token: int,         num_group_token: int,         num_o...

[View in documentation](modeling_groupvit.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_groupvit.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_groupvit.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_groupvit.py_docs.md)

### `output_attentions`

Occurrences: 58

Context: ...oup_token: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Flo...

[View in documentation](modeling_groupvit.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_groupvit.py_docs.md)

### `output_hidden_states`

Occurrences: 47

Context: ...elf,         hidden_states: torch.Tensor,         output_hidden_states: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_groupvit.py_docs.md)

### `output_segmentation`

Occurrences: 8

Context: ...put_hidden_states: Optional[bool] = None,         output_segmentation: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_groupvit.py_docs.md)

### `output_size`

Occurrences: 5

Context: ... intermediate_size: Optional[int] = None,         output_size: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_groupvit.py_docs.md)

### `pad_token_ids`

Occurrences: 1

Context: ... get the first position of `eos_token_id` value (`pad_token_ids` might equal to `eos_token_id`)                 #...

[View in documentation](modeling_groupvit.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...Config):         super().__init__()          self.patch_embeddings = GroupViTPatchEmbeddings(             image_size...

[View in documentation](modeling_groupvit.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...         return self.position_embeddings          patch_pos_embed = self.position_embeddings          dim = embeddi...

[View in documentation](modeling_groupvit.py_docs.md)

### `patch_size`

Occurrences: 18

Context: ...     self,         image_size: int = 224,         patch_size: Union[int, tuple[int, int]] = 16,         num_ch...

[View in documentation](modeling_groupvit.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...ned do not necessarily have the same size as the `pixel_values` passed as inputs. This is         to avoid doing...

[View in documentation](modeling_groupvit.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ...d_dim, eps=config.layer_norm_eps)          # For `pooled_output` computation         self.eos_token_id = config.e...

[View in documentation](modeling_groupvit.py_docs.md)

### `pooler_output`

Occurrences: 6

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_groupvit.py_docs.md)

### `position_embedding`

Occurrences: 4

Context: ...edding(config.vocab_size, embed_dim)         self.position_embedding = nn.Embedding(config.max_position_embeddings, em...

[View in documentation](modeling_groupvit.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches, config...

[View in documentation](modeling_groupvit.py_docs.md)

### `position_ids`

Occurrences: 19

Context: ...ig.max_position_embeddings, embed_dim)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_groupvit.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_groupvit.py_docs.md)

### `pre_assign_attn`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.pre_assign_attn = GroupViTCrossAttentionLayer(config)          se...

[View in documentation](modeling_groupvit.py_docs.md)

### `prev_attn_masks`

Occurrences: 6

Context: ... attn_maps = []     with torch.no_grad():         prev_attn_masks = None         for attn_masks in attentions:     ...

[View in documentation](modeling_groupvit.py_docs.md)

### `prev_group_token`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         prev_group_token: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_groupvit.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...ape(self.v_proj(hidden_states), -1, bsz)          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_groupvit.py_docs.md)

### `project_group_token`

Occurrences: 2

Context: ..._size, channels_dim, config.hidden_size)      def project_group_token(self, group_tokens):         """         Args:   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `projected_group_tokens`

Occurrences: 10

Context: ...p_tokens, channels]          Returns:             projected_group_tokens (torch.Tensor): [batch_size, num_output_groups, c...

[View in documentation](modeling_groupvit.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ision_config = config.vision_config          self.projection_dim = config.projection_dim         self.projection_i...

[View in documentation](modeling_groupvit.py_docs.md)

### `projection_intermediate_dim`

Occurrences: 8

Context: ...ojection_dim = config.projection_dim         self.projection_intermediate_dim = config.projection_intermediate_dim         self...

[View in documentation](modeling_groupvit.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...lf.scale = config.hidden_size**-0.5          self.q_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_groupvit.py_docs.md)

### `query_length`

Occurrences: 2

Context: ... key):         value = key         # [batch_size, query_length, channels]         query = self.q_proj(query)    ...

[View in documentation](modeling_groupvit.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...tes is not None          # get query proj         query_states = self.q_proj(hidden_states) * self.scale        ...

[View in documentation](modeling_groupvit.py_docs.md)

### `raw_attn`

Occurrences: 3

Context: ... # [batch_size, query_length, key_length]         raw_attn = (query @ key.transpose(-2, -1)) * self.scale   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_groupvit.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_groupvit.py_docs.md)

### `resize_attention_map`

Occurrences: 2

Context: ... trick.         ret = y_soft     return ret   def resize_attention_map(attentions, height, width, align_corners=False): ...

[View in documentation](modeling_groupvit.py_docs.md)

### `return_dict`

Occurrences: 40

Context: ...output_attentions: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_groupvit.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_groupvit.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_groupvit.py_docs.md)

### `seg_logits`

Occurrences: 9

Context: ...  logits_per_image = logits_per_text.t()          seg_logits = None         if output_segmentation:           ...

[View in documentation](modeling_groupvit.py_docs.md)

### `segmentation_logits`

Occurrences: 3

Context: ...nts the text-image         similarity scores.     segmentation_logits (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_groupvit.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = GroupViTAttention(config)         self.layer_no...

[View in documentation](modeling_groupvit.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...= self.layernorm(embeddings)          batch_size, seq_len, _ = embeddings.size()          # add positional ...

[View in documentation](modeling_groupvit.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_groupvit.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_groupvit.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_groupvit.py_docs.md)

### `soft_attn`

Occurrences: 2

Context: ...e          attn = self.get_attn(raw_attn)         soft_attn = self.get_attn(raw_attn, gumbel=False, hard=Fals...

[View in documentation](modeling_groupvit.py_docs.md)

### `split_x`

Occurrences: 2

Context: ...     return self.group_token is not None      def split_x(self, x):         if self.with_group_token:      ...

[View in documentation](modeling_groupvit.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_groupvit.py_docs.md)

### `src_len`

Occurrences: 15

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_groupvit.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_groupvit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...vit"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_config`

Occurrences: 7

Context: ..._init__(config)          if not isinstance(config.text_config, GroupViTTextConfig):             raise TypeError...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_embed_dim`

Occurrences: 2

Context: ...= config.projection_intermediate_dim         self.text_embed_dim = text_config.hidden_size         self.vision_emb...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_embeds`

Occurrences: 18

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_model`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.text_model = GroupViTTextTransformer(config)         # Initi...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...ed output of         [`GroupViTVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_outputs`

Occurrences: 7

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_groupvit.py_docs.md)

### `text_projection`

Occurrences: 3

Context: ...rojection_dim, bias=True),         )         self.text_projection = nn.Sequential(             nn.Linear(self.text_...

[View in documentation](modeling_groupvit.py_docs.md)

### `tgt_len`

Occurrences: 20

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_groupvit.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_groupvit.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_groupvit.py_docs.md)

### `token_embedding`

Occurrences: 5

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_groupvit.py_docs.md)

### `tokens_dim`

Occurrences: 2

Context: ...ratio, config.assign_mlp_ratio)         )         tokens_dim, channels_dim = [int(x * config.hidden_size) for ...

[View in documentation](modeling_groupvit.py_docs.md)

### `torch`

Occurrences: 120

Context: ...t Any, Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_groupvit.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...string, filter_out_non_signature_kwargs, logging, torch_int from .configuration_groupvit import GroupViTConfi...

[View in documentation](modeling_groupvit.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->gr...

[View in documentation](modeling_groupvit.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ort AutoProcessor, GroupViTModel         >>> from transformers.image_utils import load_image          >>> model = GroupViTMo...

[View in documentation](modeling_groupvit.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 1

Context: ...ttn_output, attn_weights_reshaped   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->GroupViT class GroupViTEncoderLayer...

[View in documentation](modeling_groupvit.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextEmbeddings`

Occurrences: 1

Context: ...dings)          return embeddings   # Copied from transformers.models.clip.modeling_clip.CLIPTextEmbeddings with CLIP->GroupViT class GroupViTTextEmbeddings(...

[View in documentation](modeling_groupvit.py_docs.md)

### `transformers.models.clip.modeling_clip.clip_loss`

Occurrences: 1

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->groupvit def groupvit_loss(similarity:...

[View in documentation](modeling_groupvit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ctions.abc from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_groupvit.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          all_hidden_states = () if output_hidden_...

[View in documentation](modeling_groupvit.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.v_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_groupvit.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...proj(encoder_hidden_states), -1, bsz)             value_states = self._shape(self.v_proj(encoder_hidden_states),...

[View in documentation](modeling_groupvit.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ..."             )          if not isinstance(config.vision_config, GroupViTVisionConfig):             raise TypeErr...

[View in documentation](modeling_groupvit.py_docs.md)

### `vision_embed_dim`

Occurrences: 2

Context: ..._embed_dim = text_config.hidden_size         self.vision_embed_dim = vision_config.hidden_size          self.text_mo...

[View in documentation](modeling_groupvit.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_model = GroupViTVisionTransformer(config)         # Ini...

[View in documentation](modeling_groupvit.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...     The output of the [`GroupViTTextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_groupvit.py_docs.md)

### `vision_outputs`

Occurrences: 10

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model(p...

[View in documentation](modeling_groupvit.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_groupvit.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...ViTVisionTransformer(vision_config)          self.visual_projection = nn.Sequential(             nn.Linear(self.visio...

[View in documentation](modeling_groupvit.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_groupvit.py_docs.md)

### `with_group_token`

Occurrences: 3

Context: ...elf.group_projector = None      @property     def with_group_token(self):         return self.group_token is not Non...

[View in documentation](modeling_groupvit.py_docs.md)

### `y_hard`

Occurrences: 4

Context: ...     index = y_soft.max(dim, keepdim=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.le...

[View in documentation](modeling_groupvit.py_docs.md)

### `y_soft`

Occurrences: 9

Context: ...hard_softmax(logits: torch.Tensor, dim: int):     y_soft = logits.softmax(dim)     # Straight through.    ...

[View in documentation](modeling_groupvit.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...soft.max(dim, keepdim=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_for...

[View in documentation](modeling_groupvit.py_docs.md)

