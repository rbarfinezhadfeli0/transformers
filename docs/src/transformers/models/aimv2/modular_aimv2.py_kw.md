# Keywords: modular_aimv2.py

**File**: `src/transformers/models/aimv2/modular_aimv2.py`
**Keywords extracted**: 177

---

## Keyword Index

### `AIMv2`

Occurrences: 10

Context: ... under the License.  """Pytorch implementation of AIMv2 Model"""  import math from typing import Optional...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2Attention`

Occurrences: 4

Context: ...tEmbeddings(CLIPTextEmbeddings):     pass   class Aimv2Attention(SiglipAttention):     def __init__(self, config):...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2AttentionPoolingHead`

Occurrences: 4

Context: ...ass Aimv2Encoder(SiglipEncoder):     pass   class Aimv2AttentionPoolingHead(nn.Module):     def __init__(self, config: Aimv2V...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2Config`

Occurrences: 10

Context: ...tion_size         del self.layer_norm_eps   class Aimv2Config(SiglipConfig):     r"""     [`Aimv2Config`] is th...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2Encoder`

Occurrences: 3

Context: ...+ mlp_output         return hidden_states   class Aimv2Encoder(SiglipEncoder):     pass   class Aimv2AttentionPo...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2EncoderLayer`

Occurrences: 4

Context: ...im, self.embed_dim, bias=config.qkv_bias)   class Aimv2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2MLP`

Occurrences: 2

Context: ...lass Aimv2RMSNorm(LlamaRMSNorm):     pass   class Aimv2MLP(LlamaMLP):     pass   class Aimv2VisionEmbeddings...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2Model`

Occurrences: 9

Context: ...           the `inputs_ids` passed when calling [`Aimv2Model`].         hidden_size (`int`, *optional*, defaul...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2Output`

Occurrences: 3

Context: ...rgs)          del self.initializer_factor   class Aimv2Output(SiglipOutput):     pass   class Aimv2RMSNorm(Llam...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2PreTrainedModel`

Occurrences: 4

Context: ...ut)         return output   @auto_docstring class Aimv2PreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2RMSNorm`

Occurrences: 6

Context: ...class Aimv2Output(SiglipOutput):     pass   class Aimv2RMSNorm(LlamaRMSNorm):     pass   class Aimv2MLP(LlamaMLP...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2TextConfig`

Occurrences: 7

Context: ...s_native          del self.layer_norm_eps   class Aimv2TextConfig(SiglipTextConfig):     r"""     This is the confi...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2TextEmbeddings`

Occurrences: 3

Context: ... + pos_embed         return hidden_states   class Aimv2TextEmbeddings(CLIPTextEmbeddings):     pass   class Aimv2Attent...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2TextModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Aimv2TextModel`]. It is used to instantiate a     AIMv2 text enc...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2VisionConfig`

Occurrences: 13

Context: ...lipAttention, SiglipEncoder, SiglipOutput   class Aimv2VisionConfig(SiglipVisionConfig):     r"""     This is the con...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2VisionEmbeddings`

Occurrences: 3

Context: ...pass   class Aimv2MLP(LlamaMLP):     pass   class Aimv2VisionEmbeddings(nn.Module):     def __init__(self, config: Aimv2V...

[View in documentation](modular_aimv2.py_docs.md)

### `Aimv2VisionModel`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`Aimv2VisionModel`]. It is used to instantiate a     AIMv2 vision e...

[View in documentation](modular_aimv2.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, Siglip2VisionModel          >>> model = Aimv2Vis...

[View in documentation](modular_aimv2.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modular_aimv2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 7

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_aimv2.py_docs.md)

### `CLIPModel`

Occurrences: 2

Context: ...eck_model_inputs from ..clip.modeling_clip import CLIPModel, CLIPTextEmbeddings, _get_vector_norm from ..llam...

[View in documentation](modular_aimv2.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...sor] = None,         pixel_values: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_aimv2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_aimv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2025 Apple Inc. and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_aimv2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modular_aimv2.py_docs.md)

### `LlamaMLP`

Occurrences: 2

Context: ...et_vector_norm from ..llama.modeling_llama import LlamaMLP, LlamaRMSNorm from ..siglip.configuration_siglip ...

[View in documentation](modular_aimv2.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_aimv2.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...of AIMv2 Model"""  import math from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_aimv2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_aimv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipAttention`

Occurrences: 2

Context: ...VisionConfig from ..siglip.modeling_siglip import SiglipAttention, SiglipEncoder, SiglipOutput   class Aimv2VisionC...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipConfig`

Occurrences: 2

Context: ...RMSNorm from ..siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from ..sigl...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipEncoder`

Occurrences: 2

Context: ... ..siglip.modeling_siglip import SiglipAttention, SiglipEncoder, SiglipOutput   class Aimv2VisionConfig(SiglipVis...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipOutput`

Occurrences: 2

Context: ...ing_siglip import SiglipAttention, SiglipEncoder, SiglipOutput   class Aimv2VisionConfig(SiglipVisionConfig):   ...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipTextConfig`

Occurrences: 2

Context: ....siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from ..siglip.modeling_siglip...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 3

Context: ...ion_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from ..siglip.modeling_siglip import SiglipAttent...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipVisionModel`

Occurrences: 1

Context: ... >>> from transformers import SiglipVisionConfig, SiglipVisionModel      >>> # Initializing a Aimv2VisionConfig with ...

[View in documentation](modular_aimv2.py_docs.md)

### `SiglipVisionTransformer`

Occurrences: 1

Context: ...mv2Encoder(config)         # The only change from SiglipVisionTransformer is, layernorm -> rms_norm.         self.rms_norm ...

[View in documentation](modular_aimv2.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple, ) from...

[View in documentation](modular_aimv2.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_aimv2.py_docs.md)

### `__init__`

Occurrences: 20

Context: ... configuration = model.config     ```"""      def __init__(         self,         hidden_size: int = 1024,  ...

[View in documentation](modular_aimv2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_aimv2.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_aimv2.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_aimv2.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...en_states = self.rms_norm1(hidden_states)         attn_output, _ = self.attention(hidden_states=norm_hidden_sta...

[View in documentation](modular_aimv2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple, ) from ...utils.generic im...

[View in documentation](modular_aimv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... finetuning.     """      config: Aimv2Config     base_model_prefix = "aimv2"     input_modalities = "image"     supp...

[View in documentation](modular_aimv2.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...en_states: torch.Tensor) -> torch.Tensor:         batch_size, seq_len, hidden_dim = hidden_states.shape       ...

[View in documentation](modular_aimv2.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...d of the padding token in the vocabulary.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](modular_aimv2.py_docs.md)

### `build_2d_sincos_position_embedding`

Occurrences: 2

Context: ...1)), persistent=False)      @staticmethod     def build_2d_sincos_position_embedding(         height, width, embed_dim=256, temperatur...

[View in documentation](modular_aimv2.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...h_size, seq_len, _ = hidden_states.shape          cache_position = torch.arange(seq_len, dtype=torch.long, device=...

[View in documentation](modular_aimv2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...(     TransformersKwargs,     auto_docstring,     can_return_tuple, ) from ...utils.generic import check_model_input...

[View in documentation](modular_aimv2.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ... can_return_tuple, ) from ...utils.generic import check_model_inputs from ..clip.modeling_clip import CLIPModel, CLIPT...

[View in documentation](modular_aimv2.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ....hidden_size, bias=config.qkv_bias)          self.cls_token = nn.Parameter(torch.zeros(1, 1, self.hidden_size...

[View in documentation](modular_aimv2.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...a AIMv2Text and AIMv2Vision configuration     >>> config_text = Aimv2TextConfig()     >>> config_vision = Aimv2...

[View in documentation](modular_aimv2.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...n     >>> config_text = Aimv2TextConfig()     >>> config_vision = Aimv2VisionConfig()      >>> config = Aimv2Conf...

[View in documentation](modular_aimv2.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ...llama import LlamaMLP, LlamaRMSNorm from ..siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisi...

[View in documentation](modular_aimv2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...itialization as init from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_aimv2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ....config.initializer_range)   @auto_docstring(     custom_intro="""     The Vision model from AIMv2 without any h...

[View in documentation](modular_aimv2.py_docs.md)

### `embed_dim`

Occurrences: 11

Context: ...sincos_position_embedding(         height, width, embed_dim=256, temperature=10000.0, device="cpu", dtype=tor...

[View in documentation](modular_aimv2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...n_states = self.embeddings(pixel_values)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modular_aimv2.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...ning-of-sequence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](modular_aimv2.py_docs.md)

### `forward`

Occurrences: 8

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         num_hi...

[View in documentation](modular_aimv2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...VisionModel          >>> model = Aimv2VisionModel.from_pretrained("apple/aimv2-large-patch14-native")         >>> p...

[View in documentation](modular_aimv2.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         initializ...

[View in documentation](modular_aimv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...ngHead(config)          self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.embedding...

[View in documentation](modular_aimv2.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...e(int(width), dtype=dtype, device=device)         grid_h = torch.arange(int(height), dtype=dtype, device=d...

[View in documentation](modular_aimv2.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ...type=torch.float32     ) -> torch.Tensor:         grid_w = torch.arange(int(width), dtype=dtype, device=de...

[View in documentation](modular_aimv2.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...o add a bias to the Linear layers or Not.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_aimv2.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...or) -> torch.Tensor:         batch_size, seq_len, hidden_dim = hidden_states.shape          cls_token = self.c...

[View in documentation](modular_aimv2.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_aimv2.py_docs.md)

### `hidden_states`

Occurrences: 30

Context: ..._, _, height, width = pixel_values.size()         hidden_states = self.patch_embed(pixel_values).flatten(2).trans...

[View in documentation](modular_aimv2.py_docs.md)

### `image_embeds`

Occurrences: 9

Context: ...on_mask,             **kwargs,         )          image_embeds = vision_outputs.pooler_output         image_embe...

[View in documentation](modular_aimv2.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](modular_aimv2.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...masking_utils import create_causa...

[View in documentation](modular_aimv2.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...onfig, vision_config, **kwargs)          del self.initializer_factor   class Aimv2Output(SiglipOutput):     pass   cla...

[View in documentation](modular_aimv2.py_docs.md)

### `initializer_range`

Occurrences: 9

Context: ..."gelu_new"` `"quick_gelu"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_aimv2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...              config=self.config,                 input_embeds=hidden_states,                 position_ids=posit...

[View in documentation](modular_aimv2.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...del(Aimv2PreTrainedModel):     main_input_name = "input_ids"      _can_record_outputs = {         "hidden_sta...

[View in documentation](modular_aimv2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...: Aimv2Config     base_model_prefix = "aimv2"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modular_aimv2.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...puts: BaseModelOutput = self.encoder(             inputs_embeds=hidden_states,             **kwargs,         )   ...

[View in documentation](modular_aimv2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Aimv2Model`].         hidd...

[View in documentation](modular_aimv2.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2816):           ...

[View in documentation](modular_aimv2.py_docs.md)

### `is_native`

Occurrences: 6

Context: ...her to use Attention Pooling Head or Not.         is_native (`str`, *optional*, defaults to `False`):        ...

[View in documentation](modular_aimv2.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modular_aimv2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         config.num_channels, config.hidden_size, kernel_size=config.patch_size, stride=config.patch_size      ...

[View in documentation](modular_aimv2.py_docs.md)

### `last_hidden_state`

Occurrences: 19

Context: ...        >>> outputs = model(**inputs)         >>> last_hidden_state = outputs.last_hidden_state         >>> pooled_ou...

[View in documentation](modular_aimv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...     self.is_native = is_native          del self.layer_norm_eps   class Aimv2TextConfig(SiglipTextConfig):     r"...

[View in documentation](modular_aimv2.py_docs.md)

### `logit_scale`

Occurrences: 8

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter.         kwargs (*optional*):         ...

[View in documentation](modular_aimv2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 5

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](modular_aimv2.py_docs.md)

### `logits_per_image`

Occurrences: 6

Context: ...        >>> outputs = model(**inputs)         >>> logits_per_image = outputs.logits_per_image  # this is the image-t...

[View in documentation](modular_aimv2.py_docs.md)

### `logits_per_text`

Occurrences: 4

Context: ...logit_scale).exp().to(text_embeds.device)         logits_per_text = (logit_scale * text_embeds) @ image_embeds.t() ...

[View in documentation](modular_aimv2.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...eTrainedModel):     config: Aimv2VisionConfig     main_input_name = "pixel_values"     _can_record_outputs = {     ...

[View in documentation](modular_aimv2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modular_aimv2.py_docs.md)

### `math`

Occurrences: 3

Context: ..."Pytorch implementation of AIMv2 Model"""  import math from typing import Optional  import torch import ...

[View in documentation](modular_aimv2.py_docs.md)

### `max_log_logit_scale`

Occurrences: 2

Context: ...self.config.logit_scale_init_value))         self.max_log_logit_scale = math.log(config.max_logit_scale)          self....

[View in documentation](modular_aimv2.py_docs.md)

### `max_logit_scale`

Occurrences: 2

Context: ..._init_value = logit_scale_init_value         self.max_logit_scale = 100.0         super().__init__(text_config, vis...

[View in documentation](modular_aimv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ... end-of-sequence token in the vocabulary.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](modular_aimv2.py_docs.md)

### `mlp_bias`

Occurrences: 8

Context: ...d a bias to the queries, keys and values.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_aimv2.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ...en_states = self.rms_norm2(hidden_states)         mlp_output = self.ffn(norm_hidden_states)          hidden_st...

[View in documentation](modular_aimv2.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...ils.generic import check_model_inputs from ..clip.modeling_clip import CLIPModel, CLIPTextEmbeddings, _get_vector...

[View in documentation](modular_aimv2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_aimv2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...CLIPTextEmbeddings, _get_vector_norm from ..llama.modeling_llama import LlamaMLP, LlamaRMSNorm from ..siglip.confi...

[View in documentation](modular_aimv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modular_aimv2.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...iglipTextConfig, SiglipVisionConfig from ..siglip.modeling_siglip import SiglipAttention, SiglipEncoder, SiglipOutp...

[View in documentation](modular_aimv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_aimv2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_aimv2.py_docs.md)

### `norm_hidden_states`

Occurrences: 4

Context: ...ansformersKwargs],     ) -> torch.Tensor:         norm_hidden_states = self.rms_norm1(hidden_states)         attn_outp...

[View in documentation](modular_aimv2.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_aimv2.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_aimv2.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads          self.k_proj...

[View in documentation](modular_aimv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](modular_aimv2.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...config.hidden_size, config.rms_norm_eps)          num_patches = (config.image_size // config.patch_size) ** 2  ...

[View in documentation](modular_aimv2.py_docs.md)

### `out_h`

Occurrences: 3

Context: ...      omega = 1.0 / (temperature**omega)          out_h = grid_h.flatten()[..., None] @ omega[None, :]   ...

[View in documentation](modular_aimv2.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modular_aimv2.py_docs.md)

### `out_w`

Occurrences: 3

Context: ...d_h.flatten()[..., None] @ omega[None, :]         out_w = grid_w.flatten()[..., None] @ omega[None, :]   ...

[View in documentation](modular_aimv2.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...torch.zeros(1, 1, self.hidden_size))         self.output_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modular_aimv2.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ..."gelu_new"` `"quick_gelu"` are supported.         pad_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_aimv2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...   cache_position=cache_position,                 past_key_values=None,             )          encoder_outputs = se...

[View in documentation](modular_aimv2.py_docs.md)

### `patch_embed`

Occurrences: 3

Context: ... self.patch_size = config.patch_size         self.patch_embed = nn.Conv2d(             config.num_channels, con...

[View in documentation](modular_aimv2.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](modular_aimv2.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...cos()], dim=1)[None, :, :]      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         _, _, hei...

[View in documentation](modular_aimv2.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...den_state = outputs.last_hidden_state         >>> pooled_output = outputs.pooler_output  # pooled features       ...

[View in documentation](modular_aimv2.py_docs.md)

### `pooler_output`

Occurrences: 7

Context: ..._hidden_state         >>> pooled_output = outputs.pooler_output  # pooled features         ```"""         hidden_...

[View in documentation](modular_aimv2.py_docs.md)

### `pos_dim`

Occurrences: 3

Context: ....meshgrid(grid_w, grid_h, indexing="xy")          pos_dim = embed_dim // 4         omega = torch.arange(pos...

[View in documentation](modular_aimv2.py_docs.md)

### `pos_embed`

Occurrences: 3

Context: ...s)          if self.config.is_native:             pos_embed = self.build_2d_sincos_position_embedding(       ...

[View in documentation](modular_aimv2.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...   if not self.config.is_native:             self.position_embedding = nn.Embedding(num_patches, config.hidden_size)  ...

[View in documentation](modular_aimv2.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand((1, -1)), pers...

[View in documentation](modular_aimv2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...= Aimv2AttentionPoolingHead(config)          self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modular_aimv2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_aimv2.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...used to initialize [`Aimv2VisionConfig`].         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_aimv2.py_docs.md)

### `projection_size`

Occurrences: 1

Context: ...id         del self.pad_token_id         del self.projection_size         del self.layer_norm_eps   class Aimv2Conf...

[View in documentation](modular_aimv2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modular_aimv2.py_docs.md)

### `qkv_bias`

Occurrences: 16

Context: ...ut ratio for the attention probabilities.         qkv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_aimv2.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         initializer_range (`floa...

[View in documentation](modular_aimv2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...ing(num_patches, config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand(...

[View in documentation](modular_aimv2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_aimv2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...aw)          >>> inputs = processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modular_aimv2.py_docs.md)

### `rms_norm`

Occurrences: 7

Context: ..., stride=config.patch_size         )         self.rms_norm = Aimv2RMSNorm(config.hidden_size, config.rms_nor...

[View in documentation](modular_aimv2.py_docs.md)

### `rms_norm_eps`

Occurrences: 13

Context: ...     The size (resolution) of each patch.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_aimv2.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...uery.permute(0, 2, 1, 3)          attn_output = F.scaled_dot_product_attention(query, key, value)          attn_output = attn_ou...

[View in documentation](modular_aimv2.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, seq_len, hidden_dim = hidden_states.shape          cls_to...

[View in documentation](modular_aimv2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.token_embedding      def set_input_embeddings(self, value):         self.embeddings.token_embed...

[View in documentation](modular_aimv2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...efix = "aimv2"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = [         "Aimv2En...

[View in documentation](modular_aimv2.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...Config`] for more information.      Args:         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_aimv2.py_docs.md)

### `text_embed_dim`

Occurrences: 2

Context: ...m = config.vision_config.hidden_size         self.text_embed_dim = config.text_config.hidden_size          self.vi...

[View in documentation](modular_aimv2.py_docs.md)

### `text_embeds`

Occurrences: 10

Context: ...s = self.visual_projection(image_embeds)          text_embeds = text_outputs.pooler_output         text_embeds ...

[View in documentation](modular_aimv2.py_docs.md)

### `text_model`

Occurrences: 2

Context: ...l._from_config(config.vision_config)         self.text_model = Aimv2TextModel._from_config(config.text_config)...

[View in documentation](modular_aimv2.py_docs.md)

### `text_model_output`

Occurrences: 1

Context: ...           image_embeds=image_embeds,             text_model_output=text_outputs,             vision_model_output=vis...

[View in documentation](modular_aimv2.py_docs.md)

### `text_outputs`

Occurrences: 3

Context: ..._values,             **kwargs,         )          text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modular_aimv2.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...im, self.projection_dim, bias=False)         self.text_projection = nn.Linear(self.text_embed_dim, self.projection_...

[View in documentation](modular_aimv2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 2

Context: ...f.embeddings.patch_embed      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modular_aimv2.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...elf) -> nn.Module:         return self.embeddings.token_embedding      def set_input_embeddings(self, value):      ...

[View in documentation](modular_aimv2.py_docs.md)

### `torch`

Occurrences: 29

Context: ...  import math from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_aimv2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_aimv2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... or not.     Example:      ```python     >>> from transformers import SiglipVisionConfig, SiglipVisionModel     ...

[View in documentation](modular_aimv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mplementation of AIMv2 Model"""  import math from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_aimv2.py_docs.md)

### `use_head`

Occurrences: 8

Context: ...the for initializing all weight matrices.         use_head (`str`, *optional*, defaults to `True`):         ...

[View in documentation](modular_aimv2.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modular_aimv2.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...s used to initialize [`Aimv2TextConfig`].         vision_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_aimv2.py_docs.md)

### `vision_embed_dim`

Occurrences: 2

Context: ...ojection_dim = config.projection_dim         self.vision_embed_dim = config.vision_config.hidden_size         self.t...

[View in documentation](modular_aimv2.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...im = config.text_config.hidden_size          self.vision_model = Aimv2VisionModel._from_config(config.vision_con...

[View in documentation](modular_aimv2.py_docs.md)

### `vision_model_output`

Occurrences: 1

Context: ...      text_model_output=text_outputs,             vision_model_output=vision_outputs,         )   __all__ = [     "Aimv...

[View in documentation](modular_aimv2.py_docs.md)

### `vision_outputs`

Occurrences: 3

Context: ...et the label probabilities         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modular_aimv2.py_docs.md)

### `visual_projection`

Occurrences: 2

Context: ...el._from_config(config.text_config)          self.visual_projection = nn.Linear(self.vision_embed_dim, self.projectio...

[View in documentation](modular_aimv2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](modular_aimv2.py_docs.md)

