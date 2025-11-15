# Keywords: modeling_x_clip.py

**File**: `src/transformers/models/x_clip/modeling_x_clip.py`
**Keywords extracted**: 278

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4...

[View in documentation](modeling_x_clip.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import (     Model...

[View in documentation](modeling_x_clip.py_docs.md)

### `AutoModel`

Occurrences: 6

Context: ...      >>> from transformers import AutoTokenizer, AutoModel          >>> tokenizer = AutoTokenizer.from_pretr...

[View in documentation](modeling_x_clip.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...numpy as np          >>> from transformers import AutoProcessor, XCLIPVisionModel         >>> from huggingface_hu...

[View in documentation](modeling_x_clip.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, XCLIPTextModel          >>> model = XCLIPTextMod...

[View in documentation](modeling_x_clip.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_x_clip.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 17

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_x_clip.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->XCLIP class XCLIPDropPath(nn.Module): ...

[View in documentation](modeling_x_clip.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import copy from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_x_clip.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_x_clip.py_docs.md)

### `CrossFrameCommunicationTransformer`

Occurrences: 1

Context: ...(nn.Module):     """     This corresponds to the `CrossFrameCommunicationTransformer` class in the original implementation.     """   ...

[View in documentation](modeling_x_clip.py_docs.md)

### `CrossFramelAttentionBlock`

Occurrences: 1

Context: ...ntingLayer):     """     This corresponds to the `CrossFramelAttentionBlock` class in the original implementation.     """   ...

[View in documentation](modeling_x_clip.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...LIPOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `retu...

[View in documentation](modeling_x_clip.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_x_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_x_clip.py_docs.md)

### `InputContainer`

Occurrences: 3

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modeling_x_clip.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...IPAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_x_clip.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_x_clip.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...TIONS, PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modeling_x_clip.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...    self.config = config         self.layers = nn.ModuleList([XCLIPEncoderLayer(config) for _ in range(config....

[View in documentation](modeling_x_clip.py_docs.md)

### `MultiframeIntegrationTransformer`

Occurrences: 1

Context: ...(nn.Module):     """     This corresponds to the `MultiframeIntegrationTransformer` class in the original implementation.     """   ...

[View in documentation](modeling_x_clip.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_x_clip.py_docs.md)

### `PromptGeneratorLayer`

Occurrences: 2

Context: ...   x = self.proj_drop(x)         return x   class PromptGeneratorLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch X-CLIP model."""  import copy from collections.ab...

[View in documentation](modeling_x_clip.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ....text_config, XCLIPTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_x_clip.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...e or width != self.image_size):             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_x_clip.py_docs.md)

### `VideoSpecificPrompt`

Occurrences: 1

Context: ...rator(nn.Module):     """This corresponds to the `VideoSpecificPrompt` class in the original implementation."""      de...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPAttention`

Occurrences: 5

Context: ...s()      return attn_output, attn_weights   class XCLIPAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPConfig`

Occurrences: 10

Context: ...   torch_int, ) from .configuration_x_clip import XCLIPConfig, XCLIPTextConfig, XCLIPVisionConfig   logger = lo...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPCrossAttention`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class XCLIPCrossAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPDropPath`

Occurrences: 2

Context: ...modeling_beit.BeitDropPath with Beit->XCLIP class XCLIPDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPEncoder`

Occurrences: 3

Context: ..._altclip.AltCLIPEncoder with AltCLIP->XCLIP class XCLIPEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPEncoderLayer`

Occurrences: 3

Context: ...lip.AltCLIPEncoderLayer with AltCLIP->XCLIP class XCLIPEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPMLP`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class XCLIPMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPModel`

Occurrences: 3

Context: ... std=in_proj_std)         elif isinstance(module, XCLIPModel):             factor = self.config.initializer_fa...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPMultiframeIntegrationTransformer`

Occurrences: 5

Context: ...eModelOutputWithPooling`):         The output of `XCLIPMultiframeIntegrationTransformer` (MIT for short).     """      loss: Optional[tor...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPOutput`

Occurrences: 3

Context: ...ge_loss) / 2.0   @dataclass @auto_docstring class XCLIPOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPPreTrainedModel`

Occurrences: 5

Context: ...)          return outputs   @auto_docstring class XCLIPPreTrainedModel(PreTrainedModel):     config: XCLIPConfig     bas...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPPromptGenerator`

Occurrences: 2

Context: ... self.mlp(self.norm3(x))         return x   class XCLIPPromptGenerator(nn.Module):     """This corresponds to the `Video...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPTextEmbeddings`

Occurrences: 3

Context: ...ng_clip.CLIPTextEmbeddings with CLIP->XCLIP class XCLIPTextEmbeddings(nn.Module):     def __init__(self, config: XCLIPT...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPTextModel`

Occurrences: 7

Context: ...ng the projection layer to the pooled output of [`XCLIPTextModel`].     video_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPTextTransformer`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class XCLIPTextTransformer(nn.Module):     def __init__(self, config: XCLIPT...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPVisionEmbeddings`

Occurrences: 3

Context: ..._clip.CLIPVisionEmbeddings with CLIP->XCLIP class XCLIPVisionEmbeddings(nn.Module):     def __init__(self, config: XCLIPV...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPVisionEncoder`

Occurrences: 2

Context: ...       return_dict=return_dict,         )   class XCLIPVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPVisionEncoderLayer`

Occurrences: 3

Context: ...str:         return f"p={self.drop_prob}"   class XCLIPVisionEncoderLayer(GradientCheckpointingLayer):     """     This cor...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPVisionModel`

Occurrences: 7

Context: ...rojection layer to the pooled output of         [`XCLIPVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_x_clip.py_docs.md)

### `XCLIPVisionTransformer`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class XCLIPVisionTransformer(nn.Module):     """     This corresponds to the `...

[View in documentation](modeling_x_clip.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...P class XCLIPVisionEmbeddings(nn.Module):     def __init__(self, config: XCLIPVisionConfig):         super()...

[View in documentation](modeling_x_clip.py_docs.md)

### `_create_4d_causal_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare_4d_attention_mask from ...modeling_laye...

[View in documentation](modeling_x_clip.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_x_clip.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...ropout(config.prompt_projection_dropout)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_x_clip.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_x_clip.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_x_clip.py_docs.md)

### `all_attentions`

Occurrences: 9

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_x_clip.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_x_clip.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...usal = causal_attention_mask is not None          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_x_clip.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_x_clip.py_docs.md)

### `attn_drop`

Occurrences: 2

Context: ...j = nn.Linear(dim, dim, bias=False)          self.attn_drop = nn.Dropout(config.prompt_attention_dropout)    ...

[View in documentation](modeling_x_clip.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_x_clip.py_docs.md)

### `attn_weights`

Occurrences: 16

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_x_clip.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modeling_x_clip.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: XCLIPConfig     base_model_prefix = "x_clip"     input_modalities = ["image", "text...

[View in documentation](modeling_x_clip.py_docs.md)

### `batch_size`

Occurrences: 38

Context: ....     text_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtain...

[View in documentation](modeling_x_clip.py_docs.md)

### `batch_time`

Occurrences: 2

Context: ...rned tensors for more detail.         """         batch_time, seq_length, hidden_size = hidden_states.size()  ...

[View in documentation](modeling_x_clip.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging...

[View in documentation](modeling_x_clip.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_x_clip.py_docs.md)

### `causal_attention_mask`

Occurrences: 24

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_x_clip.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_x_clip.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_x_clip.py_docs.md)

### `clip_len`

Occurrences: 15

Context: ...n frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''...

[View in documentation](modeling_x_clip.py_docs.md)

### `clip_loss`

Occurrences: 1

Context: ...opied from transformers.models.clip.modeling_clip.clip_loss with clip->x_clip def x_clip_loss(similarity: tor...

[View in documentation](modeling_x_clip.py_docs.md)

### `cls_features`

Occurrences: 4

Context: ...s = self.visual_projection(video_embeds)          cls_features = video_embeds.view(batch_size, num_frames, -1)  ...

[View in documentation](modeling_x_clip.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch X-CLIP model."""  import copy from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_x_clip.py_docs.md)

### `configuration_x_clip`

Occurrences: 1

Context: ...ature_kwargs,     logging,     torch_int, ) from .configuration_x_clip import XCLIPConfig, XCLIPTextConfig, XCLIPVisionC...

[View in documentation](modeling_x_clip.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...ning/loss%20function/gpu/2021/03/07/CLIP.html def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return...

[View in documentation](modeling_x_clip.py_docs.md)

### `converted_len`

Occurrences: 9

Context: ...frame indices         ...     '''         ...     converted_len = int(clip_len * frame_sample_rate)         ...  ...

[View in documentation](modeling_x_clip.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_x_clip.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...   embed_dim = config.projection_dim         self.cross_attn = XCLIPCrossAttention(config)         self.norm1 ...

[View in documentation](modeling_x_clip.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_x_clip.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_x_clip.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt copy from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_x_clip.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_x_clip.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ...g)          self.drop_path = XCLIPDropPath(config.drop_path_rate) if config.drop_path_rate > 0.0 else nn.Identity(...

[View in documentation](modeling_x_clip.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_x_clip.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_x_clip.py_docs.md)

### `eating_spaghetti`

Occurrences: 3

Context: ...   ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >...

[View in documentation](modeling_x_clip.py_docs.md)

### `embed_dim`

Occurrences: 52

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_x_clip.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_x_clip.py_docs.md)

### `encoder_layer`

Occurrences: 4

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_x_clip.py_docs.md)

### `encoder_outputs`

Occurrences: 15

Context: ...ask(attention_mask, hidden_states.dtype)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_x_clip.py_docs.md)

### `encoder_states`

Occurrences: 13

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_x_clip.py_docs.md)

### `end_idx`

Occurrences: 12

Context: ...int(clip_len * frame_sample_rate)         ...     end_idx = np.random.randint(converted_len, seg_len)      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `end_index`

Occurrences: 6

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modeling_x_clip.py_docs.md)

### `eot_token`

Occurrences: 1

Context: ...]         # take features from the eot embedding (eot_token is the highest number in each sequence)         p...

[View in documentation](modeling_x_clip.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_x_clip.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_x_clip.py_docs.md)

### `file_path`

Occurrences: 6

Context: ... of 300 frames (10 seconds at 30 FPS)         >>> file_path = hf_hub_download(         ...     repo_id="niels...

[View in documentation](modeling_x_clip.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...ut,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging,     torch_int, ) from .configuratio...

[View in documentation](modeling_x_clip.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... self.encoder = XCLIPEncoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_x_clip.py_docs.md)

### `forward`

Occurrences: 19

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_x_clip.py_docs.md)

### `frame_sample_rate`

Occurrences: 12

Context: ...           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sa...

[View in documentation](modeling_x_clip.py_docs.md)

### `from`

Occurrences: 37

Context: ...License. """PyTorch X-CLIP model."""  import copy from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_x_clip.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...CLIPTextModel          >>> model = XCLIPTextModel.from_pretrained("microsoft/xclip-base-patch32")         >>> token...

[View in documentation](modeling_x_clip.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_x_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...PTextConfig, XCLIPVisionConfig   logger = logging.get_logger(__name__)   # contrastive loss function, adapted ...

[View in documentation](modeling_x_clip.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: Optional[torch....

[View in documentation](modeling_x_clip.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_video_features(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_x_clip.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_x_clip.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_x_clip.py_docs.md)

### `hf_hub_download`

Occurrences: 6

Context: ...sionModel         >>> from huggingface_hub import hf_hub_download          >>> np.random.seed(0)           >>> def ...

[View in documentation](modeling_x_clip.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_x_clip.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.image_size = config.image_size      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `hidden_states`

Occurrences: 95

Context: ...mbed_dim)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_x_clip.py_docs.md)

### `huggingface_hub`

Occurrences: 3

Context: ... AutoProcessor, XCLIPVisionModel         >>> from huggingface_hub import hf_hub_download          >>> np.random.see...

[View in documentation](modeling_x_clip.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_x_clip.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_x_clip.py_docs.md)

### `img_features`

Occurrences: 10

Context: ... )         video_embeds = mit_outputs[1]          img_features = vision_outputs[0][:, 1:, :]         img_feature...

[View in documentation](modeling_x_clip.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_x_clip.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_x_clip.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_x_clip.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_x_clip.py_docs.md)

### `initializer_factor`

Occurrences: 7

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, XCLIPTextEmbeddings...

[View in documentation](modeling_x_clip.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_x_clip.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_x_clip.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ... XCLIPConfig     base_model_prefix = "x_clip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_x_clip.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...("You have to specify either input_ids")          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_x_clip.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_x_clip.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_x_clip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 11

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_x_clip.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_x_clip.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_x_clip.py_docs.md)

### `k_proj`

Occurrences: 5

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_x_clip.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_x_clip.py_docs.md)

### `key_seq_len`

Occurrences: 3

Context: ..., hidden_size = queries.shape         batch_size, key_seq_len, hidden_size = keys.shape         queries = (    ...

[View in documentation](modeling_x_clip.py_docs.md)

### `last_hidden_state`

Occurrences: 26

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_x_clip.py_docs.md)

### `layer_norm_eps`

Occurrences: 12

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = XCLIPMLP(config)         self...

[View in documentation](modeling_x_clip.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_x_clip.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_x_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          self.prompts_visual_layernorm = nn.Lay...

[View in documentation](modeling_x_clip.py_docs.md)

### `logits_per_text`

Occurrences: 7

Context: ...nts the video-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_x_clip.py_docs.md)

### `logits_per_video`

Occurrences: 10

Context: ...  Contrastive loss for video-text similarity.     logits_per_video (`torch.FloatTensor` of shape `(video_batch_size,...

[View in documentation](modeling_x_clip.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...eTrainedModel):     config: XCLIPVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_x_clip.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_x_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_x_clip.py_docs.md)

### `message_attn`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.message_attn = XCLIPAttention(config)          self.drop_path ...

[View in documentation](modeling_x_clip.py_docs.md)

### `message_fc`

Occurrences: 2

Context: ...self.embed_dim = config.hidden_size          self.message_fc = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `message_ln`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.message_ln = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_config`

Occurrences: 6

Context: ...f.vision_embed_dim, self.projection_dim))         mit_config = copy.copy(vision_config)         mit_config.hid...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_hidden_size`

Occurrences: 1

Context: ...g)         mit_config.hidden_size = vision_config.mit_hidden_size         mit_config.intermediate_size = vision_con...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_intermediate_size`

Occurrences: 1

Context: ...     mit_config.intermediate_size = vision_config.mit_intermediate_size         mit_config.num_hidden_layers = vision_con...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_num_attention_heads`

Occurrences: 1

Context: ...   mit_config.num_attention_heads = vision_config.mit_num_attention_heads         self.mit = XCLIPMultiframeIntegrationTran...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_num_hidden_layers`

Occurrences: 1

Context: ...     mit_config.num_hidden_layers = vision_config.mit_num_hidden_layers         mit_config.num_attention_heads = vision_c...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_output`

Occurrences: 4

Context: ...      The output of the [`XCLIPVisionModel`].     mit_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_x_clip.py_docs.md)

### `mit_outputs`

Occurrences: 5

Context: ..._embeds.view(batch_size, num_frames, -1)          mit_outputs: BaseModelOutputWithPooling = self.mit(cls_featur...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_altclip`

Occurrences: 2

Context: ...tates   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->XCLIP class XCL...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ... outputs   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_clip`

Occurrences: 3

Context: ...device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->x_clip def x_clip_loss(simil...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ttention_mask, _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...ddings   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_x_clip.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_x_clip.py_docs.md)

### `msg_token`

Occurrences: 9

Context: ...atch_size = batch_time // self.num_frames         msg_token = self.message_fc(hidden_states[:, 0, :])        ...

[View in documentation](modeling_x_clip.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_x_clip.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_x_clip.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_frames`

Occurrences: 14

Context: ...PConfig):         super().__init__()         self.num_frames = config.num_frames         self.embed_dim = conf...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_x_clip.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...rt av         >>> import torch         >>> import numpy as np          >>> from transformers import AutoP...

[View in documentation](modeling_x_clip.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_x_clip.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_x_clip.py_docs.md)

### `output_attentions`

Occurrences: 66

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_x_clip.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_x_clip.py_docs.md)

### `output_hidden_states`

Occurrences: 52

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_x_clip.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_x_clip.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_x_clip.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_x_clip.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_x_clip.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_x_clip.py_docs.md)

### `pooled_output`

Occurrences: 12

Context: ...n is the highest number in each sequence)         pooled_output = last_hidden_state[torch.arange(last_hidden_stat...

[View in documentation](modeling_x_clip.py_docs.md)

### `pooler_output`

Occurrences: 7

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_x_clip.py_docs.md)

### `position_embedding`

Occurrences: 16

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_x_clip.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_x_clip.py_docs.md)

### `position_ids`

Occurrences: 22

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_x_clip.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_x_clip.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...encoder = XCLIPVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_x_clip.py_docs.md)

### `pre_layernorm`

Occurrences: 2

Context: ...ings = XCLIPVisionEmbeddings(config)         self.pre_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_x_clip.py_docs.md)

### `proj_drop`

Occurrences: 2

Context: ...     self.proj = nn.Linear(dim, dim)         self.proj_drop = nn.Dropout(config.prompt_projection_dropout)   ...

[View in documentation](modeling_x_clip.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ....prompt_num_attention_heads          dim = config.projection_dim         head_dim = dim // self.num_heads         ...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompt_alpha`

Occurrences: 1

Context: ...pha = nn.Parameter(torch.ones(embed_dim) * config.prompt_alpha)      def forward(self, text, visual):         vi...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompt_attention_dropout`

Occurrences: 2

Context: ...alse)          self.attn_drop = nn.Dropout(config.prompt_attention_dropout)         self.proj = nn.Linear(dim, dim)         ...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompt_hidden_act`

Occurrences: 1

Context: ...ed_dim, embed_dim * 4),             ACT2FN[config.prompt_hidden_act],             nn.Dropout(config.prompt_attention_...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompt_layers`

Occurrences: 1

Context: ...romptGeneratorLayer(config) for _ in range(config.prompt_layers)])         self.alpha = nn.Parameter(torch.ones(e...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompt_num_attention_heads`

Occurrences: 1

Context: ...uper().__init__()         self.num_heads = config.prompt_num_attention_heads          dim = config.projection_dim         head...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompt_projection_dropout`

Occurrences: 1

Context: ..., dim)         self.proj_drop = nn.Dropout(config.prompt_projection_dropout)      def _shape(self, tensor: torch.Tensor, seq_...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompts_generator`

Occurrences: 2

Context: ...eIntegrationTransformer(mit_config)          self.prompts_generator = XCLIPPromptGenerator(config)          # Initial...

[View in documentation](modeling_x_clip.py_docs.md)

### `prompts_visual_layernorm`

Occurrences: 2

Context: ...elf.config.logit_scale_init_value))          self.prompts_visual_layernorm = nn.LayerNorm(self.vision_embed_dim, eps=config....

[View in documentation](modeling_x_clip.py_docs.md)

### `prompts_visual_projection`

Occurrences: 3

Context: ...or,             )             init.normal_(module.prompts_visual_projection, mean=0.0, std=module.vision_embed_dim**-0.5 * fa...

[View in documentation](modeling_x_clip.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `query_seq_len`

Occurrences: 3

Context: ...pe: Batch x Time x Channel"""         batch_size, query_seq_len, hidden_size = queries.shape         batch_size, ...

[View in documentation](modeling_x_clip.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_x_clip.py_docs.md)

### `read_video_pyav`

Occurrences: 6

Context: ...          >>> np.random.seed(0)           >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modeling_x_clip.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_x_clip.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ... >>> file_path = hf_hub_download(         ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.m...

[View in documentation](modeling_x_clip.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...lsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >>> container = a...

[View in documentation](modeling_x_clip.py_docs.md)

### `return_dict`

Occurrences: 46

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_x_clip.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for video-t...

[View in documentation](modeling_x_clip.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_x_clip.py_docs.md)

### `sample_frame_indices`

Occurrences: 6

Context: ...rmat="rgb24") for x in frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         .....

[View in documentation](modeling_x_clip.py_docs.md)

### `seg_len`

Occurrences: 12

Context: ...sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sample a gi...

[View in documentation](modeling_x_clip.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ... self.embed_dim = config.hidden_size         self.self_attn = XCLIPAttention(config)         self.layer_norm1...

[View in documentation](modeling_x_clip.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_x_clip.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_x_clip.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):                 Causal mask for t...

[View in documentation](modeling_x_clip.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_x_clip.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_x_clip.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_x_clip.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...ch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_x_clip.py_docs.md)

### `start_idx`

Occurrences: 9

Context: ...m.randint(converted_len, seg_len)         ...     start_idx = end_idx - converted_len         ...     indices...

[View in documentation](modeling_x_clip.py_docs.md)

### `start_index`

Occurrences: 6

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modeling_x_clip.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_x_clip.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(video_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...  self.norm1 = nn.LayerNorm(embed_dim, eps=config.text_config.layer_norm_eps)         self.norm3 = nn.LayerNorm...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * factor,             )             init.no...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_embeds`

Occurrences: 20

Context: ...ed dot product scores between `video_embeds` and `text_embeds`. This represents the video-text         similari...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_model`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.text_model = XCLIPTextTransformer(config)         # Initiali...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...ooled output of         [`XCLIPVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_outputs`

Occurrences: 6

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_x_clip.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modeling_x_clip.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_x_clip.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_x_clip.py_docs.md)

### `to_ndarray`

Occurrences: 3

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])           >>> d...

[View in documentation](modeling_x_clip.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_x_clip.py_docs.md)

### `token_embedding`

Occurrences: 5

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_x_clip.py_docs.md)

### `torch`

Occurrences: 109

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_x_clip.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...filter_out_non_signature_kwargs,     logging,     torch_int, ) from .configuration_x_clip import XCLIPConfig,...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->x_...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoder`

Occurrences: 1

Context: ...         init.zeros_(module.bias)   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->XCLIP class XCLIPEncoder(nn.Module)...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->XCLIP class XCLIPEncoderLayer(Gradi...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->XCLIP class XCLIPDropPath(nn.Module): ...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextEmbeddings`

Occurrences: 1

Context: ...on_ids)         return embeddings   # Copied from transformers.models.clip.modeling_clip.CLIPTextEmbeddings with CLIP->XCLIP class XCLIPTextEmbeddings(nn.Mod...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings`

Occurrences: 1

Context: ...   for k in self.keys()         )   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->XCLIP class XCLIPVisionEmbeddings(nn.M...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.clip.modeling_clip.clip_loss`

Occurrences: 1

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->x_clip def x_clip_loss(similarity: tor...

[View in documentation](modeling_x_clip.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...ddings          return embeddings   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_x_clip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_x_clip.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_x_clip.py_docs.md)

### `v_proj`

Occurrences: 5

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_x_clip.py_docs.md)

### `video_batch_size`

Occurrences: 2

Context: ... logits_per_video (`torch.FloatTensor` of shape `(video_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_x_clip.py_docs.md)

### `video_embeds`

Occurrences: 23

Context: ...):         The scaled dot product scores between `video_embeds` and `text_embeds`. This represents the video-tex...

[View in documentation](modeling_x_clip.py_docs.md)

### `video_features`

Occurrences: 2

Context: ...Tensor:         r"""         Returns:             video_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_x_clip.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...lf.layernorm = nn.LayerNorm(embed_dim, eps=config.vision_config.layer_norm_eps)         self.decoder = nn.ModuleL...

[View in documentation](modeling_x_clip.py_docs.md)

### `vision_embed_dim`

Occurrences: 6

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * factor,             )             init.no...

[View in documentation](modeling_x_clip.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_model = XCLIPVisionTransformer(config)         # Initia...

[View in documentation](modeling_x_clip.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...        The output of the [`XCLIPTextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_x_clip.py_docs.md)

### `vision_outputs`

Occurrences: 7

Context: ...reshape(-1, num_channels, height, width)          vision_outputs: BaseModelOutputWithPooling = self.vision_model(p...

[View in documentation](modeling_x_clip.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_x_clip.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modeling_x_clip.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_x_clip.py_docs.md)

### `x_clip`

Occurrences: 2

Context: ...rs.models.clip.modeling_clip.clip_loss with clip->x_clip def x_clip_loss(similarity: torch.Tensor) -> torc...

[View in documentation](modeling_x_clip.py_docs.md)

### `x_clip_loss`

Occurrences: 2

Context: ...lip.modeling_clip.clip_loss with clip->x_clip def x_clip_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_x_clip.py_docs.md)

