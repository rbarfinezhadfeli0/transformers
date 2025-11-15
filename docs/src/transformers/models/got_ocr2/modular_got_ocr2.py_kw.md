# Keywords: modular_got_ocr2.py

**File**: `src/transformers/models/got_ocr2/modular_got_ocr2.py`
**Keywords extracted**: 158

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...tuple, logging from ..auto import CONFIG_MAPPING, AutoConfig from ..llava.modeling_llava import (     LlavaCau...

[View in documentation](modular_got_ocr2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, GotOcr2ForConditionalGeneration, TextStreamer   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...ing, can_return_tuple, logging from ..auto import CONFIG_MAPPING, AutoConfig from ..llava.modeling_llava import ( ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...initialization as init from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_got_ocr2.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...atures(         self,         pixel_values: torch.FloatTensor,     ):         """         Obtains image last hi...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2CausalLMOutputWithPast`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class GotOcr2CausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class Go...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2Config`

Occurrences: 6

Context: ...tn_indexes         self.mlp_dim = mlp_dim   class GotOcr2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2ForConditionalGeneration`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`GotOcr2ForConditionalGeneration`]. It is used to instantiate a     GotOcr2 model ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2MLPBlock`

Occurrences: 2

Context: ...onfig          super().__init__(**kwargs)   class GotOcr2MLPBlock(SamMLPBlock):     pass   class GotOcr2VisionAtten...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2Model`

Occurrences: 2

Context: ...            init.zeros_(module.pos_embed)   class GotOcr2Model(LlavaModel):     def __init__(self, config: GotOc...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2ModelOutputWithPast`

Occurrences: 3

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class GotOcr2ModelOutputWithPast(LlavaModelOutputWithPast):     pass   class GotOc...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2MultiModalProjector`

Occurrences: 1

Context: ...nedModel):     input_modalities = "image"   class GotOcr2MultiModalProjector(nn.Module):     def __init__(self, config: GotOcr...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2PreTrainedModel`

Occurrences: 4

Context: ...g)         self.window_size = window_size   class GotOcr2PreTrainedModel(SamPreTrainedModel):     input_modalities = ["ima...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2VisionAttention`

Occurrences: 3

Context: ...ss GotOcr2MLPBlock(SamMLPBlock):     pass   class GotOcr2VisionAttention(SamVisionAttention):     pass   class GotOcr2Visi...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2VisionConfig`

Occurrences: 6

Context: ...)   logger = logging.get_logger(__name__)   class GotOcr2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2VisionEncoder`

Occurrences: 3

Context: ...     input_modalities = ["image", "text"]   class GotOcr2VisionEncoder(SamVisionEncoder, GotOcr2PreTrainedModel):     in...

[View in documentation](modular_got_ocr2.py_docs.md)

### `GotOcr2VisionLayer`

Occurrences: 1

Context: ...onAttention(SamVisionAttention):     pass   class GotOcr2VisionLayer(SamVisionLayer):     def __init__(self, config, w...

[View in documentation](modular_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_got_ocr2.py_docs.md)

### `Image`

Occurrences: 3

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...onfig, window_size)         self.layer_norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTraine...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...    LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs, ) from ..sam.modeling_sa...

[View in documentation](modular_got_ocr2.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_got_ocr2.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...mitations under the License.   from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_got_ocr2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...rt PreTrainedConfig from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_got_ocr2.py_docs.md)

### `SamPreTrainedModel`

Occurrences: 2

Context: ... ..sam.modeling_sam import (     SamMLPBlock,     SamPreTrainedModel,     SamVisionAttention,     SamVisionEncoder,   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `SamVisionAttention`

Occurrences: 2

Context: ...rt (     SamMLPBlock,     SamPreTrainedModel,     SamVisionAttention,     SamVisionEncoder,     SamVisionLayer, )   lo...

[View in documentation](modular_got_ocr2.py_docs.md)

### `SamVisionEncoder`

Occurrences: 2

Context: ...  SamPreTrainedModel,     SamVisionAttention,     SamVisionEncoder,     SamVisionLayer, )   logger = logging.get_log...

[View in documentation](modular_got_ocr2.py_docs.md)

### `SamVisionLayer`

Occurrences: 2

Context: ...    SamVisionAttention,     SamVisionEncoder,     SamVisionLayer, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_got_ocr2.py_docs.md)

### `TextStreamer`

Occurrences: 2

Context: ...t AutoProcessor, GotOcr2ForConditionalGeneration, TextStreamer          >>> model = GotOcr2ForConditionalGenerat...

[View in documentation](modular_got_ocr2.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...odelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs, ) from ..sam.modeling_sam import (     SamMLPBlo...

[View in documentation](modular_got_ocr2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modular_got_ocr2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 10

Context: ..."      base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         o...

[View in documentation](modular_got_ocr2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...s_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_got_ocr2.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_got_ocr2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "got_ocr2"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](modular_got_ocr2.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, logging from ..auto import CON...

[View in documentation](modular_got_ocr2.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...LP layer in the Transformer encoder.     """      base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_got_ocr2.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    pixel_values (`torch.FloatTensor]` of shape `(batch_size, channels, height, width)`)         Returns:     ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_got_ocr2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_got_ocr2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, logging from ..auto import CONFIG_MAPPING, AutoC...

[View in documentation](modular_got_ocr2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...modeling_utils im...

[View in documentation](modular_got_ocr2.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...nerate(         ...     **inputs,         ...     do_sample=False,         ...     tokenizer = processor.toke...

[View in documentation](modular_got_ocr2.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs = self.visi...

[View in documentation](modular_got_ocr2.py_docs.md)

### `fixtures_got_ocr`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_got_ocr/resolve/main/multi_box.png"         >>> image = I...

[View in documentation](modular_got_ocr2.py_docs.md)

### `forward`

Occurrences: 3

Context: ...guage_hidden_size, language_hidden_size)      def forward(self, vision_embeddings: torch.Tensor) -> torch.T...

[View in documentation](modular_got_ocr2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...      >>> model = GotOcr2ForConditionalGeneration.from_pretrained("stepfun-ai/GOT-OCR-2.0-hf").to("cuda")         >...

[View in documentation](modular_got_ocr2.py_docs.md)

### `generate_ids`

Occurrences: 1

Context: ...rompt=True, skip_special_tokens=True)         >>> generate_ids = model.generate(         ...     **inputs,      ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...tOcr2VisionEncoder(config.vision_config)      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_got_ocr2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_got_ocr2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...Encoder,     SamVisionLayer, )   logger = logging.get_logger(__name__)   class GotOcr2VisionConfig(PreTrainedC...

[View in documentation](modular_got_ocr2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_got_ocr2.py_docs.md)

### `global_attn_indexes`

Occurrences: 4

Context: ...       Window size for relative position.         global_attn_indexes (`list[int]`, *optional*, defaults to `[2, 5, 8, ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...hes to be extracted from the input image.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `hidden_state`

Occurrences: 8

Context: ...mbeddings: torch.Tensor) -> torch.Tensor:         hidden_state = self.conv_upsampler1(vision_embeddings)        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...t_key_values=outputs.past_key_values,             hidden_states=outputs.hidden_states,             attentions=out...

[View in documentation](modular_got_ocr2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...cessor.tokenizer,         ...     stop_strings='<|im_end|>',         ...     streamer=streamer,         .....

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_features`

Occurrences: 8

Context: ...ls, height, width)`)         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ..., image_length, embed_dim)`).         """         image_outputs = self.vision_tower(pixel_values).last_hidden_sta...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...e token index to encode the image prompt.         image_seq_length (`int`, *optional*, defaults to 576):            ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...   Number of channels in the input image.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..._type = "got_ocr2"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](modular_got_ocr2.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 151859):         ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modular_got_ocr2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 1e-10):        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._outputs)      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_got_ocr2.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...s GotOcr2PreTrainedModel(SamPreTrainedModel):     input_modalities = ["image", "text"]   class GotOcr2VisionEncoder(...

[View in documentation](modular_got_ocr2.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_got_ocr2.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 intermediate_size=2816,                 num_hidden_layers=24,      ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...sion_output_channels, vision_output_channels * 2, kernel_size=3, stride=2, padding=1, bias=False         )     ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `language_hidden_size`

Occurrences: 4

Context: ...ls = config.vision_config.output_channels         language_hidden_size = config.text_config.hidden_size         self.con...

[View in documentation](modular_got_ocr2.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...  image_outputs = self.vision_tower(pixel_values).last_hidden_state         return self.multi_modal_projector(image_o...

[View in documentation](modular_got_ocr2.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ... activation function (function or string)         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_got_ocr2.py_docs.md)

### `logits_to_keep`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_got_ocr2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_got_ocr2.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...       ...     streamer=streamer,         ...     max_new_tokens=4096,         ... )         "You should keep in m...

[View in documentation](modular_got_ocr2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...               hidden_act="silu",                 max_position_embeddings=32768,                 initializer_range=0.02,   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...             sliding_window=4096,                 max_window_layers=21,                 attention_dropout=0.0,       ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `mlp_dim`

Occurrences: 4

Context: ...e indexes of the global attention layers.         mlp_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `model_type`

Occurrences: 4

Context: ... >>> configuration = model.config     ```"""      model_type = "got_ocr2"     attribute_map = {         "image...

[View in documentation](modular_got_ocr2.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...to import CONFIG_MAPPING, AutoConfig from ..llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_got_ocr2.py_docs.md)

### `modeling_sam`

Occurrences: 1

Context: ...rainedModel,     TransformersKwargs, ) from ..sam.modeling_sam import (     SamMLPBlock,     SamPreTrainedModel,...

[View in documentation](modular_got_ocr2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_got_ocr2.py_docs.md)

### `multi_box`

Occurrences: 1

Context: ...hf-internal-testing/fixtures_got_ocr/resolve/main/multi_box.png"         >>> image = Image.open(requests.get(...

[View in documentation](modular_got_ocr2.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...xel_values).last_hidden_state         return self.multi_modal_projector(image_outputs)      def forward(         self,   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `multimodal_projector`

Occurrences: 2

Context: ...e=2, padding=1, bias=False         )         self.multimodal_projector = nn.Linear(language_hidden_size, language_hidden...

[View in documentation](modular_got_ocr2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...False     _supports_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_got_ocr2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_got_ocr2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...the output channels in the Patch Encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...          num_attention_heads=16,                 num_key_value_heads=16,                 hidden_act="silu",           ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_got_ocr2.py_docs.md)

### `output_channels`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         output_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_got_ocr2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  Sequence length of one image embedding.         pad_token_id (`int`, *optional*, defaults to -1):             ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_got_ocr2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: .... Target size of the resized input image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,     ):         """         Ob...

[View in documentation](modular_got_ocr2.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...ule, GotOcr2VisionEncoder):             if module.pos_embed is not None:                 init.zeros_(module.p...

[View in documentation](modular_got_ocr2.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_got_ocr2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_got_ocr2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `rel_pos_h`

Occurrences: 1

Context: ...e.use_rel_pos:                 init.zeros_(module.rel_pos_h)                 init.zeros_(module.rel_pos_w)   ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `rel_pos_w`

Occurrences: 1

Context: ...ule.rel_pos_h)                 init.zeros_(module.rel_pos_w)         elif isinstance(module, GotOcr2VisionEnc...

[View in documentation](modular_got_ocr2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_got_ocr2.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...True).raw)          >>> inputs = processor(image, return_tensors="pt", color="green").to("cuda")          >>> # Ge...

[View in documentation](modular_got_ocr2.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...          initializer_range=0.02,                 rms_norm_eps=1e-6,                 use_cache=True,            ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...            rope_theta=1000000.0,                 rope_parameters=None,                 use_sliding_window=False,  ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...        tie_word_embeddings=True,                 rope_theta=1000000.0,                 rope_parameters=None, ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `skip_prompt`

Occurrences: 1

Context: ... >>> streamer = TextStreamer(processor.tokenizer, skip_prompt=True, skip_special_tokens=True)         >>> gener...

[View in documentation](modular_got_ocr2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...xtStreamer(processor.tokenizer, skip_prompt=True, skip_special_tokens=True)         >>> generate_ids = model.generate( ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_got_ocr2.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...        use_sliding_window=False,                 sliding_window=4096,                 max_window_layers=21,      ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_got_ocr2.py_docs.md)

### `stop_strings`

Occurrences: 1

Context: ... tokenizer = processor.tokenizer,         ...     stop_strings='<|im_end|>',         ...     streamer=streamer, ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Go...

[View in documentation](modular_got_ocr2.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...,                 use_cache=True,                 tie_word_embeddings=True,                 rope_theta=1000000.0,      ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `torch`

Occurrences: 23

Context: ...nse.   from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_got_ocr2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_got_ocr2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...    Padding token id.      ```python     >>> from transformers import GotOcr2ForConditionalGeneration, GotOcr2Co...

[View in documentation](modular_got_ocr2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ...1e-10):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         qkv...

[View in documentation](modular_got_ocr2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  import torch import torch...

[View in documentation](modular_got_ocr2.py_docs.md)

### `use_abs_pos`

Occurrences: 4

Context: ... a bias to query, key, value projections.         use_abs_pos (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...               rms_norm_eps=1e-6,                 use_cache=True,                 tie_word_embeddings=True,  ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `use_rel_pos`

Occurrences: 5

Context: ...ether to use absolute position embedding.         use_rel_pos (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `use_sliding_window`

Occurrences: 1

Context: ...            rope_parameters=None,                 use_sliding_window=False,                 sliding_window=4096,      ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...nsformer encoder.     """      base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](modular_got_ocr2.py_docs.md)

### `vision_embeddings`

Occurrences: 2

Context: ...ize, language_hidden_size)      def forward(self, vision_embeddings: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_got_ocr2.py_docs.md)

### `vision_output_channels`

Occurrences: 4

Context: ...otOcr2Config):         super().__init__()         vision_output_channels = config.vision_config.output_channels         la...

[View in documentation](modular_got_ocr2.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.vision_tower = GotOcr2VisionEncoder(config.vision_config)     ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...config = CONFIG_MAPPING["qwen2"](                 vocab_size=151860,                 hidden_size=1024,        ...

[View in documentation](modular_got_ocr2.py_docs.md)

### `window_size`

Occurrences: 9

Context: ...ether to use relative position embedding.         window_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](modular_got_ocr2.py_docs.md)

