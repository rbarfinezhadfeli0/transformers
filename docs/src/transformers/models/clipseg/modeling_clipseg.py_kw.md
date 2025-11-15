# Keywords: modeling_clipseg.py

**File**: `src/transformers/models/clipseg/modeling_clipseg.py`
**Keywords extracted**: 244

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4...

[View in documentation](modeling_clipseg.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import ModelOutput...

[View in documentation](modeling_clipseg.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...ort requests         >>> from transformers import AutoProcessor, CLIPSegVisionModel          >>> processor = Auto...

[View in documentation](modeling_clipseg.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, CLIPSegTextModel          >>> tokenizer = AutoTo...

[View in documentation](modeling_clipseg.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_clipseg.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 16

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class CLIPSegAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegConfig`

Occurrences: 11

Context: ...ing, torch_int from .configuration_clipseg import CLIPSegConfig, CLIPSegTextConfig, CLIPSegVisionConfig   logger ...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegDecoder`

Occurrences: 3

Context: ...IPSegDecoderOutput`):         The output of the [`CLIPSegDecoder`].     """      loss: Optional[torch.FloatTensor]...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegDecoderLayer`

Occurrences: 2

Context: ...on_model_output=vision_outputs,         )   class CLIPSegDecoderLayer(nn.Module):     """     CLIPSeg decoder layer, wh...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegDecoderOutput`

Occurrences: 4

Context: ...ys()         )   @dataclass @auto_docstring class CLIPSegDecoderOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegEncoder`

Occurrences: 3

Context: ...ltclip.AltCLIPEncoder with AltCLIP->CLIPSeg class CLIPSegEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegEncoderLayer`

Occurrences: 5

Context: ...p.AltCLIPEncoderLayer with AltCLIP->CLIPSeg class CLIPSegEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegForImageSegmentation`

Occurrences: 4

Context: ... and one-shot image segmentation.     """ ) class CLIPSegForImageSegmentation(CLIPSegPreTrainedModel):     config: CLIPSegConfi...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegImageSegmentationOutput`

Occurrences: 2

Context: ...ensor]] = None   @dataclass @auto_docstring class CLIPSegImageSegmentationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegMLP`

Occurrences: 4

Context: ...ip.modeling_clip.CLIPMLP with CLIP->CLIPSeg class CLIPSegMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegModel`

Occurrences: 10

Context: ... std=in_proj_std)         elif isinstance(module, CLIPSegModel):             init.normal_(                 modul...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegOutput`

Occurrences: 4

Context: ...modeling_clip.CLIPOutput with CLIP->CLIPSeg class CLIPSegOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegPreTrainedModel`

Occurrences: 7

Context: ...)          return outputs   @auto_docstring class CLIPSegPreTrainedModel(PreTrainedModel):     config: CLIPSegConfig     b...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegTextEmbeddings`

Occurrences: 4

Context: ..._clip.CLIPTextEmbeddings with CLIP->CLIPSeg class CLIPSegTextEmbeddings(nn.Module):     def __init__(self, config: CLIPSe...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegTextModel`

Occurrences: 7

Context: ...ng the projection layer to the pooled output of [`CLIPSegTextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegTextTransformer`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class CLIPSegTextTransformer(nn.Module):     def __init__(self, config: CLIPSe...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegVisionEmbeddings`

Occurrences: 3

Context: ...           for k in self.keys()         )   class CLIPSegVisionEmbeddings(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegVisionModel`

Occurrences: 9

Context: ...ng the projection layer to the pooled output of [`CLIPSegVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_clipseg.py_docs.md)

### `CLIPSegVisionTransformer`

Occurrences: 3

Context: ...       return_dict=return_dict,         )   class CLIPSegVisionTransformer(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_clipseg.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...port copy import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_clipseg.py_docs.md)

### `FloatTensor`

Occurrences: 45

Context: ...SegOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `retu...

[View in documentation](modeling_clipseg.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_clipseg.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2022 The OpenAI Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_clipseg.py_docs.md)

### `Image`

Occurrences: 2

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_clipseg.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...egAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_clipseg.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_clipseg.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...N_FUNCTIONS, PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non...

[View in documentation](modeling_clipseg.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...    self.config = config         self.layers = nn.ModuleList([CLIPSegEncoderLayer(config) for _ in range(confi...

[View in documentation](modeling_clipseg.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_clipseg.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CLIPSeg model."""  import copy import math from c...

[View in documentation](modeling_clipseg.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ext_config, CLIPSegTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_clipseg.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...e or width != self.image_size):             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_clipseg.py_docs.md)

### `__init__`

Occurrences: 31

Context: ...rs.models.clip.modeling_clip.CLIPVisionEmbeddings.__init__ with CLIP->CLIPSeg     def __init__(self, config:...

[View in documentation](modeling_clipseg.py_docs.md)

### `_create_4d_causal_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare_4d_attention_mask from ...modeling_laye...

[View in documentation](modeling_clipseg.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_clipseg.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_clipseg.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_clipseg.py_docs.md)

### `all_attentions`

Occurrences: 8

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_clipseg.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...eturn_dict: Optional[bool] = True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_clipseg.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_clipseg.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...usal = causal_attention_mask is not None          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_clipseg.py_docs.md)

