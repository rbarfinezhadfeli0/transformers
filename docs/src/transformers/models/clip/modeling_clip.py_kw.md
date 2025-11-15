# Keywords: modeling_clip.py

**File**: `src/transformers/models/clip/modeling_clip.py`
**Keywords extracted**: 214

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_clip.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_clip.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...ort requests         >>> from transformers import AutoProcessor, CLIPVisionModel          >>> model = CLIPVisionM...

[View in documentation](modeling_clip.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoTokenizer, CLIPTextModel          >>> model = CLIPTextModel...

[View in documentation](modeling_clip.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_clip.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 18

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_clip.py_docs.md)

### `CLIP`

Occurrences: 5

Context: ...s and # limitations under the License. """PyTorch CLIP model."""  from collections.abc import Callable f...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPAttention`

Occurrences: 4

Context: ...us()     return attn_output, attn_weights   class CLIPAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPConfig`

Occurrences: 7

Context: ...heck_model_inputs from .configuration_clip import CLIPConfig, CLIPTextConfig, CLIPVisionConfig   logger = logg...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPEncoder`

Occurrences: 3

Context: ...one:             init.zeros_(module.bias)   class CLIPEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPEncoderLayer`

Occurrences: 8

Context: ...dden_states)         return hidden_states   class CLIPEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPForImageClassification`

Occurrences: 3

Context: ...or,             )         elif isinstance(module, CLIPForImageClassification):             init.normal_(                 modul...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class CLIPMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPModel`

Occurrences: 9

Context: ... std=in_proj_std)         elif isinstance(module, CLIPModel):             init.normal_(                 modul...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPOutput`

Occurrences: 3

Context: ..., ...]] = None   @dataclass @auto_docstring class CLIPOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPPreTrainedModel`

Occurrences: 8

Context: ...     return hidden_states   @auto_docstring class CLIPPreTrainedModel(PreTrainedModel):     config: CLIPConfig     base...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPTextEmbeddings`

Occurrences: 6

Context: ...f.position_ids)         return embeddings   class CLIPTextEmbeddings(nn.Module):     def __init__(self, config: CLIPTe...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPTextModel`

Occurrences: 9

Context: ...ng the projection layer to the pooled output of [`CLIPTextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPTextModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class CLIPTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPTextModelWithProjection`

Occurrences: 5

Context: ...or,             )         elif isinstance(module, CLIPTextModelWithProjection):             init.normal_(                 modul...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPTextTransformer`

Occurrences: 2

Context: ...ast_hidden_state=hidden_states,         )   class CLIPTextTransformer(nn.Module):     def __init__(self, config: CLIPTe...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPVisionEmbeddings`

Occurrences: 4

Context: ...           for k in self.keys()         )   class CLIPVisionEmbeddings(nn.Module):     def __init__(self, config: CLIPVi...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPVisionModel`

Occurrences: 10

Context: ...ng the projection layer to the pooled output of [`CLIPVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPVisionModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class CLIPVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPVisionModelWithProjection`

Occurrences: 5

Context: ...or,             )         elif isinstance(module, CLIPVisionModelWithProjection):             init.normal_(                 modul...

[View in documentation](modeling_clip.py_docs.md)

### `CLIPVisionTransformer`

Occurrences: 2

Context: ...tion_ids,             **kwargs,         )   class CLIPVisionTransformer(nn.Module):     def __init__(self, config: CLIPVi...

[View in documentation](modeling_clip.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...Torch CLIP model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_clip.py_docs.md)

### `FloatTensor`

Occurrences: 33

Context: ...t(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modeling_clip.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2021 The OpenAI Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_clip.py_docs.md)

### `Image`

Occurrences: 2

Context: ...e:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_clip.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_clip.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...l hidden states of     the patch tokens) e.g. for ImageNet.     """ ) class CLIPForImageClassification(CLIPP...

[View in documentation](modeling_clip.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...IPAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_clip.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_clip.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_clip.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([CLIPEncoderLayer(config) for _ in range(config.n...

[View in documentation](modeling_clip.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_clip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CLIP model."""  from collections.abc import Calla...

[View in documentation](modeling_clip.py_docs.md)

### `TransformersKwargs`

Occurrences: 13

Context: ...npack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modeling_clip.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...g.text_config, CLIPTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_clip.py_docs.md)

### `Unpack`

Occurrences: 13

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_clip.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...e or width != self.image_size):             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_clip.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...   class CLIPVisionEmbeddings(nn.Module):     def __init__(self, config: CLIPVisionConfig):         super()....

[View in documentation](modeling_clip.py_docs.md)

### `_get_vector_norm`

Occurrences: 3

