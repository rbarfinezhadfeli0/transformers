# Keywords: modeling_multimodal2.py

**File**: `examples/modular-transformers/modeling_multimodal2.py`
**Keywords extracted**: 129

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... add_start_docstrings  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_multimodal2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import auto_docstr...

[View in documentation](modeling_multimodal2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Multimodal2VisionModel          >>> model = Mult...

[View in documentation](modeling_multimodal2.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_multimodal2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ...ons: Optional[bool] = False,     ) -> tuple[torch.FloatTensor]:         """         Args:             hidden_st...

[View in documentation](modeling_multimodal2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...e:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_multimodal2.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...l2Attention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_multimodal2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([Multimodal2VisionEncoderLayer(config) for _ in r...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2Attention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Multimodal2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2Config`

Occurrences: 2

Context: ... torch_int from .configuration_multimodal2 import Multimodal2Config, Multimodal2TextConfig, Multimodal2VisionConfig  ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionAttention`

Occurrences: 1

Context: ...None     return attn_output, attn_weights   class Multimodal2VisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionEmbeddings`

Occurrences: 2

Context: ...     attentions=all_attentions,         )   class Multimodal2VisionEmbeddings(nn.Module):     def __init__(self, config: Multim...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionEncoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class Multimodal2VisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Multimodal2VisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Multimodal2VisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionModel`

Occurrences: 3

Context: ...w doc", MULTIMODAL2_VISION_START_DOCSTRING) class Multimodal2VisionModel(Multimodal2VisionPreTrainedModel):     config: Mu...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionPreTrainedModel`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Multimodal2VisionPreTrainedModel(PreTrainedModel):     config: Multimodal2Config  ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Multimodal2VisionTransformer`

Occurrences: 2

Context: ...f.position_ids)         return embeddings   class Multimodal2VisionTransformer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_multimodal2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_multimodal2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_multimodal2.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: Union[Multimodal2VisionConfig, Mult...

[View in documentation](modeling_multimodal2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...e     _supports_attention_backend = True      def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_multimodal2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_multimodal2.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...m torch import nn  from transformers.utils import add_start_docstrings  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_multimodal2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_multimodal2.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_multimodal2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_multimodal2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...  attention_mask = causal_attention_mask          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_multimodal2.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_multimodal2.py_docs.md)

### `attn_weights`

Occurrences: 18

Context: ...put_attentions: bool = True,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_multimodal2.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...N_FUNCTIONS, PreTrainedModel from ...utils import auto_docstring, can_return_tuple, torch_int from .configuration_...

[View in documentation](modeling_multimodal2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: Multimodal2Config     base_model_prefix = "multimodal2_vision"     supports_gradient_chec...

[View in documentation](modeling_multimodal2.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...""Input shape: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape     ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, can_return_tuple, torch_int from .configuration_multimodal2 import...

[View in documentation](modeling_multimodal2.py_docs.md)

### `causal_attention_mask`

Occurrences: 22

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_multimodal2.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_multimodal2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_multimodal2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...timodal2TextConfig, Multimodal2VisionConfig   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `embed_dim`

Occurrences: 43

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_multimodal2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_multimodal2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_multimodal2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_multimodal2.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...lf.config.output_hidden_states         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_multimodal2.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_multimodal2.py. #   ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `forward`

Occurrences: 8

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_multimodal2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...Model          >>> model = Multimodal2VisionModel.from_pretrained("openai/multimodal2-vit-base-patch32")         >>...

[View in documentation](modeling_multimodal2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.vision_mo...

[View in documentation](modeling_multimodal2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_multimodal2.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_multimodal2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_multimodal2.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_hea...

[View in documentation](modeling_multimodal2.py_docs.md)

### `hidden_states`

Occurrences: 50

Context: ...mbed_dim)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_multimodal2.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_multimodal2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_multimodal2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modeling_multimodal2.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...g = False      def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_multimodal2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_multimodal2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 11

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_multimodal2.py_docs.md)

### `is_causal`

Occurrences: 10

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_multimodal2.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_multimodal2.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=encoder_...

[View in documentation](modeling_multimodal2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = Multimodal2VisionMLP(config) ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...edModel):     config: Multimodal2VisionConfig     main_input_name = "pixel_values"     _no_split_modules = ["Multim...

[View in documentation](modeling_multimodal2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...trings  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_multimodal2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_multimodal2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_multimodal2.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_multimodal2.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_multimodal2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_multimodal2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `num_heads`

Occurrences: 12

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_multimodal2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Mul...

[View in documentation](modeling_multimodal2.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_multimodal2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_multimodal2.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...    scaling: float,     dropout: float = 0.0,     output_attentions: bool = True,     **kwargs, ):     attn_weights =...

[View in documentation](modeling_multimodal2.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,     ) -> BaseModelOutput:...

[View in documentation](modeling_multimodal2.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_multimodal2.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_multimodal2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_multimodal2.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_multimodal2.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ...state = encoder_outputs.last_hidden_state         pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modeling_multimodal2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_multimodal2.py_docs.md)

### `position_embedding`

Occurrences: 8

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_multimodal2.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_multimodal2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_multimodal2.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...r = Multimodal2VisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_multimodal2.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ... Multimodal2VisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_multimodal2.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_multimodal2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_multimodal2.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...sors                 for more detail.             return_dict (`bool`, *optional*):                 Whether or ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...aw)          >>> inputs = processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = Multimodal2Attention(config)         self.layer...

[View in documentation](modeling_multimodal2.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_multimodal2.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_multimodal2.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_multimodal2.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_multimodal2.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_multimodal2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...     base_model_prefix = "multimodal2_vision"     supports_gradient_checkpointing = True     _supports_sdpa = True     _supports_fl...

[View in documentation](modeling_multimodal2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_multimodal2.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_multimodal2.py_docs.md)

### `torch`

Occurrences: 44

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from transformers.utils imp...

[View in documentation](modeling_multimodal2.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ......utils import auto_docstring, can_return_tuple, torch_int from .configuration_multimodal2 import Multimodal...

[View in documentation](modeling_multimodal2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...was automatically generated from examples/modular-transformers/modular_multimodal2.py. #               Do NOT ed...

[View in documentation](modeling_multimodal2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.utils import add_start_docstrings  from ...activations ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_multimodal2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.vision_model = Multimodal2VisionTransformer(config)         # ...

[View in documentation](modeling_multimodal2.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_multimodal2.py_docs.md)

