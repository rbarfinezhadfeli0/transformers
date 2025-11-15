# Keywords: modular_smolvlm.py

**File**: `src/transformers/models/smolvlm/modular_smolvlm.py`
**Keywords extracted**: 146

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from transformers.image_utils import ...

[View in documentation](modular_smolvlm.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort BytesIO          >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from tra...

[View in documentation](modular_smolvlm.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...one,         pixel_attention_mask: Optional[torch.BoolTensor] = None,         image_hidden_states: Optional[to...

[View in documentation](modular_smolvlm.py_docs.md)

### `BytesIO`

Occurrences: 1

Context: ... from PIL import Image         >>> from io import BytesIO          >>> from transformers import AutoProcess...

[View in documentation](modular_smolvlm.py_docs.md)

### `Cache`

Occurrences: 2

Context: ... from torch import nn  from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_smolvlm.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, DynamicCache from ...generation import GenerationConfig from ....

[View in documentation](modular_smolvlm.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...fig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_smolvlm.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...image_features(         self, pixel_values: torch.FloatTensor, pixel_attention_mask: Optional[torch.LongTensor]...

[View in documentation](modular_smolvlm.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationConfig from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # Written by Orr ...

[View in documentation](modular_smolvlm.py_docs.md)

### `Idefics3Config`

Occurrences: 2

Context: ...ing from ..idefics3.configuration_idefics3 import Idefics3Config, Idefics3VisionConfig from ..idefics3.image_proce...

[View in documentation](modular_smolvlm.py_docs.md)

### `Idefics3ImageProcessor`

Occurrences: 2

Context: ... from ..idefics3.image_processing_idefics3 import Idefics3ImageProcessor from ..idefics3.image_processing_idefics3_fast im...

[View in documentation](modular_smolvlm.py_docs.md)

### `Idefics3ImageProcessorFast`

Occurrences: 2

Context: ... ..idefics3.image_processing_idefics3_fast import Idefics3ImageProcessorFast from ..idefics3.modeling_idefics3 import (     Id...

[View in documentation](modular_smolvlm.py_docs.md)

### `IdeficsVisionConfig`

Occurrences: 2

Context: ...ith the token embeddings.         vision_config (`IdeficsVisionConfig` or `dict`, *optional*, defaults to `IdeficsVisio...

[View in documentation](modular_smolvlm.py_docs.md)

### `Image`

Occurrences: 1

Context: ...     >>> import torch         >>> from PIL import Image         >>> from io import BytesIO          >>> f...

[View in documentation](modular_smolvlm.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `LlamaConfig`):             Custom text config or dict for the...

[View in documentation](modular_smolvlm.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...def inputs_merger(         self, input_ids: torch.LongTensor, inputs_embeds: torch.Tensor, image_hidden_states...

[View in documentation](modular_smolvlm.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...limitations under the License. from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_smolvlm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...truct).      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMBaseModelOutputWithPast`

Occurrences: 3

Context: ...ast(Idefics3ImageProcessorFast):     pass   class SmolVLMBaseModelOutputWithPast(Idefics3BaseModelOutputWithPast):     pass   clas...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMConfig`

Occurrences: 4

Context: ...rmer(Idefics3VisionTransformer):     pass   class SmolVLMConfig(Idefics3Config):     r"""     This is the configu...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMForConditionalGeneration`

Occurrences: 2

Context: ...den_states=image_hidden_states,         )   class SmolVLMForConditionalGeneration(Idefics3ForConditionalGeneration):     _tied_weig...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMImageProcessor`

Occurrences: 2

Context: ...ig     ```"""      model_type = "smolvlm"   class SmolVLMImageProcessor(Idefics3ImageProcessor):     pass   class SmolVLM...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMImageProcessorFast`

Occurrences: 2

Context: ...ocessor(Idefics3ImageProcessor):     pass   class SmolVLMImageProcessorFast(Idefics3ImageProcessorFast):     pass   class Smo...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`SmolVLMModel`]. It is used to instantiate a     SmolVLM model ...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMPreTrainedModel`

Occurrences: 2

Context: ...```"""      model_type = "smolvlm_vision"   class SmolVLMPreTrainedModel(Idefics3PreTrainedModel):     pass   class SmolVL...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMVisionConfig`

Occurrences: 5

Context: ...)   logger = logging.get_logger(__name__)   class SmolVLMVisionConfig(Idefics3VisionConfig):     r"""     This is the c...

[View in documentation](modular_smolvlm.py_docs.md)

### `SmolVLMVisionTransformer`

Occurrences: 5

Context: ...ansformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer     >>> from transformers.models.smolvlm.configur...

[View in documentation](modular_smolvlm.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...shAttentionKwargs from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modular_smolvlm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...mage_tokens % patch_size == 0):             raise ValueError("At least one sample has <image> tokens not divis...

[View in documentation](modular_smolvlm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... "model.text_model.embed_tokens.weight"}      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_smolvlm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...nputs = processor.apply_chat_template([messages], add_generation_prompt=True)          >>> # Generate         >>> generat...

[View in documentation](modular_smolvlm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  }         ... ]          >>> inputs = processor.apply_chat_template([messages], add_generation_prompt=True)          ...

[View in documentation](modular_smolvlm.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_smolvlm.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_smolvlm.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, logging from ..idefics3.config...

[View in documentation](modular_smolvlm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...kens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](modular_smolvlm.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...     pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `block_idx`

Occurrences: 2

Context: ...   local_idx = (row_cum - 1) % patch_size         block_idx = block_offset.unsqueeze(1) + chunk_idx          ...

[View in documentation](modular_smolvlm.py_docs.md)

### `block_offset`

Occurrences: 2

Context: ...er_sample.cumsum(dim=0), (1, 0), value=0)         block_offset = offsets[:-1]         row_cum = image_mask.cumsu...

[View in documentation](modular_smolvlm.py_docs.md)

### `blocks_per_sample`

Occurrences: 2

Context: ...e> tokens not divisible by patch_size.")          blocks_per_sample = num_image_tokens // patch_size          offsets...

[View in documentation](modular_smolvlm.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_smolvlm.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_smolvlm.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, logging from ..idefics3.configuration_idefics3 i...

[View in documentation](modular_smolvlm.py_docs.md)

### `chunk_idx`

Occurrences: 2

Context: ...      row_cum = image_mask.cumsum(dim=-1)         chunk_idx = (row_cum - 1) // patch_size         local_idx =...

[View in documentation](modular_smolvlm.py_docs.md)

### `configuration_smolvlm`

Occurrences: 1

Context: ...nsformer     >>> from transformers.models.smolvlm.configuration_smolvlm import SmolVLMVisionConfig      >>> # Initializin...

[View in documentation](modular_smolvlm.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...   @can_return_tuple     @auto_docstring(         custom_intro="""         Inputs fed to the model can have an a...

[View in documentation](modular_smolvlm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...TB/SmolVLM2-2.2B-Instruct", dtype=torch.bfloat16, device_map="auto")          >>> # Create inputs         >>> ...

[View in documentation](modular_smolvlm.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"}      def __init__(self, config):        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `forward`

Occurrences: 6

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         num_hi...

[View in documentation](modular_smolvlm.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...l.text_model.generation_config = GenerationConfig.from_model_config(config)         self.lm_head = nn.Linear(config.t...

[View in documentation](modular_smolvlm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...isco.jpg")          >>> processor = AutoProcessor.from_pretrained("HuggingFaceTB/SmolVLM2-2.2B-Instruct")         >...

[View in documentation](modular_smolvlm.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](modular_smolvlm.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_smolvlm.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ..._prompt=True)          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=256)   ...

[View in documentation](modular_smolvlm.py_docs.md)

### `generated_texts`

Occurrences: 2

Context: ...enerate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modular_smolvlm.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...molVLMModel(config)         self.model.text_model.generation_config = GenerationConfig.from_model_config(config)     ...

[View in documentation](modular_smolvlm.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...uts_embeds)         return merged_embeds      def get_image_features(         self, pixel_values: torch.FloatTensor, p...

[View in documentation](modular_smolvlm.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...e:             image_mask = inputs_embeds == self.get_input_embeddings()(                 torch.tensor(self.config.image...

[View in documentation](modular_smolvlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...  Idefics3VisionTransformer, )   logger = logging.get_logger(__name__)   class SmolVLMVisionConfig(Idefics3Vis...

[View in documentation](modular_smolvlm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ict          if self.training and self.text_model.gradient_checkpointing and use_cache:             logger.warning_once(  ...

[View in documentation](modular_smolvlm.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_smolvlm.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](modular_smolvlm.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...t_key_values=outputs.past_key_values,             hidden_states=outputs.hidden_states,             attentions=out...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ...ing the padding images i.e. pixel_values of size (image_batch_size, 3, height, width) where         image_batch_size...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_embeds`

Occurrences: 3

Context: ... = block_offset.unsqueeze(1) + chunk_idx          image_embeds = torch.zeros_like(inputs_embeds)         image_e...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_hidden_states`

Occurrences: 22

Context: ...s: torch.LongTensor, inputs_embeds: torch.Tensor, image_hidden_states: torch.Tensor     ):         _, patch_size, _ = i...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_mask`

Occurrences: 10

Context: ....shape          if input_ids is None:             image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         image_token_id (`int`, *optional*, defaults to 128257):         ...

[View in documentation](modular_smolvlm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...lForImageTextToText         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modular_smolvlm.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_smolvlm.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...ic.     """      def inputs_merger(         self, input_ids: torch.LongTensor, inputs_embeds: torch.Tensor, i...

[View in documentation](modular_smolvlm.py_docs.md)

### `inputs_embeds`

Occurrences: 19

Context: ...erger(         self, input_ids: torch.LongTensor, inputs_embeds: torch.Tensor, image_hidden_states: torch.Tensor ...

[View in documentation](modular_smolvlm.py_docs.md)

### `inputs_merger`

Occurrences: 4

Context: ...cs3Model. We do *not* remove or block the call to inputs_merger     in forward. Instead, we override inputs_merge...

[View in documentation](modular_smolvlm.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](modular_smolvlm.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...n mechanism. Only             relevant if `config.is_decoder=True`.         image_token_id (`int`, *optional*,...

[View in documentation](modular_smolvlm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...        image_hidden_states = image_hidden_states.last_hidden_state          # Modality projection & resampling      ...

[View in documentation](modular_smolvlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...onditionalGeneration):     _tied_weights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"} ...

[View in documentation](modular_smolvlm.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> # Note that passing the image urls (...

[View in documentation](modular_smolvlm.py_docs.md)

### `local_idx`

Occurrences: 2

Context: ...  chunk_idx = (row_cum - 1) // patch_size         local_idx = (row_cum - 1) % patch_size         block_idx = ...

[View in documentation](modular_smolvlm.py_docs.md)

### `max_heights`

Occurrences: 1

Context: ... image padding -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_num_images is the ...

[View in documentation](modular_smolvlm.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batc...

[View in documentation](modular_smolvlm.py_docs.md)

### `max_num_images`

Occurrences: 3

Context: ...     the model have image padding -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_nu...

[View in documentation](modular_smolvlm.py_docs.md)

### `max_widths`

Occurrences: 1

Context: ...g -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_num_images is the maximum numb...

[View in documentation](modular_smolvlm.py_docs.md)

### `merged_embeds`

Occurrences: 2

Context: ...x[image_mask], local_idx[image_mask], :]          merged_embeds = torch.where(image_mask.unsqueeze(-1), image_emb...

[View in documentation](modular_smolvlm.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "smolvlm_vision"   class SmolVLMPreTrainedModel...

[View in documentation](modular_smolvlm.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...rom ...generation import GenerationConfig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_ut...

[View in documentation](modular_smolvlm.py_docs.md)

### `modeling_smolvlm`

Occurrences: 1

Context: ...``python     >>> from transformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer     >>> from tran...

[View in documentation](modular_smolvlm.py_docs.md)

### `nb_values_per_image`

Occurrences: 2

Context: ...dding images - padding images are full 0.         nb_values_per_image = pixel_values.shape[1:].numel()         real_ima...

[View in documentation](modular_smolvlm.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_smolvlm.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_smolvlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_smolvlm.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ... input_ids == self.config.image_token_id          num_image_tokens = image_mask.sum(dim=1)         if not torch.all(...

[View in documentation](modular_smolvlm.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...ons in the image.         """         batch_size, num_images, num_channels, height, width = pixel_values.shape...

[View in documentation](modular_smolvlm.py_docs.md)

### `num_images_per_sample`

Occurrences: 1

Context: ...h) where         image_batch_size would be 7 when num_images_per_sample=[1, 3, 1, 2] and max_num_images would be 3.      ...

[View in documentation](modular_smolvlm.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_smolvlm.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_smolvlm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...  The scale factor for the image encoder.         pad_token_id (`int`, *optional*, defaults to 128002):         ...

[View in documentation](modular_smolvlm.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_smolvlm.py_docs.md)

### `patch_attention_mask`

Occurrences: 3

Context: ...sion=2, size=patch_size, step=patch_size)         patch_attention_mask = (patches_subgrid.sum(dim=(-1, -2)) > 0).bool() ...

[View in documentation](modular_smolvlm.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_smolvlm.py_docs.md)

### `patches_subgrid`

Occurrences: 4

Context: ...ze = self.config.vision_config.patch_size         patches_subgrid = pixel_attention_mask.unfold(dimension=1, size=p...

[View in documentation](modular_smolvlm.py_docs.md)

### `pixel_attention_mask`

Occurrences: 13

Context: ...s(         self, pixel_values: torch.FloatTensor, pixel_attention_mask: Optional[torch.LongTensor] = None     ):        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ...embeds      def get_image_features(         self, pixel_values: torch.FloatTensor, pixel_attention_mask: Optiona...

[View in documentation](modular_smolvlm.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_smolvlm.py_docs.md)

### `post_init`

Occurrences: 1

Context: ....text_config.vocab_size, bias=False)         self.post_init()      def forward(self, **super_kwargs):        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_smolvlm.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](modular_smolvlm.py_docs.md)

### `real_images_inds`

Occurrences: 5

Context: ...er_image = pixel_values.shape[1:].numel()         real_images_inds = (pixel_values == 0.0).sum(dim=(-1, -2, -3)) != ...

[View in documentation](modular_smolvlm.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modular_smolvlm.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_smolvlm.py_docs.md)

### `row_cum`

Occurrences: 3

Context: ...ue=0)         block_offset = offsets[:-1]         row_cum = image_mask.cumsum(dim=-1)         chunk_idx = (...

[View in documentation](modular_smolvlm.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...om text config or dict for the text model         scale_factor (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_smolvlm.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...if input_ids is not None:             batch_size, seq_length = input_ids.shape         elif inputs_embeds is n...

[View in documentation](modular_smolvlm.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_smolvlm.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ted_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)          >>> print(generated_texts)        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `smolvlm_vision`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "smolvlm_vision"   class SmolVLMPreTrainedModel(Idefics3PreTraine...

[View in documentation](modular_smolvlm.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...        self.post_init()      def forward(self, **super_kwargs):         r"""         pixel_attention_mask (`tor...

[View in documentation](modular_smolvlm.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...ision config or dict for the vision tower         text_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](modular_smolvlm.py_docs.md)

### `text_model`

Occurrences: 5

Context: ...se_return_dict          if self.training and self.text_model.gradient_checkpointing and use_cache:            ...

[View in documentation](modular_smolvlm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...             The id of the "image" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_smolvlm.py_docs.md)

### `torch`

Occurrences: 30

Context: ...cense. from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_smolvlm.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...trices.      Example:      ```python     >>> from transformers.models.smolvlm.modeling_smolvlm import SmolVLMVis...

[View in documentation](modular_smolvlm.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...sor, AutoModelForImageTextToText         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modular_smolvlm.py_docs.md)

### `transformers.models.smolvlm.configuration_smolvlm`

Occurrences: 1

Context: ...lvlm import SmolVLMVisionTransformer     >>> from transformers.models.smolvlm.configuration_smolvlm import SmolVLMVisionConfig      >>> # Initializin...

[View in documentation](modular_smolvlm.py_docs.md)

### `transformers.models.smolvlm.modeling_smolvlm`

Occurrences: 1

Context: ...trices.      Example:      ```python     >>> from transformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer     >>> from tran...

[View in documentation](modular_smolvlm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](modular_smolvlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_smolvlm.py_docs.md)

### `use_cache`

Occurrences: 13

Context: ...Config`] for more information.      Args:         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_smolvlm.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.training and self.text_model.gra...

[View in documentation](modular_smolvlm.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...ord embeddings with the token embeddings.         vision_config (`IdeficsVisionConfig` or `dict`, *optional*, def...

[View in documentation](modular_smolvlm.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...vision encoder         image_hidden_states = self.vision_model(pixel_values=pixel_values, patch_attention_mask=p...

[View in documentation](modular_smolvlm.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...onfig.text_config.hidden_size, config.text_config.vocab_size, bias=False)         self.post_init()      def fo...

[View in documentation](modular_smolvlm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t_checkpointing and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modular_smolvlm.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...eeze(1) + chunk_idx          image_embeds = torch.zeros_like(inputs_embeds)         image_embeds[image_mask] =...

[View in documentation](modular_smolvlm.py_docs.md)