Context: ...   return (caption_loss + image_loss) / 2.0   def _get_vector_norm(tensor: torch.Tensor) -> torch.Tensor:     """   ...

[View in documentation](modeling_clip.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...LIPAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_clip.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_clip.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_clip.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_clip.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ngth, -1, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_clip.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_clip.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_clip.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_clip.py_docs.md)

### `auto_docstring`

Occurrences: 21

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modeling_clip.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: CLIPConfig     base_model_prefix = "clip"     input_modalities = ["image", "text"]...

[View in documentation](modeling_clip.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modeling_clip.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...       attention_mask=attention_mask,             cache_position=torch.arange(hidden_states.shape[1], device=hidde...

[View in documentation](modeling_clip.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging...

[View in documentation](modeling_clip.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_clip.py_docs.md)

### `check_model_inputs`

Occurrences: 6

Context: ...ng,     torch_int, ) from ...utils.generic import check_model_inputs from .configuration_clip import CLIPConfig, CLIPT...

[View in documentation](modeling_clip.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_clip.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_clip.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_clip.py_docs.md)

### `clip_loss`

Occurrences: 2

Context: ....arange(len(logits), device=logits.device))   def clip_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_clip.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nder the License. """PyTorch CLIP model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_clip.py_docs.md)

### `configuration_clip`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_clip import CLIPConfig, CLIPTextConfig, CLIPVisionConf...

