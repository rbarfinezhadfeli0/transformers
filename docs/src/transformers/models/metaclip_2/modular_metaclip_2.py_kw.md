# Keywords: modular_metaclip_2.py

**File**: `src/transformers/models/metaclip_2/modular_metaclip_2.py`
**Keywords extracted**: 137

---

## Keyword Index

### `AutoProcessor`

Occurrences: 14

Context: ... import requests     >>> from transformers import AutoProcessor, MetaClip2Model      >>> model = MetaClip2Model.f...

[View in documentation](modular_metaclip_2.py_docs.md)

### `AutoTokenizer`

Occurrences: 10

Context: ...:      ```python     >>> from transformers import AutoTokenizer, MetaClip2TextModel      >>> model = MetaClip2Tex...

[View in documentation](modular_metaclip_2.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...reate_causal_mask from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...processing_ut...

[View in documentation](modular_metaclip_2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_metaclip_2.py_docs.md)

### `CLIPConfig`

Occurrences: 2

Context: ...odel_inputs from ..clip.configuration_clip import CLIPConfig, CLIPTextConfig, CLIPVisionConfig from ..clip.mod...

[View in documentation](modular_metaclip_2.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...sor] = None,         pixel_values: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_metaclip_2.py_docs.md)

### `Image`

Occurrences: 14

Context: ... Examples:      ```python     >>> from PIL import Image     >>> import requests     >>> from transformers...

[View in documentation](modular_metaclip_2.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...,             )          if isinstance(module, nn.LayerNorm):             init.zeros_(module.bias)           ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2`

Occurrences: 12

Context: ...Clip2TextModel`]. It is used to instantiate     a MetaClip2 text encoder according to the specified arguments...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2Attention`

Occurrences: 2

Context: ...mbeddings(CLIPVisionEmbeddings):     pass   class MetaClip2Attention(CLIPAttention):     pass   class MetaClip2MLP(CLI...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2Config`

Occurrences: 11

Context: ...ip-2-worldwide-huge-quickgelu" _CONFIG_FOR_DOC = "MetaClip2Config"   class MetaClip2TextConfig(CLIPTextConfig):    ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2ForImageClassification`

Occurrences: 3

