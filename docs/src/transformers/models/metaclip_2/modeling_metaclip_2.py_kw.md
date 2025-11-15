# Keywords: modeling_metaclip_2.py

**File**: `src/transformers/models/metaclip_2/modeling_metaclip_2.py`
**Keywords extracted**: 208

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `AutoProcessor`

Occurrences: 14

Context: ... import requests     >>> from transformers import AutoProcessor, MetaClip2Model      >>> model = MetaClip2Model.f...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `AutoTokenizer`

Occurrences: 10

Context: ...:      ```python     >>> from transformers import AutoTokenizer, MetaClip2TextModel      >>> model = MetaClip2Tex...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 18

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `FloatTensor`

Occurrences: 33

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> torch.Tensor:         seq_lengt...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `Image`

Occurrences: 14

Context: ... Examples:      ```python     >>> from PIL import Image     >>> import requests     >>> from transformers...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...l hidden states of     the patch tokens) e.g. for ImageNet.     """ ) class MetaClip2ForImageClassification(...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...p2Attention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `METACLIP_2`

Occurrences: 3

Context: ...ing(     custom_intro="""     The text model from METACLIP_2 without any head or projection on top.     """ ) ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2`

Occurrences: 4

Context: ...PreTrainedModel):     """     The text model from MetaClip2 without any head or projection on top.     This m...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2Attention`

Occurrences: 4

Context: ...us()     return attn_output, attn_weights   class MetaClip2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2Config`

Occurrences: 8

Context: ...odel_inputs from .configuration_metaclip_2 import MetaClip2Config, MetaClip2TextConfig, MetaClip2VisionConfig   cla...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2Encoder`

Occurrences: 3

Context: ...one:             init.zeros_(module.bias)   class MetaClip2Encoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2EncoderLayer`

Occurrences: 8

Context: ...dden_states)         return hidden_states   class MetaClip2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2ForImageClassification`

Occurrences: 3

Context: ...or,             )         elif isinstance(module, MetaClip2ForImageClassification):             init.normal_(                 modul...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2MLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class MetaClip2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2Model`

Occurrences: 11