[View in documentation](modeling_clip.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...sachinruk.github.io/blog/2021-03-07-clip.html def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return...

[View in documentation](modeling_clip.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ations import ACT2FN from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_clip.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_clip.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...n normed_tensor   @dataclass @auto_docstring(     custom_intro="""     Base class for vision model's outputs tha...

[View in documentation](modeling_clip.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_clip.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_clip.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ition_embeddings          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_clip.py_docs.md)

### `embed_dim`

Occurrences: 33

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_clip.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_clip.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ... )          kwargs.pop("is_causal", None)         encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_clip.py_docs.md)

### `eos_token_id`

Occurrences: 10

Context: ...   # For `pooled_output` computation         self.eos_token_id = config.eos_token_id      @auto_docstring     de...

[View in documentation](modeling_clip.py_docs.md)

### `eot_token`

Occurrences: 1

Context: ...          # take features from the eot embedding (eot_token is the highest number in each sequence)          ...

[View in documentation](modeling_clip.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_clip.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...gs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging,     torch_int, ) from ...utils.gene...

[View in documentation](modeling_clip.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...  self.encoder = CLIPEncoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_clip.py_docs.md)

### `forward`

Occurrences: 14

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_clip.py_docs.md)

### `from`

Occurrences: 32

Context: ...ons under the License. """PyTorch CLIP model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_clip.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ... CLIPTextModel          >>> model = CLIPTextModel.from_pretrained("openai/clip-vit-base-patch32")         >>> token...

[View in documentation](modeling_clip.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_clip.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...IPTextConfig, CLIPVisionConfig   logger = logging.get_logger(__name__)   # contrastive loss function, adapted ...

[View in documentation](modeling_clip.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_clip.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_clip.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_clip.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_clip.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.image_size = config.image_size      ...

[View in documentation](modeling_clip.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_clip.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_clip.py_docs.md)

### `image_embeds`

Occurrences: 20

Context: ... CLIPVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clip.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clip.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_clip.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_clip.py_docs.md)

### `image_utils`

Occurrences: 3

Context: ...rocessor, CLIPModel         >>> from transformers.image_utils import load_image          >>> model = CLIPModel....

[View in documentation](modeling_clip.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_clip.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_clip.py_docs.md)

### `inference_mode`

Occurrences: 5

Context: ...rue, return_tensors="pt")          >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_clip.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_clip.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, CLIPTextEmbeddings)...

[View in documentation](modeling_clip.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_clip.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_clip.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_clip.py_docs.md)

### `input_modalities`

Occurrences: 6

Context: ...ig: CLIPConfig     base_model_prefix = "clip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_clip.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...ueError("You have to specify input_ids")          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_clip.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_clip.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_clip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 20

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_clip.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_clip.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_clip.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clip.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_clip.py_docs.md)

### `last_hidden_state`

Occurrences: 31

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_clip.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = CLIPMLP(config)         self....

[View in documentation](modeling_clip.py_docs.md)

### `load_image`

Occurrences: 6

Context: ...         >>> from transformers.image_utils import load_image          >>> model = CLIPModel.from_pretrained("o...

[View in documentation](modeling_clip.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          # Initialize weights and apply final p...

[View in documentation](modeling_clip.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_clip.py_docs.md)

### `logits_per_text`

Occurrences: 9

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_clip.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          return Imag...

[View in documentation](modeling_clip.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...reTrainedModel):     config: CLIPVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_clip.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_clip.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_clip.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_clip.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_clip.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_clip.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_clip.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_clip.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   "attentions": CLIPAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_clip.py_docs.md)

### `normed_tensor`

Occurrences: 2

Context: ...orch.sum(square_tensor, dim=-1, keepdim=True)     normed_tensor = torch.pow(sum_tensor, 0.5)     return normed_te...

[View in documentation](modeling_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_clip.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_clip.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_clip.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         vision_model = CLIPVi...

[View in documentation](modeling_clip.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_clip.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_clip.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_clip.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clip.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_clip.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_clip.py_docs.md)

### `pad_token_ids`

Occurrences: 1

Context: ... get the first position of `eos_token_id` value (`pad_token_ids` might equal to `eos_token_id`)                 #...

[View in documentation](modeling_clip.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ape[1], device=hidden_states.device),             past_key_values=None,         )          kwargs.pop("is_causal", ...

[View in documentation](modeling_clip.py_docs.md)

### `patch_embedding`

Occurrences: 6

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_clip.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_clip.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_clip.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_clip.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_clip.py_docs.md)

### `pooled_output`

Occurrences: 18

Context: ...d_dim, eps=config.layer_norm_eps)          # For `pooled_output` computation         self.eos_token_id = config.e...

[View in documentation](modeling_clip.py_docs.md)

### `pooler_output`

Occurrences: 12

Context: ... obtained by applying the projection layer to the pooler_output.     """      image_embeds: Optional[torch.FloatT...

[View in documentation](modeling_clip.py_docs.md)

### `position_embedding`

Occurrences: 13

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_clip.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_clip.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_clip.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_clip.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...  self.encoder = CLIPEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_clip.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...dings = CLIPVisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_clip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOut...

[View in documentation](modeling_clip.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...ision_config = config.vision_config          self.projection_dim = config.projection_dim         self.text_embed_d...

[View in documentation](modeling_clip.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clip.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_clip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_clip.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_clip.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_clip.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = CLIPAttention(config)         self.layer_norm1 ...

[View in documentation](modeling_clip.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_clip.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_clip.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ..._values,             **kwargs,         )          sequence_output = outputs.last_hidden_state          sequence_out...

[View in documentation](modeling_clip.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_clip.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_clip.py_docs.md)

### `square_tensor`

Occurrences: 2

Context: ...ub.com/pytorch/executorch/issues/3566     """     square_tensor = torch.pow(tensor, 2)     sum_tensor = torch.sum...

[View in documentation](modeling_clip.py_docs.md)

### `sum_tensor`

Occurrences: 2

Context: ... """     square_tensor = torch.pow(tensor, 2)     sum_tensor = torch.sum(square_tensor, dim=-1, keepdim=True) ...

[View in documentation](modeling_clip.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _supports_sdpa = True     _supports_fl...

[View in documentation](modeling_clip.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_clip.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_clip.py_docs.md)

### `text_config`

Occurrences: 7

Context: ..._init__(config)          if not isinstance(config.text_config, CLIPTextConfig):             raise TypeError(   ...

[View in documentation](modeling_clip.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_clip.py_docs.md)

### `text_embeds`

Occurrences: 23

Context: ...ss CLIPTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clip.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clip.py_docs.md)

### `text_model`

Occurrences: 17

Context: ...g):         super().__init__(config)         self.text_model = CLIPTextTransformer(config)         # Initializ...

[View in documentation](modeling_clip.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ... to the pooled output of [`CLIPVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_clip.py_docs.md)

### `text_outputs`

Occurrences: 8

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_clip.py_docs.md)

### `text_projection`

Occurrences: 7

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modeling_clip.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 5

Context: ....token_embedding = value      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_clip.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_clip.py_docs.md)

### `token_embedding`

Occurrences: 7

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_clip.py_docs.md)

### `torch`

Occurrences: 113

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_clip.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...filter_out_non_signature_kwargs,     logging,     torch_int, ) from ...utils.generic import check_model_input...

[View in documentation](modeling_clip.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...    Examples:          ```python         >>> from transformers import AutoTokenizer, CLIPTextModel          >>> ...

[View in documentation](modeling_clip.py_docs.md)

### `transformers.image_utils`

Occurrences: 3

Context: ... import AutoProcessor, CLIPModel         >>> from transformers.image_utils import load_image          >>> model = CLIPModel....

[View in documentation](modeling_clip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_clip.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_clip.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...lassifier.weight,                 std=self.config.vision_config.hidden_size**-0.5 * self.config.initializer_facto...

[View in documentation](modeling_clip.py_docs.md)

### `vision_embed_dim`

Occurrences: 3

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_clip.py_docs.md)

### `vision_model`

Occurrences: 20

Context: ...g):         super().__init__(config)         self.vision_model = CLIPVisionTransformer(config)         # Initial...

[View in documentation](modeling_clip.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...         The output of the [`CLIPTextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_clip.py_docs.md)

### `vision_outputs`

Occurrences: 8

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_clip.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_clip.py_docs.md)

### `visual_projection`

Occurrences: 7

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modeling_clip.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_clip.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_clip.py_docs.md)

