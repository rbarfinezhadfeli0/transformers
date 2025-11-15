# Keywords: modular_mlcd.py

**File**: `src/transformers/models/mlcd/modular_mlcd.py`
**Keywords extracted**: 144

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_mlcd.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import Image         >>> from transformers import AutoProcessor, MLCDVisionModel         >>> model = MLCDVisionMo...

[View in documentation](modular_mlcd.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ... PreTrainedConfig from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modular_mlcd.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_mlcd.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_mlcd.py_docs.md)

### `DeepGlint`

Occurrences: 6

Context: ...on to that of the vision encoder of the MLCD     [DeepGlint-AI/mlcd-vit-bigG-patch14-336](https://huggingface...

[View in documentation](modular_mlcd.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...edding      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         batch_size = pixel_valu...

[View in documentation](modular_mlcd.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_mlcd.py_docs.md)

### `Image`

Occurrences: 2

Context: ...  >>> import requests         >>> from PIL import Image         >>> from transformers import AutoProcesso...

[View in documentation](modular_mlcd.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...d=pos_emb_std)         elif isinstance(module, nn.LayerNorm):             init.zeros_(module.bias)           ...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDAttention`

Occurrences: 4

Context: ...mbeds], dim=1)          return embeddings   class MLCDAttention(CLIPAttention):     """Multi-headed attention wit...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDEncoder`

Occurrences: 1

Context: ...dden_states          return hidden_states   class MLCDEncoder(CLIPEncoder):     """     Transformer encoder con...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDEncoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class MLCDEncoderLayer(CLIPEncoderLayer):     def __init__(self, config:...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDMLP`

Occurrences: 2

Context: ..._eps         self.hidden_act = hidden_act   class MLCDMLP(CLIPMLP):     pass   class MLCDRotaryEmbedding(Vi...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDPreTrainedModel`

Occurrences: 2

Context: ...=hidden_states,         )   @auto_docstring class MLCDPreTrainedModel(PreTrainedModel):     config: MLCDVisionConfig   ...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDRotaryEmbedding`

Occurrences: 2

Context: ...en_act   class MLCDMLP(CLIPMLP):     pass   class MLCDRotaryEmbedding(VisionRotaryEmbedding):     def forward(self, num...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDVisionConfig`

Occurrences: 13

Context: ...n   logger = logging.get_logger(__name__)   class MLCDVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDVisionEmbeddings`

Occurrences: 2

Context: ...flatten(1)          return rotary_pos_emb   class MLCDVisionEmbeddings(CLIPVisionEmbeddings):     def __init__(self, con...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDVisionModel`

Occurrences: 9

Context: ...iguration class to store the configuration of a [`MLCDVisionModel`]. It is used to instantiate a MLCD     vision en...

[View in documentation](modular_mlcd.py_docs.md)

### `MLCDVisionTransformer`

Occurrences: 2

Context: ... std=in_proj_std)         elif isinstance(module, MLCDVisionTransformer):             factor = self.config.initializer_fa...

[View in documentation](modular_mlcd.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_mlcd.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...zation as init from ...configuration_utils import PreTrainedConfig from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_mlcd.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_mlcd.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...   https://huggingface.co/papers/1706.03762     - RoFormer: Enhanced Transformer with Rotary Position Embedd...

[View in documentation](modular_mlcd.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_mlcd.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_mlcd.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          num_...

[View in documentation](modular_mlcd.py_docs.md)

### `VisionRotaryEmbedding`

Occurrences: 2

Context: ..._forward from ..qwen2_vl.modeling_qwen2_vl import VisionRotaryEmbedding, apply_rotary_pos_emb_vision   logger = logging.g...

[View in documentation](modular_mlcd.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1664,         ...

[View in documentation](modular_mlcd.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...LCDAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_mlcd.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...d"     supports_gradient_checkpointing = True     accepts_loss_kwargs = False     _supports_flash_attn = True     _supp...

[View in documentation](modular_mlcd.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ...l.modeling_qwen2_vl import VisionRotaryEmbedding, apply_rotary_pos_emb_vision   logger = logging.get_logger(__name__)   class M...

[View in documentation](modular_mlcd.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_mlcd.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..._states.permute(0, 2, 1, 3).contiguous()          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_mlcd.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_mlcd.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_mlcd.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_mlcd.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import check_model...

[View in documentation](modular_mlcd.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ... ```"""      model_type = "mlcd_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_mlcd.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: MLCDVisionConfig     base_model_prefix = "mlcd"     supports_gradient_checkpointing = Tr...

[View in documentation](modular_mlcd.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...lues: torch.FloatTensor) -> torch.Tensor:         batch_size = pixel_values.shape[0]         target_dtype = se...

[View in documentation](modular_mlcd.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import check_model_inputs from ..clip.modeling_clip import (     CLIPMLP,  ...

[View in documentation](modular_mlcd.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...n(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1)         embeddings = to...

[View in documentation](modular_mlcd.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modular_mlcd.py_docs.md)

### `class_pos_emb`

Occurrences: 4

Context: ... ** -0.5 * factor             init.normal_(module.class_pos_emb, mean=0.0, std=pos_emb_std)         elif isinstan...

[View in documentation](modular_mlcd.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_mlcd.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...configuration_utils import PreTrainedConfig from ...modeling_outputs ...

[View in documentation](modular_mlcd.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...Transformer, ) from ..llama.modeling_llama import eager_attention_forward from ..qwen2_vl.modeling_qwen2_vl import VisionRo...

[View in documentation](modular_mlcd.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...    Input to the layer of shape `(batch, seq_len, embed_dim)`.                 Represents the hidden states f...

[View in documentation](modular_mlcd.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...ngth, batch_size, -1)  # [seq_length, batch_size, embedding_dim]         attn_output = self.out_proj(attn_output)...

[View in documentation](modular_mlcd.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modular_mlcd.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modular_mlcd.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modular_mlcd.py_docs.md)

### `forward`

Occurrences: 8

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         projec...

[View in documentation](modular_mlcd.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CDVisionModel         >>> model = MLCDVisionModel.from_pretrained("DeepGlint-AI/mlcd-vit-bigG-patch14-448")        ...

[View in documentation](modular_mlcd.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](modular_mlcd.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g, apply_rotary_pos_emb_vision   logger = logging.get_logger(__name__)   class MLCDVisionConfig(PreTrainedConf...

[View in documentation](modular_mlcd.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...ach of shape: [batch_size, seq_length, num_heads, head_dim]         query_states = self.q_proj(hidden_states...

[View in documentation](modular_mlcd.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_mlcd.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1664):           ...

[View in documentation](modular_mlcd.py_docs.md)

### `hidden_states`

Occurrences: 32

Context: ...l = False      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_mlcd.py_docs.md)

### `hpos_ids`

Occurrences: 2

Context: ...ition IDs for height and width dimensions         hpos_ids = (             torch.arange(num_patches_height, ...

[View in documentation](modular_mlcd.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 336):            ...

[View in documentation](modular_mlcd.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modular_mlcd.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...configuration_utils import PreTra...

[View in documentation](modular_mlcd.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_mlcd.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_mlcd.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modular_mlcd.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ..._(config)      def forward(         self,         inputs_embeds: torch.FloatTensor,         position_embeddings: ...

[View in documentation](modular_mlcd.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_mlcd.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...     torch.arange(num_patches_height, device=self.inv_freq.device).unsqueeze(1).expand(-1, num_patches_width...

[View in documentation](modular_mlcd.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...groups = config.num_key_value_groups         self.is_causal = False      def forward(         self,         h...

[View in documentation](modular_mlcd.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ..._heads, self.head_dim))         key_states = self.k_proj(hidden_states).reshape((batch_size, seq_length, s...

[View in documentation](modular_mlcd.py_docs.md)

### `k_v_seq_len`

Occurrences: 1

Context: ...       Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicated by very la...

[View in documentation](modular_mlcd.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...q_length, self.num_heads, self.head_dim))         key_states = self.k_proj(hidden_states).reshape((batch_size,...

[View in documentation](modular_mlcd.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...   )          return BaseModelOutput(             last_hidden_state=hidden_states,         )   @auto_docstring class ...

[View in documentation](modular_mlcd.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_mlcd.py_docs.md)

### `max_grid_size`

Occurrences: 2

Context: ...onal embeddings for the maximum grid size         max_grid_size = max(num_patches_height, num_patches_width)     ...

[View in documentation](modular_mlcd.py_docs.md)

### `mlcd_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "mlcd_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](modular_mlcd.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mlcd_vision_model"     base_config_key = "visi...

[View in documentation](modular_mlcd.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...ils.generic import check_model_inputs from ..clip.modeling_clip import (     CLIPMLP,     CLIPAttention,     CLIP...

[View in documentation](modular_mlcd.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...nModel,     CLIPVisionTransformer, ) from ..llama.modeling_llama import eager_attention_forward from ..qwen2_vl.mo...

[View in documentation](modular_mlcd.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modular_mlcd.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_mlcd.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   "attentions": MLCDAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_mlcd.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_mlcd.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_mlcd.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...        # Each of shape: [batch_size, seq_length, num_heads, head_dim]         query_states = self.q_proj(hid...

[View in documentation](modular_mlcd.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...ity of text and vision projection layers.         num_hidden_layers (`int`, *optional*, defaults to 48):             ...

[View in documentation](modular_mlcd.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...ayers=48,         num_attention_heads=16,         num_key_value_groups=1,         num_channels=3,         image_size=336...

[View in documentation](modular_mlcd.py_docs.md)

### `num_patches_height`

Occurrences: 7

Context: ...ing(VisionRotaryEmbedding):     def forward(self, num_patches_height: int, num_patches_width: int) -> torch.Tensor:   ...

[View in documentation](modular_mlcd.py_docs.md)

### `num_patches_width`

Occurrences: 7

Context: ...):     def forward(self, num_patches_height: int, num_patches_width: int) -> torch.Tensor:         """         Calcul...

[View in documentation](modular_mlcd.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...h_size, embedding_dim]         attn_output = self.out_proj(attn_output)         attn_output = attn_output.pe...

[View in documentation](modular_mlcd.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modular_mlcd.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...grad():         ...     outputs = model(**inputs, output_attentions=True)          >>> features = outputs.last_hidden...

[View in documentation](modular_mlcd.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...pixel_values.shape[0]         target_dtype = self.patch_embedding.weight.dtype         # patch_embeds -> shape = [b...

[View in documentation](modular_mlcd.py_docs.md)

### `patch_embeds`

Occurrences: 5

Context: ...ype = self.patch_embedding.weight.dtype         # patch_embeds -> shape = [batch, width, grid, grid]         pat...

[View in documentation](modular_mlcd.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](modular_mlcd.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...el self.position_embedding      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         batc...

[View in documentation](modular_mlcd.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...   last_hidden_state = encoder_outputs[0]         pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modular_mlcd.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,         )   class MLCDVisionModel(...

[View in documentation](modular_mlcd.py_docs.md)

### `pos_emb_std`

Occurrences: 2

Context: ...ctor = self.config.initializer_factor             pos_emb_std = (module.config.hidden_size // module.config.num...

[View in documentation](modular_mlcd.py_docs.md)

### `pos_ids`

Occurrences: 2

Context: ...     # Flatten and stack the position IDs         pos_ids = torch.stack([hpos_ids.flatten(), wpos_ids.flatt...

[View in documentation](modular_mlcd.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...        super().__init__(config)         del self.position_embedding      def forward(self, pixel_values: torch.FloatT...

[View in documentation](modular_mlcd.py_docs.md)

### `position_embeddings`

Occurrences: 13

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_mlcd.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...idden_state[:, 0, :]         pooled_output = self.post_layernorm(pooled_output)          return BaseModelOutputWit...

[View in documentation](modular_mlcd.py_docs.md)

### `pre_layrnorm`

Occurrences: 1

Context: ...ddings(pixel_values)         hidden_states = self.pre_layrnorm(hidden_states)          encoder_outputs = self.en...

[View in documentation](modular_mlcd.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_mlcd.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...orward) layer in the Transformer encoder.         projection_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_mlcd.py_docs.md)

### `q_len`

Occurrences: 1

Context: ...              Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicat...

[View in documentation](modular_mlcd.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... num_heads, head_dim]         query_states = self.q_proj(hidden_states).reshape((batch_size, seq_length, s...

[View in documentation](modular_mlcd.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...ch_size, seq_length, num_heads, head_dim]         query_states = self.q_proj(hidden_states).reshape((batch_size,...

[View in documentation](modular_mlcd.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](modular_mlcd.py_docs.md)

### `requests`

Occurrences: 2

Context: ...   Example:          ```python         >>> import requests         >>> from PIL import Image         >>> fro...

[View in documentation](modular_mlcd.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...raw)         >>> inputs = processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modular_mlcd.py_docs.md)

### `rotary_pos_emb`

Occurrences: 9

Context: ... the embeddings based on the position IDs         rotary_pos_emb = rotary_pos_emb_full[pos_ids].flatten(1)        ...

[View in documentation](modular_mlcd.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...v_freq.device, dtype=self.inv_freq.dtype)         rotary_pos_emb_full = torch.outer(seq, self.inv_freq)          # Sele...

[View in documentation](modular_mlcd.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.self_attn = MLCDAttention(config)      def forward(        ...

[View in documentation](modular_mlcd.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...             Input to the layer of shape `(batch, seq_len, embed_dim)`.                 Represents the hidd...

[View in documentation](modular_mlcd.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...sor, Optional[torch.Tensor]]:         batch_size, seq_length = hidden_states.shape[:-1]          # Each of sha...

[View in documentation](modular_mlcd.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modular_mlcd.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...CDVisionConfig     base_model_prefix = "mlcd"     supports_gradient_checkpointing = True     accepts_loss_kwargs = False     _suppo...

[View in documentation](modular_mlcd.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...       batch_size = pixel_values.shape[0]         target_dtype = self.patch_embedding.weight.dtype         # pat...

[View in documentation](modular_mlcd.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...onModel(CLIPVisionModel):     @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modular_mlcd.py_docs.md)

### `torch`

Occurrences: 42

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_mlcd.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_mlcd.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...sting).      Example:      ```python     >>> from transformers import MLCDVisionConfig, MLCDVisionModel      >>>...

[View in documentation](modular_mlcd.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](modular_mlcd.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_mlcd.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...eads, self.head_dim))         value_states = self.v_proj(hidden_states).reshape((batch_size, seq_length, s...

[View in documentation](modular_mlcd.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...q_length, self.num_heads, self.head_dim))         value_states = self.v_proj(hidden_states).reshape((batch_size,...

[View in documentation](modular_mlcd.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...type = "mlcd_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](modular_mlcd.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...ns[0].shape}")         ```"""         return self.vision_model(             pixel_values=pixel_values,          ...

[View in documentation](modular_mlcd.py_docs.md)

### `vision_rotary_embedding`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.vision_rotary_embedding = MLCDRotaryEmbedding(config.hidden_size // confi...

[View in documentation](modular_mlcd.py_docs.md)

### `wpos_ids`

Occurrences: 2

Context: ...).expand(-1, num_patches_width)         )         wpos_ids = (             torch.arange(num_patches_width, d...

[View in documentation](modular_mlcd.py_docs.md)