### `attention_mask`

Occurrences: 44

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_clipseg.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_clipseg.py_docs.md)

### `attn_weights`

Occurrences: 16

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_clipseg.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwarg...

[View in documentation](modeling_clipseg.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: CLIPSegConfig     base_model_prefix = "clip"     input_modalities = ["image", "text"]...

[View in documentation](modeling_clipseg.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ....     text_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtain...

[View in documentation](modeling_clipseg.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging, torch_...

[View in documentation](modeling_clipseg.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_clipseg.py_docs.md)

### `causal_attention_mask`

Occurrences: 21

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_clipseg.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_clipseg.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_clipseg.py_docs.md)

### `clip_loss`

Occurrences: 1

Context: ...opied from transformers.models.clip.modeling_clip.clip_loss with clip->clipseg def clipseg_loss(similarity: t...

[View in documentation](modeling_clipseg.py_docs.md)

### `clipseg_loss`

Occurrences: 2

Context: ...ip.modeling_clip.clip_loss with clip->clipseg def clipseg_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_clipseg.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...h CLIPSeg model."""  import copy import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_clipseg.py_docs.md)

### `conditional_embeddings`

Occurrences: 19

Context: ...        Classification scores for each pixel.     conditional_embeddings (`torch.FloatTensor` of shape `(batch_size, proje...

[View in documentation](modeling_clipseg.py_docs.md)

### `conditional_layer`

Occurrences: 3

Context: ...):         super().__init__(config)          self.conditional_layer = config.conditional_layer          self.film_mul...

[View in documentation](modeling_clipseg.py_docs.md)

### `conditional_pixel_values`

Occurrences: 10

Context: ...ition_ids: Optional[torch.Tensor] = None,         conditional_pixel_values: Optional[torch.Tensor] = None,     ):         if...

[View in documentation](modeling_clipseg.py_docs.md)

### `configuration_clipseg`

Occurrences: 1

Context: ...ut_non_signature_kwargs, logging, torch_int from .configuration_clipseg import CLIPSegConfig, CLIPSegTextConfig, CLIPSegV...

[View in documentation](modeling_clipseg.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...ning/loss%20function/gpu/2021/03/07/CLIP.html def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return...

[View in documentation](modeling_clipseg.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_clipseg.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_clipseg.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...=all_attentions,         )   @auto_docstring(     custom_intro="""     CLIPSeg model with a Transformer-based de...

[View in documentation](modeling_clipseg.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_clipseg.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_clipseg.py_docs.md)

### `decoder_config`

Occurrences: 6

Context: ...ce_dim) for _ in range(depth)]         )          decoder_config = copy.deepcopy(config.vision_config)         dec...