Context: ...or,             )         elif isinstance(module, MetaClip2ForImageClassification):             init.normal_(                 modul...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2MLP`

Occurrences: 2

Context: ...taClip2Attention(CLIPAttention):     pass   class MetaClip2MLP(CLIPMLP):     pass   @auto_docstring class MetaCl...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2Model`

Occurrences: 15

Context: ...iguration class to store the configuration of a [`MetaClip2Model`]. It is used to     instantiate a MetaClip2 mode...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2PreTrainedModel`

Occurrences: 2

Context: ...ip2MLP(CLIPMLP):     pass   @auto_docstring class MetaClip2PreTrainedModel(CLIPPreTrainedModel):     base_model_prefix = "me...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2TextConfig`

Occurrences: 11

Context: ...gelu" _CONFIG_FOR_DOC = "MetaClip2Config"   class MetaClip2TextConfig(CLIPTextConfig):     r"""     This is the configu...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2TextEmbeddings`

Occurrences: 2

Context: ..., vision_config=config_vision)     ```"""   class MetaClip2TextEmbeddings(CLIPTextEmbeddings):     pass   class MetaClip2Vi...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2TextModel`

Occurrences: 13

Context: ...iguration class to store the configuration of a [`MetaClip2TextModel`]. It is used to instantiate     a MetaClip2 text...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2TextModelWithProjection`

Occurrences: 7

Context: ...or,             )         elif isinstance(module, MetaClip2TextModelWithProjection):             init.normal_(                 modul...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2TextTransformer`

Occurrences: 1

Context: ...one:             init.zeros_(module.bias)   class MetaClip2TextTransformer(CLIPTextTransformer):     @auto_docstring     def...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2VisionConfig`

Occurrences: 11

Context: ...> configuration = model.config     ```"""   class MetaClip2VisionConfig(CLIPVisionConfig):     r"""     This is the confi...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2VisionEmbeddings`

Occurrences: 2

Context: ...tEmbeddings(CLIPTextEmbeddings):     pass   class MetaClip2VisionEmbeddings(CLIPVisionEmbeddings):     pass   class MetaClip2...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2VisionModel`

Occurrences: 12

Context: ...iguration class to store the configuration of a [`MetaClip2VisionModel`]. It is used to instantiate a MetaClip2     visi...

[View in documentation](modular_metaclip_2.py_docs.md)

### `MetaClip2VisionModelWithProjection`

Occurrences: 7

Context: ...or,             )         elif isinstance(module, MetaClip2VisionModelWithProjection):             init.normal_(                 modul...

[View in documentation](modular_metaclip_2.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modular_metaclip_2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_metaclip_2.py_docs.md)

### `PreTrainedModel`

Occurrences: 10

Context: ...projection on top.     This model inherits from [`PreTrainedModel`]. Check the superclass documentation for the gen...

[View in documentation](modular_metaclip_2.py_docs.md)

### `PyTorch`

Occurrences: 15

Context: ...pruning heads     etc.)      This model is also a PyTorch [torch.nn.Module](https://pytorch.org/docs/stable...

[View in documentation](modular_metaclip_2.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_metaclip_2.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ...OutputWithPooling from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_metaclip_2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...o get the label probabilities     ```"""      def __init__(self, config: MetaClip2Config):         super()._...

[View in documentation](modular_metaclip_2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...efix = "metaclip_2"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_metaclip_2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...forward(         self,         input_ids,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_metaclip_2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...etaClip2PreTrainedModel(CLIPPreTrainedModel):     base_model_prefix = "metaclip_2"      @torch.no_grad()     def _ini...

[View in documentation](modular_metaclip_2.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    text_features (`torch.FloatTensor` of shape `(batch_size, output_dim`): The text embeddings obtained by   ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...       attention_mask=attention_mask,             cache_position=torch.arange(hidden_states.shape[1], device=hidde...

[View in documentation](modular_metaclip_2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modular_metaclip_2.py_docs.md)

### `check_model_inputs`

Occurrences: 5

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from ..clip.configuration_clip import CLIPConfig,...

[View in documentation](modular_metaclip_2.py_docs.md)

### `class_embedding`

Occurrences: 1

Context: ...nitializer_factor             init.normal_(module.class_embedding, mean=0.0, std=module.embed_dim**-0.5 * factor)  ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...ip2Text and MetaClip2Vision configuration     >>> config_text = MetaClip2TextConfig()     >>> config_vision = M...

[View in documentation](modular_metaclip_2.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...  >>> config_text = MetaClip2TextConfig()     >>> config_vision = MetaClip2VisionConfig()      >>> config = MetaC...

[View in documentation](modular_metaclip_2.py_docs.md)

### `configuration_clip`

Occurrences: 1

Context: ...ils.generic import check_model_inputs from ..clip.configuration_clip import CLIPConfig, CLIPTextConfig, CLIPVisionConf...

[View in documentation](modular_metaclip_2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...itialization as init from ...masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `documentation`

Occurrences: 13

Context: ...e used to control the model outputs. Read the     documentation from [`PreTrainedConfig`] for more information.  ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...mal_(module.class_embedding, mean=0.0, std=module.embed_dim**-0.5 * factor)             init.normal_(module.p...

[View in documentation](modular_metaclip_2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ... )          kwargs.pop("is_causal", None)         encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modular_metaclip_2.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modular_metaclip_2.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...ast_hidden_state         last_hidden_state = self.final_layer_norm(last_hidden_state)          # Use robust pooling ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `forward`

Occurrences: 13

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         projec...

[View in documentation](modular_metaclip_2.py_docs.md)

### `from_pretrained`

Occurrences: 29

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights.      Examples...

[View in documentation](modular_metaclip_2.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](modular_metaclip_2.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...    position_ids=position_ids,         )      def get_image_features(         self,         pixel_values: Optional[tor...

[View in documentation](modular_metaclip_2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...IPVisionModelWithProjection, )   logger = logging.get_logger(__name__)   _CHECKPOINT_FOR_DOC = "facebook/metac...

[View in documentation](modular_metaclip_2.py_docs.md)

### `get_text_features`

Occurrences: 3

Context: ...ncoding,             **kwargs,         )      def get_text_features(         self,         input_ids: Optional[torch....

[View in documentation](modular_metaclip_2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](modular_metaclip_2.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...ssed when calling [`MetaClip2TextModel`].         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...ds = input_ids.view(-1, input_shape[-1])          hidden_states = self.embeddings(input_ids=input_ids, position_i...

[View in documentation](modular_metaclip_2.py_docs.md)

### `image_embeds`

Occurrences: 4

Context: ...="pt")      >>> outputs = model(**inputs)     >>> image_embeds = outputs.image_embeds     ```"""      @check_mod...

[View in documentation](modular_metaclip_2.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...     ):         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modular_metaclip_2.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modular_metaclip_2.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...mport torch from torch import nn  from ... import initialization as init from ...masking_utils import create_causa...

[View in documentation](modular_metaclip_2.py_docs.md)

### `initializer_factor`

Occurrences: 11

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modular_metaclip_2.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ..._docstring     def forward(         self,         input_ids,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modular_metaclip_2.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...gs],     ) -> BaseModelOutputWithPooling:         input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modular_metaclip_2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...puts: BaseModelOutput = self.encoder(             inputs_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modular_metaclip_2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`MetaClip2TextModel`].     ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 12

Context: ...      return_loss: Optional[bool] = None,         interpolate_pos_encoding: bool = False,         **kwargs: Unpack[Transform...

[View in documentation](modular_metaclip_2.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...t_key_values=None,         )          kwargs.pop("is_causal", None)         encoder_outputs: BaseModelOutput ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ... std=in_proj_std)             init.normal_(module.k_proj.weight, std=in_proj_std)             init.normal_...

[View in documentation](modular_metaclip_2.py_docs.md)

### `last_hidden_state`

Occurrences: 18

Context: ...al=True,             **kwargs,         )          last_hidden_state = encoder_outputs.last_hidden_state         last_...

[View in documentation](modular_metaclip_2.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original M...

[View in documentation](modular_metaclip_2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 2

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `logits_per_image`

Occurrences: 6

Context: ... ... )      >>> outputs = model(**inputs)     >>> logits_per_image = outputs.logits_per_image  # this is the image-t...

[View in documentation](modular_metaclip_2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_metaclip_2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...fig, CLIPTextConfig, CLIPVisionConfig from ..clip.modeling_clip import (     CLIPMLP,     CLIPAttention,     CLIP...

[View in documentation](modular_metaclip_2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modular_metaclip_2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...     base_model_prefix = "metaclip_2"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_metaclip_2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_metaclip_2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_metaclip_2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ity of text and vision projection layers.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ... std=in_proj_std)             init.normal_(module.out_proj.weight, std=out_proj_std)         elif isinstance...

[View in documentation](modular_metaclip_2.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modular_metaclip_2.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, output_dim`): The text embeddings obtained by             ap...

[View in documentation](modular_metaclip_2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... for initialization             testing).         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](modular_metaclip_2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ape[1], device=hidden_states.device),             past_key_values=None,         )          kwargs.pop("is_causal", ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...m**-0.5 * factor)             init.normal_(module.patch_embedding.weight, std=module.config.initializer_range * fac...

[View in documentation](modular_metaclip_2.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...t_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modular_metaclip_2.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...the first EOS token position per sequence         pooled_output = last_hidden_state[             torch.arange(las...

[View in documentation](modular_metaclip_2.py_docs.md)

### `pooler_output`

Occurrences: 5

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modular_metaclip_2.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...td=factor * 0.02)             init.normal_(module.position_embedding.weight, mean=0.0, std=factor * 0.02)         elif...

[View in documentation](modular_metaclip_2.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_metaclip_2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_metaclip_2.py_docs.md)

### `projection_dim`

Occurrences: 7

Context: ...orward) layer in the Transformer encoder.         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...m**-0.5) * factor             init.normal_(module.q_proj.weight, std=in_proj_std)             init.normal_...

[View in documentation](modular_metaclip_2.py_docs.md)

### `quick_gelu`

Occurrences: 4

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](modular_metaclip_2.py_docs.md)

### `requests`

Occurrences: 14

Context: ...thon     >>> from PIL import Image     >>> import requests     >>> from transformers import AutoProcessor, M...

[View in documentation](modular_metaclip_2.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...n_ids: Optional[torch.LongTensor] = None,         return_loss: Optional[bool] = None,         interpolate_pos_e...

[View in documentation](modular_metaclip_2.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")      >>> outputs = model(**inputs)     >>> ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...Config`] for more information.      Args:         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_metaclip_2.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `text_embeds`

Occurrences: 4

Context: ...="pt")      >>> outputs = model(**inputs)     >>> text_embeds = outputs.text_embeds     ```"""      @check_mode...

[View in documentation](modular_metaclip_2.py_docs.md)

### `text_features`

Occurrences: 2

Context: ...     ):         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modular_metaclip_2.py_docs.md)

### `text_model`

Occurrences: 4

Context: ...on_embed_dim = vision_config.hidden_size          text_model = MetaClip2TextModel._from_config(text_config)   ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `text_projection`

Occurrences: 3

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modular_metaclip_2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 4

Context: ...token) states     ```"""      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `token_embedding`

Occurrences: 1

Context: ...2TextEmbeddings):             init.normal_(module.token_embedding.weight, mean=0.0, std=factor * 0.02)             ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `torch`

Occurrences: 37

Context: ...from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_metaclip_2.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...ken id.      Example:      ```python     >>> from transformers import MetaClip2TextConfig, MetaClip2TextModel   ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](modular_metaclip_2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch from torch import n...

[View in documentation](modular_metaclip_2.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ... std=in_proj_std)             init.normal_(module.v_proj.weight, std=in_proj_std)             init.normal_...

[View in documentation](modular_metaclip_2.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ...ed to initialize [`MetaClip2TextConfig`].         vision_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_metaclip_2.py_docs.md)

### `vision_embed_dim`

Occurrences: 3

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ... self.text_model = text_model.text_model          vision_model = MetaClip2VisionModel._from_config(vision_config...

[View in documentation](modular_metaclip_2.py_docs.md)

### `visual_projection`

Occurrences: 3

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modular_metaclip_2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](modular_metaclip_2.py_docs.md)

### `with`

Occurrences: 27

Context: ...l architecture. Instantiating a     configuration with the defaults will yield a similar configuration t...

[View in documentation](modular_metaclip_2.py_docs.md)