Context: ... std=in_proj_std)         elif isinstance(module, MetaClip2Model):             init.normal_(                 modul...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2Output`

Occurrences: 3

Context: ...ate,         )   @dataclass @auto_docstring class MetaClip2Output(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2PreTrainedModel`

Occurrences: 8

Context: ...     return hidden_states   @auto_docstring class MetaClip2PreTrainedModel(PreTrainedModel):     config: MetaClip2Config    ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2TextEmbeddings`

Occurrences: 6

Context: ...etaClip2TextConfig, MetaClip2VisionConfig   class MetaClip2TextEmbeddings(nn.Module):     def __init__(self, config: MetaCl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2TextModel`

Occurrences: 11

Context: ...ut any head or projection on top.     """ ) class MetaClip2TextModel(MetaClip2PreTrainedModel):     """     The text m...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2TextModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class MetaClip2TextModelOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2TextModelWithProjection`

Occurrences: 7

Context: ...or,             )         elif isinstance(module, MetaClip2TextModelWithProjection):             init.normal_(                 modul...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2TextTransformer`

Occurrences: 2

Context: ...ast_hidden_state=hidden_states,         )   class MetaClip2TextTransformer(nn.Module):     def __init__(self, config: MetaCl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2VisionEmbeddings`

Occurrences: 4

Context: ...ion_embeddings          return embeddings   class MetaClip2VisionEmbeddings(nn.Module):     def __init__(self, config: MetaCl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2VisionModel`

Occurrences: 12

Context: ...ng the projection layer to the pooled output of [`MetaClip2VisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2VisionModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class MetaClip2VisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2VisionModelWithProjection`

Occurrences: 7

Context: ...or,             )         elif isinstance(module, MetaClip2VisionModelWithProjection):             init.normal_(                 modul...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `MetaClip2VisionTransformer`

Occurrences: 2

Context: ...on_model_output=vision_outputs,         )   class MetaClip2VisionTransformer(nn.Module):     def __init__(self, config: MetaCl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([MetaClip2EncoderLayer(config) for _ in range(con...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `PreTrainedModel`

Occurrences: 12

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `PyTorch`

Occurrences: 15

Context: ...pruning heads     etc.)      This model is also a PyTorch [torch.nn.Module](https://pytorch.org/docs/stable...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `TransformersKwargs`

Occurrences: 13

Context: ...npack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...t_config, MetaClip2TextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `Unpack`

Occurrences: 13

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ength > max_position_embedding:             raise ValueError(                 f"Sequence length must be less t...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...class MetaClip2TextEmbeddings(nn.Module):     def __init__(self, config: MetaClip2TextConfig):         super...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `_get_vector_norm`

Occurrences: 3

Context: ...   return (caption_loss + image_loss) / 2.0   def _get_vector_norm(tensor: torch.Tensor) -> torch.Tensor:     """   ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ip2Attention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ngth, -1, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `auto_docstring`

Occurrences: 21

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: MetaClip2Config     base_model_prefix = "metaclip_2"     input_modalities = ["image", "...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...late_pos_encoding=False) -> torch.Tensor:         batch_size, _, height, width = pixel_values.shape         if...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...       attention_mask=attention_mask,             cache_position=torch.arange(hidden_states.shape[1], device=hidde...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     torch_i...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `check_model_inputs`

Occurrences: 6

Context: ...gs,     torch_int, ) from ...utils.generic import check_model_inputs from .configuration_metaclip_2 import MetaClip2Co...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...ruk.github.io/blog/2021-03-07-metaclip_2.html def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ations import ACT2FN from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The text model from METACLIP_2 without an...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `documentation`

Occurrences: 10

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...elf.position_ids)         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `embed_dim`

Occurrences: 33

Context: ...p2TextConfig):         super().__init__()         embed_dim = config.hidden_size          self.token_embeddin...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ... )          kwargs.pop("is_causal", None)         encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...   # For `pooled_output` computation         self.eos_token_id = config.eos_token_id      @auto_docstring     de...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...gs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     torch_int, ) from ...utils.generic import ch...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...f.encoder = MetaClip2Encoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `forward`

Occurrences: 14

Context: ...and((1, -1)), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `from`

Occurrences: 47

Context: ...#           This file was automatically generated from src/transformers/models/metaclip_2/modular_metacl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `from_pretrained`

Occurrences: 29

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights.      Examples...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: Optional[torch....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...    super().__init__()         embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(conf...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `hidden_states`

Occurrences: 48

Context: ...mbed_dim)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `image_embeds`

Occurrences: 22

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, MetaClip2TextEmbedd...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `input_modalities`

Occurrences: 6

Context: ...p2Config     base_model_prefix = "metaclip_2"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...gs],     ) -> BaseModelOutputWithPooling:         input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 20

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `last_hidden_state`

Occurrences: 31

Context: ...   )          return BaseModelOutput(             last_hidden_state=hidden_states,         )   class MetaClip2TextTra...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = MetaClip2MLP(config)         ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          # Initialize weights and apply final p...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `logits_per_image`

Occurrences: 11

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `logits_per_text`

Occurrences: 9

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          return Imag...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...    ```"""      config: MetaClip2VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `metaclip_2_loss`

Occurrences: 2

Context: ....arange(len(logits), device=logits.device))   def metaclip_2_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ttentions": MetaClip2Attention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `normed_tensor`

Occurrences: 2

Context: ...orch.sum(square_tensor, dim=-1, keepdim=True)     normed_tensor = torch.pow(sum_tensor, 0.5)     return normed_te...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         vision_model = MetaCl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ape[1], device=hidden_states.device),             past_key_values=None,         )          kwargs.pop("is_causal", ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `patch_embedding`

Occurrences: 6

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `pooled_output`

Occurrences: 19

Context: ...d_dim, eps=config.layer_norm_eps)          # For `pooled_output` computation         self.eos_token_id = config.e...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `pooler_output`

Occurrences: 14

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `position_embedding`

Occurrences: 13

Context: ...edding(config.vocab_size, embed_dim)         self.position_embedding = nn.Embedding(config.max_position_embeddings, em...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ig.max_position_embeddings, embed_dim)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...f.encoder = MetaClip2Encoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ... = MetaClip2VisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOut...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...projection = nn.Linear(config.hidden_size, config.projection_dim, bias=False)          # Initialize weights and ap...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `requests`

Occurrences: 14

Context: ...thon     >>> from PIL import Image     >>> import requests     >>> from transformers import AutoProcessor, M...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")      >>> outputs = model(**inputs)     >>> ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = MetaClip2Attention(config)         self.layer_n...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ..._values,             **kwargs,         )          sequence_output = outputs.last_hidden_state          sequence_out...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `square_tensor`

Occurrences: 2

Context: ...ub.com/pytorch/executorch/issues/3566     """     square_tensor = torch.pow(tensor, 2)     sum_tensor = torch.sum...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `sum_tensor`

Occurrences: 2

Context: ... """     square_tensor = torch.pow(tensor, 2)     sum_tensor = torch.sum(square_tensor, dim=-1, keepdim=True) ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...p_2"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _supports_sdpa = True     _supports_fl...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_config`

Occurrences: 7

Context: ..._init__(config)          if not isinstance(config.text_config, MetaClip2TextConfig):             raise TypeErro...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_embeds`

Occurrences: 24

Context: ...taClip2TextModelOutput(ModelOutput):     r"""     text_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_model`

Occurrences: 17

Context: ...g):         super().__init__(config)         self.text_model = MetaClip2TextTransformer(config)         # Init...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...he pooled output of [`MetaClip2VisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_outputs`

Occurrences: 8

Context: ...eds = outputs.text_embeds         ```"""          text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `text_projection`

Occurrences: 7

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 5

Context: ....token_embedding = value      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `token_embedding`

Occurrences: 7

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `torch`

Occurrences: 109

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...n_tuple,     filter_out_non_signature_kwargs,     torch_int, ) from ...utils.generic import check_model_input...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...   This file was automatically generated from src/transformers/models/metaclip_2/modular_metaclip_2.py. #       ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...lassifier.weight,                 std=self.config.vision_config.hidden_size**-0.5 * self.config.initializer_facto...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vision_embed_dim`

Occurrences: 3

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vision_model`

Occurrences: 20

Context: ... self.text_model = text_model.text_model          vision_model = MetaClip2VisionModel._from_config(vision_config...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...    The output of the [`MetaClip2TextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vision_outputs`

Occurrences: 8

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `visual_projection`

Occurrences: 7

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_metaclip_2.py_docs.md)

### `with`

Occurrences: 20

Context: ...MetaClip2TextConfig`]): Model configuration class with all the parameters of the model.             Init...

[View in documentation](modeling_metaclip_2.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The text embeddings obtained by a...

[View in documentation](modeling_metaclip_2.py_docs.md)

