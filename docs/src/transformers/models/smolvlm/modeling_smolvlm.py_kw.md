# Keywords: modeling_smolvlm.py

**File**: `src/transformers/models/smolvlm/modeling_smolvlm.py`
**Keywords extracted**: 242

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_smolvlm.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...Output, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_smolvlm import SmolVLMConfig,...

[View in documentation](modeling_smolvlm.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from transformers.image_utils import ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort BytesIO          >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from tra...

[View in documentation](modeling_smolvlm.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_AT...

[View in documentation](modeling_smolvlm.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...s: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch_size, _, max_im_h...

[View in documentation](modeling_smolvlm.py_docs.md)

### `BytesIO`

Occurrences: 1

Context: ... from PIL import Image         >>> from io import BytesIO          >>> from transformers import AutoProcess...

[View in documentation](modeling_smolvlm.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_smolvlm.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_smolvlm.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationConfig, Gener...

[View in documentation](modeling_smolvlm.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_smolvlm.py_docs.md)

### `FloatTensor`

Occurrences: 29

Context: ...d_dim)      def forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch...

[View in documentation](modeling_smolvlm.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationConfig, GenerationMixin from ...masking_utils import cre...

[View in documentation](modeling_smolvlm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...Cache from ...generation import GenerationConfig, GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_smolvlm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # Written by Orr ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `Image`

Occurrences: 1

Context: ...     >>> import torch         >>> from PIL import Image         >>> from io import BytesIO          >>> f...

[View in documentation](modeling_smolvlm.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...onAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...def inputs_merger(         self, input_ids: torch.LongTensor, inputs_embeds: torch.Tensor, image_hidden_states...

[View in documentation](modeling_smolvlm.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_smolvlm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([SmolVLMEncoderLayer(config) for _ in range(confi...

[View in documentation](modeling_smolvlm.py_docs.md)

### `Optional`

Occurrences: 46

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_smolvlm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 1

Context: ... is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of variable     resolution.    ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMBaseModelOutputWithPast`

Occurrences: 3

Context: ...to speed up sequential decoding).     """ ) class SmolVLMBaseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class SmolVLMCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMConfig`

Occurrences: 5

Context: ...port AutoModel from .configuration_smolvlm import SmolVLMConfig, SmolVLMVisionConfig   logger = logging.get_logge...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMConnector`

Occurrences: 2

Context: ...ard(self, x):         return self.proj(x)   class SmolVLMConnector(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMEncoder`

Occurrences: 2

Context: ...dden_states          return hidden_states   class SmolVLMEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMEncoderLayer`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class SmolVLMEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMForConditionalGeneration`

Occurrences: 2

Context: ... a language modeling head on top.     """ ) class SmolVLMForConditionalGeneration(SmolVLMPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMModel`

Occurrences: 3

Context: ...coder and Llama3 language decoder     """ ) class SmolVLMModel(SmolVLMPreTrainedModel):     """     A subclass o...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMPreTrainedModel`

Occurrences: 5

Context: ...ging.get_logger(__name__)   @auto_docstring class SmolVLMPreTrainedModel(PreTrainedModel):     config: SmolVLMConfig     b...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMSimpleMLP`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class SmolVLMSimpleMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMVisionAttention`

Occurrences: 4

Context: ...nt_checkpointing = True     _no_split_modules = ["SmolVLMVisionAttention", "SmolVLMDecoderLayer"]     _skip_keys_device_pl...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMVisionEmbeddings`

Occurrences: 2

Context: ...ue     _supports_attention_backend = True   class SmolVLMVisionEmbeddings(nn.Module):     """     This is a modified versio...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMVisionMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class SmolVLMVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SmolVLMVisionTransformer`

Occurrences: 3

Context: ...l outputting raw image embedding.     """ ) class SmolVLMVisionTransformer(SmolVLMPreTrainedModel):     config: SmolVLMVisio...

[View in documentation](modeling_smolvlm.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_smolvlm.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modeling_smolvlm.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_smolvlm.py_docs.md)

### `__init__`

Occurrences: 20

Context: ... images of variable resolutions.     """      def __init__(self, config: SmolVLMVisionConfig):         super...

[View in documentation](modeling_smolvlm.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_smolvlm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...nputs = processor.apply_chat_template([messages], add_generation_prompt=True)          >>> # Generate         >>> generat...

[View in documentation](modeling_smolvlm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  }         ... ]          >>> inputs = processor.apply_chat_template([messages], add_generation_prompt=True)          ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_smolvlm.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_smolvlm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_smolvlm.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from ...uti...

[View in documentation](modeling_smolvlm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: SmolVLMConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_smolvlm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...kens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ...device=pixel_values.device         )          for batch_idx, p_attn_mask in enumerate(patch_attention_mask): ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ..._mask: torch.BoolTensor) -> torch.Tensor:         batch_size, _, max_im_h, max_im_w = pixel_values.shape      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `block_idx`

Occurrences: 2

Context: ...   local_idx = (row_cum - 1) % patch_size         block_idx = block_offset.unsqueeze(1) + chunk_idx          ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `block_offset`

Occurrences: 2

Context: ...er_sample.cumsum(dim=0), (1, 0), value=0)         block_offset = offsets[:-1]         row_cum = image_mask.cumsu...

[View in documentation](modeling_smolvlm.py_docs.md)

### `blocks_per_sample`

Occurrences: 2

Context: ...e> tokens not divisible by patch_size.")          blocks_per_sample = num_image_tokens // patch_size          offsets...

[View in documentation](modeling_smolvlm.py_docs.md)

### `bucket_coords_h`

Occurrences: 2

Context: ...onal_coords_w.to(pixel_values.dtype)              bucket_coords_h = torch.bucketize(fractional_coords_h, boundaries...

[View in documentation](modeling_smolvlm.py_docs.md)

### `bucket_coords_w`

Occurrences: 2

Context: ...nal_coords_h, boundaries, right=True)             bucket_coords_w = torch.bucketize(fractional_coords_w, boundaries...

[View in documentation](modeling_smolvlm.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_smolvlm.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_smolvlm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...(     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from ...utils.generic import chec...

[View in documentation](modeling_smolvlm.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple,     logging, ) from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_smolvlm.py_docs.md)

### `chunk_idx`

Occurrences: 2

Context: ...      row_cum = image_mask.cumsum(dim=-1)         chunk_idx = (row_cum - 1) // patch_size         local_idx =...

[View in documentation](modeling_smolvlm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_smolvlm.py_docs.md)

### `configuration_smolvlm`

Occurrences: 1

Context: ...k_model_inputs from ..auto import AutoModel from .configuration_smolvlm import SmolVLMConfig, SmolVLMVisionConfig   logge...

[View in documentation](modeling_smolvlm.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...fig, GenerationMixin from ...masking_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_smolvlm.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...idden_state=hidden_states)   @auto_docstring(     custom_intro="""     The SmolVLM Vision Transformer Model outp...

[View in documentation](modeling_smolvlm.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_smolvlm.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_smolvlm.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_smolvlm.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...TB/SmolVLM2-2.2B-Instruct", dtype=torch.bfloat16, device_map="auto")          >>> # Create inputs         >>> ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `disable_input_require_grads`

Occurrences: 2

Context: ...     make_inputs_require_grads         )      def disable_input_require_grads(self):         self._text_require_grads_hook.remo...

[View in documentation](modeling_smolvlm.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ing(position_ids)         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...nConfig):         super().__init__()         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_smolvlm.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"}      def __init__(self, config):        ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `enable_input_require_grads`

Occurrences: 2

Context: ...image_token_id          self.post_init()      def enable_input_require_grads(self):         """         Enables the gradients ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             layer_outputs = encod...

[View in documentation](modeling_smolvlm.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...ion_mask=patch_attention_mask,         )          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_smolvlm.py_docs.md)

### `fake_token_around_image`

Occurrences: 2

Context: ...- The text token sequence is: `tok_1 tok_2 tok_3 <fake_token_around_image> <image> <image> ... <image> <fake_token_around_i...

[View in documentation](modeling_smolvlm.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...batch_size, max_nb_patches_h * max_nb_patches_w), fill_value=0, device=pixel_values.device         )          ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `forward`

Occurrences: 12

Context: ...ding(self.num_positions, self.embed_dim)      def forward(self, pixel_values: torch.FloatTensor, patch_atte...

[View in documentation](modeling_smolvlm.py_docs.md)

### `fractional_coords_h`

Occurrences: 6

Context: ...tion_ids.device, dtype=torch.float32)             fractional_coords_h = h_indices * step_h             fractional_coord...

[View in documentation](modeling_smolvlm.py_docs.md)

### `fractional_coords_w`

Occurrences: 6

Context: ...ctional_coords_h = h_indices * step_h             fractional_coords_w = w_indices * step_w              fractional_coor...

[View in documentation](modeling_smolvlm.py_docs.md)

### `from`

Occurrences: 28

Context: ...#           This file was automatically generated from src/transformers/models/smolvlm/modular_smolvlm.p...

[View in documentation](modeling_smolvlm.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...ector(config)         self.text_model = AutoModel.from_config(config.text_config)          self.image_seq_len =...

[View in documentation](modeling_smolvlm.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...l.text_model.generation_config = GenerationConfig.from_model_config(config)          # Initialize weights and apply f...

[View in documentation](modeling_smolvlm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...isco.jpg")          >>> processor = AutoProcessor.from_pretrained("HuggingFaceTB/SmolVLM2-2.2B-Instruct")         >...

[View in documentation](modeling_smolvlm.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ..._prompt=True)          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=256)   ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `generated_texts`

Occurrences: 2

Context: ...enerate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_smolvlm.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...t_config.vocab_size         self.model.text_model.generation_config = GenerationConfig.from_model_config(config)     ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...uts_embeds)         return merged_embeds      def get_image_features(         self, pixel_values: torch.FloatTensor, p...

[View in documentation](modeling_smolvlm.py_docs.md)

### `get_input_embeddings`

Occurrences: 10

Context: ...rm(embed_dim, eps=config.layer_norm_eps)      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_smolvlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...VLMConfig, SmolVLMVisionConfig   logger = logging.get_logger(__name__)   @auto_docstring class SmolVLMPreTrain...

[View in documentation](modeling_smolvlm.py_docs.md)

### `get_lowest_module`

Occurrences: 3

Context: ...sion model's embeddings.         """          def get_lowest_module(module):             if len(list(module.children(...

[View in documentation](modeling_smolvlm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `h_indices`

Occurrences: 2

Context: ...         step_w = 1.0 / nb_patches_w              h_indices = torch.arange(nb_patches_h, device=position_ids....

[View in documentation](modeling_smolvlm.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_smolvlm.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_smolvlm.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...of image hidden states of size (1, image_seq_len, hidden_dim), where 1 is for batch_size of 1 image and hidden...

[View in documentation](modeling_smolvlm.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...uper().__init__()         self.embed_dim = config.hidden_size         self.image_size = config.image_size      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...l = False      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ...ing the padding images i.e. pixel_values of size (image_batch_size, 3, height, width) where         image_batch_size...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_embeds`

Occurrences: 3

Context: ... = block_offset.unsqueeze(1) + chunk_idx          image_embeds = torch.zeros_like(inputs_embeds)         image_e...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_hidden_states`

Occurrences: 45

Context: ...      input) to speed up sequential decoding.     image_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_mask`

Occurrences: 10

Context: ....shape          if input_ids is None:             image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_seq_len`

Occurrences: 3

Context: ...del.from_config(config.text_config)          self.image_seq_len = int(             ((config.vision_config.image_s...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_size`

Occurrences: 14

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_token_id`

Occurrences: 9

Context: .../ (config.scale_factor**2)         )         self.image_token_id = self.config.image_token_id          self.post_i...

[View in documentation](modeling_smolvlm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...lForImageTextToText         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modeling_smolvlm.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_smolvlm.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=patch_a...

[View in documentation](modeling_smolvlm.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...ings(value)      def inputs_merger(         self, input_ids: torch.LongTensor, inputs_embeds: torch.Tensor, i...

[View in documentation](modeling_smolvlm.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...SmolVLMConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_smolvlm.py_docs.md)

### `input_size`

Occurrences: 2

Context: ...self, config):         super().__init__()         input_size = config.vision_config.hidden_size * (config.scal...

[View in documentation](modeling_smolvlm.py_docs.md)

### `inputs_embeds`

Occurrences: 28

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_smolvlm.py_docs.md)

### `inputs_merger`

Occurrences: 4

Context: ...cs3Model. We do *not* remove or block the call to inputs_merger     in forward. Instead, we override inputs_merge...

[View in documentation](modeling_smolvlm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_smolvlm.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...lf.embed_dim)          # Ignore copy         self.is_causal = False      def forward(         self,         h...

[View in documentation](modeling_smolvlm.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ....dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_smolvlm.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_smolvlm.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...s = layer_outputs          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring(     custom_intr...

[View in documentation](modeling_smolvlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = SmolVLMVisionMLP(config)     ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...    for encoder_layer in self.layers:             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_smolvlm.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"} ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> # Note that passing the image urls (...

[View in documentation](modeling_smolvlm.py_docs.md)

### `local_idx`

Occurrences: 2

Context: ...  chunk_idx = (row_cum - 1) // patch_size         local_idx = (row_cum - 1) % patch_size         block_idx = ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_smolvlm.py_docs.md)

### `make_inputs_require_grads`

Occurrences: 6

Context: ...t_module(list(module.children())[0])          def make_inputs_require_grads(module, input, output):             output.requir...

[View in documentation](modeling_smolvlm.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... import GenerationConfig, GenerationMixin from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_heights`

Occurrences: 1

Context: ... image padding -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_num_images is the ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_im_h`

Occurrences: 2

Context: ...olTensor) -> torch.Tensor:         batch_size, _, max_im_h, max_im_w = pixel_values.shape          patch_emb...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_im_w`

Occurrences: 2

Context: ...-> torch.Tensor:         batch_size, _, max_im_h, max_im_w = pixel_values.shape          patch_embeds = self...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_nb_patches_h`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_nb_patches_w`

Occurrences: 2

Context: ...ten(2).transpose(1, 2)          max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, max_im_w // self.p...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batc...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_num_images`

Occurrences: 3

Context: ...     the model have image padding -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_nu...

[View in documentation](modeling_smolvlm.py_docs.md)

### `max_widths`

Occurrences: 1

Context: ...g -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_num_images is the maximum numb...

[View in documentation](modeling_smolvlm.py_docs.md)

### `merged_embeds`

Occurrences: 2

Context: ...x[image_mask], local_idx[image_mask], :]          merged_embeds = torch.where(image_mask.unsqueeze(-1), image_emb...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modality_projection`

Occurrences: 2

Context: ...f.scale_factor = config.scale_factor         self.modality_projection = SmolVLMSimpleMLP(config)      def pixel_shuffle...

[View in documentation](modeling_smolvlm.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ved to the model, we can remove this fn)          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modelign_siglip`

Occurrences: 1

Context: ...    """     This is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of varia...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_smolvlm.py_docs.md)

### `modular_smolvlm`

Occurrences: 2

Context: ...ly generated from src/transformers/models/smolvlm/modular_smolvlm.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_smolvlm.py_docs.md)

### `nb_patches_h`

Occurrences: 3

Context: ...k in enumerate(patch_attention_mask):             nb_patches_h = p_attn_mask[:, 0].sum()             nb_patches_...

[View in documentation](modeling_smolvlm.py_docs.md)

### `nb_patches_w`

Occurrences: 3

Context: ...b_patches_h = p_attn_mask[:, 0].sum()             nb_patches_w = p_attn_mask[0].sum()              step_h = 1.0 ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `nb_values_per_image`

Occurrences: 2

Context: ...dding images - padding images are full 0.         nb_values_per_image = pixel_values.shape[1:].numel()         real_ima...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Smo...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ... input_ids == self.config.image_token_id          num_image_tokens = image_mask.sum(dim=1)         if not torch.all(...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_images`

Occurrences: 5

Context: ...the output of the image embeddings, `(batch_size, num_images,         sequence_length, hidden_size)`.         ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_images_per_sample`

Occurrences: 1

Context: ...h) where         image_batch_size would be 7 when num_images_per_sample=[1, 3, 1, 2] and max_num_images would be 3.      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...= self.image_size // self.patch_size         self.num_patches = self.num_patches_per_side**2         self.num_p...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_patches_per_side`

Occurrences: 5

Context: ...         padding="valid",         )          self.num_patches_per_side = self.image_size // self.patch_size         self...

[View in documentation](modeling_smolvlm.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...tches = self.num_patches_per_side**2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modeling_smolvlm.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_smolvlm.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_smolvlm.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_smolvlm.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...ig.hidden_size * (config.scale_factor**2)         output_size = config.text_config.hidden_size         self.pro...

[View in documentation](modeling_smolvlm.py_docs.md)

### `p_attn_mask`

Occurrences: 4

Context: ...l_values.device         )          for batch_idx, p_attn_mask in enumerate(patch_attention_mask):             n...

[View in documentation](modeling_smolvlm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...       self.padding_idx = self.config.text_config.pad_token_id         self.vocab_size = self.config.text_config...

[View in documentation](modeling_smolvlm.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.padding_idx = self.config.text_config.pad_token_id         se...

[View in documentation](modeling_smolvlm.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...DecoderLayer"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modeling_smolvlm.py_docs.md)

### `patch_attention_mask`

Occurrences: 17

Context: ...ef forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch...

[View in documentation](modeling_smolvlm.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_smolvlm.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ... max_im_h, max_im_w = pixel_values.shape          patch_embeds = self.patch_embedding(pixel_values)         embe...

[View in documentation](modeling_smolvlm.py_docs.md)

### `patch_size`

Occurrences: 26

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_smolvlm.py_docs.md)

### `patches_subgrid`

Occurrences: 4

Context: ...ze = self.config.vision_config.patch_size         patches_subgrid = pixel_attention_mask.unfold(dimension=1, size=p...

[View in documentation](modeling_smolvlm.py_docs.md)

### `pixel_attention_mask`

Occurrences: 24

Context: ...s(         self, pixel_values: torch.FloatTensor, pixel_attention_mask: Optional[torch.LongTensor] = None     ):        ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...ty_projection = SmolVLMSimpleMLP(config)      def pixel_shuffle(self, x, scale_factor=2):         bsz, seq, embed...

[View in documentation](modeling_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 48

Context: ...positions, self.embed_dim)      def forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.B...

[View in documentation](modeling_smolvlm.py_docs.md)

### `pos_ids`

Occurrences: 2

Context: ...al_coords_w, boundaries, right=True)              pos_ids = (bucket_coords_h[:, None] * self.num_patches_pe...

[View in documentation](modeling_smolvlm.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_smolvlm.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...ide, device=pixel_values.device         )         position_ids = torch.full(             size=(batch_size, max_n...

[View in documentation](modeling_smolvlm.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...ken_id = self.config.image_token_id          self.post_init()      def enable_input_require_grads(self):     ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ... self.patch_size = config.patch_size         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_smolvlm.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_smolvlm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modeling_smolvlm.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `real_images_inds`

Occurrences: 5

Context: ...er_image = pixel_values.shape[1:].numel()         real_images_inds = (pixel_values == 0.0).sum(dim=(-1, -2, -3)) != ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `register_forward_hook`

Occurrences: 4

Context: ..._require_grads_hook = self.get_input_embeddings().register_forward_hook(make_inputs_require_grads)         self._vision_r...

[View in documentation](modeling_smolvlm.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_smolvlm.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...omment-1913675032          Override to set output.requires_grad = True for both the decoder's and vision model's ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `requires_grad_`

Occurrences: 2

Context: ..._grads(module, input, output):             output.requires_grad_(True)          self._text_require_grads_hook = se...

[View in documentation](modeling_smolvlm.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_smolvlm.py_docs.md)

### `row_cum`

Occurrences: 3

Context: ...ue=0)         block_offset = offsets[:-1]         row_cum = image_mask.cumsum(dim=-1)         chunk_idx = (...

[View in documentation](modeling_smolvlm.py_docs.md)

### `scale_factor`

Occurrences: 13

Context: ...size = config.vision_config.hidden_size * (config.scale_factor**2)         output_size = config.text_config.hidd...

[View in documentation](modeling_smolvlm.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = SmolVLMVisionAttention(config)         self.lay...

[View in documentation](modeling_smolvlm.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_smolvlm.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_smolvlm.py_docs.md)

### `set_input_embeddings`

Occurrences: 5

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, value):         self.embeddings = value    ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ted_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)          >>> print(generated_texts)        ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_smolvlm.py_docs.md)

### `step_h`

Occurrences: 2

Context: ... nb_patches_w = p_attn_mask[0].sum()              step_h = 1.0 / nb_patches_h             step_w = 1.0 / n...

[View in documentation](modeling_smolvlm.py_docs.md)

### `step_w`

Occurrences: 2

Context: ...          step_h = 1.0 / nb_patches_h             step_w = 1.0 / nb_patches_w              h_indices = tor...

[View in documentation](modeling_smolvlm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["SmolVLMVisionAtt...

[View in documentation](modeling_smolvlm.py_docs.md)

### `text_config`

Occurrences: 8

Context: ...fig.scale_factor**2)         output_size = config.text_config.hidden_size         self.proj = nn.Linear(input_s...

[View in documentation](modeling_smolvlm.py_docs.md)

### `text_model`

Occurrences: 10

Context: ...connector = SmolVLMConnector(config)         self.text_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ... self.embeddings = value      @check_model_inputs(tie_last_hidden_states=False)     def forward(         self,         pix...

[View in documentation](modeling_smolvlm.py_docs.md)

### `torch`

Occurrences: 93

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/smolvlm/modular_smolvlm.py. #             ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...sor, AutoModelForImageTextToText         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modeling_smolvlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_smolvlm.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_smolvlm.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.training and self.text_model.gra...

[View in documentation](modeling_smolvlm.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `vector_fake_tok_around_image`

Occurrences: 1

Context: ...sequence: `vector_tok_1 vector_tok_2 vector_tok_3 vector_fake_tok_around_image {sequence of image_seq_len image hidden states} v...

[View in documentation](modeling_smolvlm.py_docs.md)

### `vector_fake_toke_around_image`

Occurrences: 1

Context: ...e {sequence of image_seq_len image hidden states} vector_fake_toke_around_image vector_tok_4`. That sequence is fed to the LM.   ...

[View in documentation](modeling_smolvlm.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...   super().__init__()         input_size = config.vision_config.hidden_size * (config.scale_factor**2)         ou...

[View in documentation](modeling_smolvlm.py_docs.md)

### `vision_model`

Occurrences: 5

Context: ... self.config.text_config.vocab_size          self.vision_model = SmolVLMVisionTransformer._from_config(config.vi...

[View in documentation](modeling_smolvlm.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...self.config.text_config.pad_token_id         self.vocab_size = self.config.text_config.vocab_size          sel...

[View in documentation](modeling_smolvlm.py_docs.md)

### `w_indices`

Occurrences: 2

Context: ...tion_ids.device, dtype=torch.float32)             w_indices = torch.arange(nb_patches_w, device=position_ids....

[View in documentation](modeling_smolvlm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t_checkpointing and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modeling_smolvlm.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...eeze(1) + chunk_idx          image_embeds = torch.zeros_like(inputs_embeds)         image_embeds[image_mask] =...

[View in documentation](modeling_smolvlm.py_docs.md)