[View in documentation](modeling_clipseg.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 1

Context: ...        decoder_config.intermediate_size = config.decoder_intermediate_size         decoder_config.hidden_act = "relu"       ...

[View in documentation](modeling_clipseg.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...      decoder_config.num_attention_heads = config.decoder_num_attention_heads         decoder_config.intermediate_size = config...

[View in documentation](modeling_clipseg.py_docs.md)

### `decoder_output`

Occurrences: 4

Context: ...    The output of the [`CLIPSegVisionModel`].     decoder_output (`CLIPSegDecoderOutput`):         The output of t...

[View in documentation](modeling_clipseg.py_docs.md)

### `decoder_outputs`

Occurrences: 5

Context: ... the lightweight decoder to predict masks         decoder_outputs = self.decoder(             activations,         ...

[View in documentation](modeling_clipseg.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_clipseg.py_docs.md)

### `embed_dim`

Occurrences: 40

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, embed_dim)`):         Pooled output of the [`CLIPSegVisionM...

[View in documentation](modeling_clipseg.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_clipseg.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_clipseg.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ...ask(attention_mask, hidden_states.dtype)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_clipseg.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_clipseg.py_docs.md)

### `eos_token_id`

Occurrences: 10

Context: ...   # For `pooled_output` computation         self.eos_token_id = config.eos_token_id      @auto_docstring     de...

[View in documentation](modeling_clipseg.py_docs.md)

### `eot_token`

Occurrences: 1

Context: ...          # take features from the eot embedding (eot_token is the highest number in each sequence)          ...

[View in documentation](modeling_clipseg.py_docs.md)

### `extract_layers`

Occurrences: 5

Context: ...ch_size             )          depth = len(config.extract_layers)         self.reduces = nn.ModuleList(           ...

[View in documentation](modeling_clipseg.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_clipseg.py_docs.md)

### `film_add`

Occurrences: 2

Context: ...g.projection_dim, config.reduce_dim)         self.film_add = nn.Linear(config.projection_dim, config.reduce_...

[View in documentation](modeling_clipseg.py_docs.md)

### `film_mul`

Occurrences: 2

Context: ...al_layer = config.conditional_layer          self.film_mul = nn.Linear(config.projection_dim, config.reduce_...

[View in documentation](modeling_clipseg.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging, torch_int from .configuration_clipseg i...

[View in documentation](modeling_clipseg.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...elf.encoder = CLIPSegEncoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_clipseg.py_docs.md)

### `forward`

Occurrences: 16

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_clipseg.py_docs.md)

### `from`

Occurrences: 42

Context: ...yTorch CLIPSeg model."""  import copy import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_clipseg.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...gTextModel          >>> tokenizer = AutoTokenizer.from_pretrained("CIDAS/clipseg-rd64-refined")         >>> model =...

[View in documentation](modeling_clipseg.py_docs.md)

### `get_conditional_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_conditional_embeddings(         self,         batch_size: Optional[int] ...

[View in documentation](modeling_clipseg.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_clipseg.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_clipseg.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...extConfig, CLIPSegVisionConfig   logger = logging.get_logger(__name__)   # contrastive loss function, adapted ...

[View in documentation](modeling_clipseg.py_docs.md)

### `get_text_features`

Occurrences: 3

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_clipseg.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_clipseg.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_clipseg.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_clipseg.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.image_size = config.image_size      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `hidden_states`

Occurrences: 79

Context: ...   logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_clipseg.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_clipseg.py_docs.md)

### `image_embeds`

Occurrences: 14

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_clipseg.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clipseg.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_clipseg.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_clipseg.py_docs.md)

### `image_utils`

Occurrences: 3

Context: ...essor, CLIPSegModel         >>> from transformers.image_utils import load_image          >>> processor = AutoPr...

[View in documentation](modeling_clipseg.py_docs.md)

### `images`

Occurrences: 18

Context: ...ble to use the model on higher resolution         images. This method is also adapted to support torch.jit...

[View in documentation](modeling_clipseg.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_clipseg.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_clipseg.py_docs.md)

### `inference_mode`

Occurrences: 4

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_clipseg.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_clipseg.py_docs.md)

### `initializer_factor`

Occurrences: 6

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, CLIPSegTextEmbeddin...

[View in documentation](modeling_clipseg.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_clipseg.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_clipseg.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ... CLIPSegConfig     base_model_prefix = "clip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_clipseg.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...ueError("You have to specify input_ids")          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_clipseg.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_clipseg.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_clipseg.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 20

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_clipseg.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_clipseg.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_clipseg.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_clipseg.py_docs.md)

### `last_hidden_state`

Occurrences: 26

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_clipseg.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = CLIPSegMLP(config)         se...

[View in documentation](modeling_clipseg.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_clipseg.py_docs.md)

### `load_image`

Occurrences: 6

Context: ...         >>> from transformers.image_utils import load_image          >>> processor = AutoProcessor.from_pretr...

[View in documentation](modeling_clipseg.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_clipseg.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          # Initialize weights and apply final p...

[View in documentation](modeling_clipseg.py_docs.md)

### `logits_per_image`

Occurrences: 9

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_clipseg.py_docs.md)

### `logits_per_text`

Occurrences: 8

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_clipseg.py_docs.md)

### `loss_fn`

Occurrences: 2

Context: ...    labels = labels.to(logits.device)             loss_fn = nn.BCEWithLogitsLoss()             loss = loss_...

[View in documentation](modeling_clipseg.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...rainedModel):     config: CLIPSegVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_clipseg.py_docs.md)

### `math`

Occurrences: 2

Context: ... """PyTorch CLIPSeg model."""  import copy import math from collections.abc import Callable from datacla...

[View in documentation](modeling_clipseg.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_clipseg.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_altclip`

Occurrences: 4

Context: ...tates   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->CLIPSeg class C...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_clip`

Occurrences: 5

Context: ...device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->clipseg def clipseg_loss(sim...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ttention_mask, _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...ddings   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_clipseg.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_clipseg.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_clipseg.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_clipseg.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_clipseg.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_clipseg.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_clipseg.py_docs.md)

### `output_attentions`

Occurrences: 61

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_clipseg.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_clipseg.py_docs.md)

### `output_hidden_states`

Occurrences: 47

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_clipseg.py_docs.md)

### `pad_token_ids`

Occurrences: 1

Context: ... get the first position of `eos_token_id` value (`pad_token_ids` might equal to `eos_token_id`)                 #...

[View in documentation](modeling_clipseg.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_clipseg.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ..._size}*{self.image_size})."             )         patch_embeds = self.patch_embedding(pixel_values)  # shape = [...

[View in documentation](modeling_clipseg.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_clipseg.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_clipseg.py_docs.md)

### `pixel_values`

Occurrences: 20

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=True...

[View in documentation](modeling_clipseg.py_docs.md)

### `pooled_output`

Occurrences: 22

Context: ...Conditional embeddings used for segmentation.     pooled_output (`torch.FloatTensor` of shape `(batch_size, embed...

[View in documentation](modeling_clipseg.py_docs.md)

### `pooler_output`

Occurrences: 8

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_clipseg.py_docs.md)

### `position_embedding`

Occurrences: 13

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_clipseg.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_clipseg.py_docs.md)

### `position_ids`

Occurrences: 28

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_clipseg.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_clipseg.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...elf.encoder = CLIPSegEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_clipseg.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...gs = CLIPSegVisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_clipseg.py_docs.md)

### `projection_dim`

Occurrences: 10

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, projection_dim)`):         Conditional embeddings used for segme...

[View in documentation](modeling_clipseg.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `reduce_dim`

Occurrences: 11

Context: ...ilm_mul = nn.Linear(config.projection_dim, config.reduce_dim)         self.film_add = nn.Linear(config.project...

[View in documentation](modeling_clipseg.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_clipseg.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_clipseg.py_docs.md)

### `return_dict`

Occurrences: 48

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_clipseg.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_clipseg.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_clipseg.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ... self.embed_dim = config.hidden_size         self.self_attn = CLIPSegAttention(config)         self.layer_nor...

[View in documentation](modeling_clipseg.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_clipseg.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_clipseg.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_clipseg.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_clipseg.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_clipseg.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_clipseg.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_clipseg.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_clipseg.py_docs.md)

### `text`

Occurrences: 15

Context: ...s` is `True`):         Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTen...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_config`

Occurrences: 8

Context: ..._init__(config)          if not isinstance(config.text_config, CLIPSegTextConfig):             raise TypeError(...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_embeds`

Occurrences: 15

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_model`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.text_model = CLIPSegTextTransformer(config)         # Initia...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ... the pooled output of [`CLIPSegVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_outputs`

Occurrences: 6

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_clipseg.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modeling_clipseg.py_docs.md)

### `texts`

Occurrences: 5

Context: ...            # compute conditional embeddings from texts             if len(input_ids) != batch_size:     ...

[View in documentation](modeling_clipseg.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_clipseg.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_clipseg.py_docs.md)

### `to_tuple`

Occurrences: 4

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_clipseg.py_docs.md)

### `token_embedding`

Occurrences: 5

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_clipseg.py_docs.md)

### `torch`

Occurrences: 131

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_clipseg.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ..._tuple, filter_out_non_signature_kwargs, logging, torch_int from .configuration_clipseg import CLIPSegConfig,...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers`

Occurrences: 19

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->cl...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.image_utils`

Occurrences: 3

Context: ...port AutoProcessor, CLIPSegModel         >>> from transformers.image_utils import load_image          >>> processor = AutoPr...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoder`

Occurrences: 1

Context: ...         init.zeros_(module.bias)   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->CLIPSeg class CLIPSegEncoder(nn.Mod...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 2

Context: ...tes)         return hidden_states   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->CLIPSeg class CLIPSegEncoderLayer(G...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer.__init__`

Occurrences: 1

Context: ...P, rather than before.     """      # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer.__init__ with AltCLIP->CLIPSeg     def __init__(self, conf...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPVisionTransformer.__init__`

Occurrences: 1

Context: ...egVisionTransformer(nn.Module):     # Copied from transformers.models.altclip.modeling_altclip.AltCLIPVisionTransformer.__init__ with AltCLIP->CLIPSeg     def __init__(self, conf...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->CLIPSeg class CLIPSegMLP(nn.Module):  ...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPOutput`

Occurrences: 1

Context: ... / 2.0   @dataclass @auto_docstring # Copied from transformers.models.clip.modeling_clip.CLIPOutput with CLIP->CLIPSeg class CLIPSegOutput(ModelOutpu...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextEmbeddings`

Occurrences: 1

Context: ...on_ids)         return embeddings   # Copied from transformers.models.clip.modeling_clip.CLIPTextEmbeddings with CLIP->CLIPSeg class CLIPSegTextEmbeddings(nn...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings.__init__`

Occurrences: 1

Context: ...SegVisionEmbeddings(nn.Module):     # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings.__init__ with CLIP->CLIPSeg     def __init__(self, config:...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.clip.modeling_clip.clip_loss`

Occurrences: 1

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->clipseg def clipseg_loss(similarity: t...

[View in documentation](modeling_clipseg.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...ddings          return embeddings   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_clipseg.py_docs.md)

### `transposed_convolution`

Occurrences: 3

Context: ....vision_config.patch_size // 4)              self.transposed_convolution = nn.Sequential(                 nn.Conv2d(config...

[View in documentation](modeling_clipseg.py_docs.md)

### `transposed_kernels`

Occurrences: 5

Context: ...g.use_complex_transposed_convolution:             transposed_kernels = (config.vision_config.patch_size // 4, config.v...

[View in documentation](modeling_clipseg.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_clipseg.py_docs.md)

### `use_complex_transposed_convolution`

Occurrences: 1

Context: ...ection_dim, config.reduce_dim)          if config.use_complex_transposed_convolution:             transposed_kernels = (config.vision_...

[View in documentation](modeling_clipseg.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_clipseg.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clipseg.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ..."             )          if not isinstance(config.vision_config, CLIPSegVisionConfig):             raise TypeErro...

[View in documentation](modeling_clipseg.py_docs.md)

### `vision_embed_dim`

Occurrences: 3

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_clipseg.py_docs.md)

### `vision_model`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.vision_model = CLIPSegVisionTransformer(config)         # Init...

[View in documentation](modeling_clipseg.py_docs.md)

### `vision_model_output`

Occurrences: 8

Context: ...      The output of the [`CLIPSegTextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_clipseg.py_docs.md)

### `vision_outputs`

Occurrences: 22

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_clipseg.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_clipseg.py_docs.md)

### `visual_projection`

Occurrences: 5

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modeling_clipseg.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_clipseg.py_docs.md)

