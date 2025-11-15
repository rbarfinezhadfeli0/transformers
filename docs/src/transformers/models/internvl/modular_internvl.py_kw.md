# Keywords: modular_internvl.py

**File**: `src/transformers/models/internvl/modular_internvl.py`
**Keywords extracted**: 214

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling...

[View in documentation](modular_internvl.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_internvl.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText          >>> torch_device = "cuda"         >>> pr...

[View in documentation](modular_internvl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoProcessor, AutoModelForImageTextToText          >>> torch_d...

[View in documentation](modular_internvl.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modular_internvl.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_internvl.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,     ) -> torch.Tensor:         _, _, hei...

[View in documentation](modular_internvl.py_docs.md)

### `CLIPMLP`

Occurrences: 2

Context: ...eck_model_inputs from ..clip.modeling_clip import CLIPMLP from ..janus.modeling_janus import JanusVisionAtt...

[View in documentation](modular_internvl.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_internvl.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modular_internvl.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...tWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         A...

[View in documentation](modular_internvl.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...utils import Cache from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLCausalLMOutputWithPast`

Occurrences: 1

Context: ...l_values is not None else None,         )   class InternVLCausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class In...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLConfig`

Occurrences: 2

Context: ...ainedModel, ) from .configuration_internvl import InternVLConfig, InternVLVisionConfig   logger = logging.get_logg...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLForConditionalGeneration`

Occurrences: 2

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class InternVLForConditionalGeneration(LlavaForConditionalGeneration):     def forward(*...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLModel`

Occurrences: 2

Context: ...hPast(LlavaModelOutputWithPast):     pass   class InternVLModel(LlavaModel):     def pixel_shuffle(self, vision_f...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLModelOutputWithPast`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class InternVLModelOutputWithPast(LlavaModelOutputWithPast):     pass   class Inter...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLMultiModalProjector`

Occurrences: 1

Context: ...ideo"]   INTERNVL_INPUTS_DOCSTRING = None   class InternVLMultiModalProjector(nn.Module):     def __init__(self, config: Intern...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLPreTrainedModel`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class InternVLPreTrainedModel(LlavaPreTrainedModel):     input_modalities = ["i...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionAttention`

Occurrences: 3

Context: ...rnVLVisionRMSNorm(LlamaRMSNorm):     pass   class InternVLVisionAttention(JanusVisionAttention):     def __init__(self, con...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionEmbeddings`

Occurrences: 3

Context: ...ob/master/timm/models/vision_transformer.py class InternVLVisionEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionEncoder`

Occurrences: 2

Context: ...idden_states          return layer_output   class InternVLVisionEncoder(nn.Module):     def __init__(self, config: Intern...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionLayer`

Occurrences: 5

Context: ...rNorm, "rms_norm": InternVLVisionRMSNorm}   class InternVLVisionLayer(GradientCheckpointingLayer):     """This correspo...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionMLP`

Occurrences: 2

Context: ...n embeddings, (patch_height, patch_width)   class InternVLVisionMLP(CLIPMLP):     pass   NORM2FN = {"layer_norm": nn....

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionModel`

Occurrences: 3

Context: ...(     custom_intro="""     Class for outputs of [`InternVLVisionModel`].     """ ) class InternVLVisionModelOutputWithP...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionModelOutputWithPooling`

Occurrences: 3

Context: ...tputs of [`InternVLVisionModel`].     """ ) class InternVLVisionModelOutputWithPooling(BaseModelOutputWithPooling):     r"""     pooler_...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionPatchEmbeddings`

Occurrences: 2

Context: ...* token         will be returned.     """   class InternVLVisionPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionPreTrainedModel`

Occurrences: 3

Context: ...=hidden_states,         )   @auto_docstring class InternVLVisionPreTrainedModel(PreTrainedModel):     config: InternVLVisionConfi...

[View in documentation](modular_internvl.py_docs.md)

### `InternVLVisionRMSNorm`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class InternVLVisionRMSNorm(LlamaRMSNorm):     pass   class InternVLVisionAtt...

[View in documentation](modular_internvl.py_docs.md)

### `JanusVisionAttention`

Occurrences: 2

Context: ...import CLIPMLP from ..janus.modeling_janus import JanusVisionAttention from ..llama.modeling_llama import LlamaRMSNorm f...

[View in documentation](modular_internvl.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...(CLIPMLP):     pass   NORM2FN = {"layer_norm": nn.LayerNorm, "rms_norm": InternVLVisionRMSNorm}   class Inter...

[View in documentation](modular_internvl.py_docs.md)

### `LlamaRMSNorm`

Occurrences: 2

Context: ...isionAttention from ..llama.modeling_llama import LlamaRMSNorm from ..llava.modeling_llava import (     LlavaCau...

[View in documentation](modular_internvl.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,   ...

[View in documentation](modular_internvl.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTraine...

[View in documentation](modular_internvl.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel, ) from .configuration_...

[View in documentation](modular_internvl.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...    LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel, ) from .configuration_internvl import InternVLCo...

[View in documentation](modular_internvl.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_internvl.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([InternVLVisionLayer(config) for i in range(confi...

[View in documentation](modular_internvl.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_internvl.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_internvl.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging, torch...

[View in documentation](modular_internvl.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_internvl.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modular_internvl.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...nVLVisionAttention(JanusVisionAttention):     def __init__(self, config: InternVLVisionConfig):         supe...

[View in documentation](modular_internvl.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_internvl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... inputs = processor.apply_chat_template(messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](modular_internvl.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modular_internvl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(messages, add_generation_prompt=True, tokenize=Tr...

[View in documentation](modular_internvl.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scale,             is_c...

[View in documentation](modular_internvl.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_internvl.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modular_internvl.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...sor], tuple[torch.Tensor, torch.Tensor]]:         attention_output, _ = self.attention(             self.layernorm_b...

[View in documentation](modular_internvl.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modular_internvl.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...   key_states = key     value_states = value      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modular_internvl.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from ...uti...

[View in documentation](modular_internvl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: InternVLVisionConfig     base_model_prefix = "internvl_vision"     main_input_name = "pixel_...

[View in documentation](modular_internvl.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...wargs: Unpack[TransformersKwargs],     ):         batch_size, seq_len, _ = hidden_states.size()          query...

[View in documentation](modular_internvl.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,     ) -> torc...

[View in documentation](modular_internvl.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...re_select_strategy: Optional[str] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_internvl.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling_layers import Gradi...

[View in documentation](modular_internvl.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from ...utils.generic import ...

[View in documentation](modular_internvl.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modular_internvl.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import check_model_inputs from ..clip.modeling_clip import CLIPMLP from ..j...

[View in documentation](modular_internvl.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modular_internvl.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modular_internvl.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modular_internvl.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...= embeddings * (1 - w) + mask_tokens * w          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modular_internvl.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...ons and # limitations under the License.   import collections.abc from collections.abc import Callable from datacla...

[View in documentation](modular_internvl.py_docs.md)

### `configuration_internvl`

Occurrences: 1

Context: ...OutputWithPast,     LlavaPreTrainedModel, ) from .configuration_internvl import InternVLConfig, InternVLVisionConfig   log...

[View in documentation](modular_internvl.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...t, attn_weights   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`InternVLVisionMode...

[View in documentation](modular_internvl.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_internvl.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_internvl.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...OpenGVLab/InternVL3-1B-hf", dtype=torch.bfloat16, device_map=torch_device         ... )          >>> messages ...

[View in documentation](modular_internvl.py_docs.md)

### `downsample_ratio`

Occurrences: 5

Context: ...config.vision_config.hidden_size * int(1 / config.downsample_ratio) ** 2)         self.linear_1 = nn.Linear(        ...

[View in documentation](modular_internvl.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modular_internvl.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...         self.q_norm = InternVLVisionRMSNorm(self.embed_dim) if qk_norm else nn.Identity()         self.k_nor...

[View in documentation](modular_internvl.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ked (1) and which aren't (0).         """         embedding_output, _ = self.embeddings(pixel_values, bool_masked_po...

[View in documentation](modular_internvl.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...values, bool_masked_pos=bool_masked_pos)          encoder_outputs = self.encoder(embedding_output)         sequence...

[View in documentation](modular_internvl.py_docs.md)

### `feature_size`

Occurrences: 3

Context: ...      channels = vision_features.shape[1]         feature_size = int(channels**0.5)         batch_size = vision_...

[View in documentation](modular_internvl.py_docs.md)

### `forward`

Occurrences: 10

Context: ...embed_dim) if qk_norm else nn.Identity()      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_internvl.py_docs.md)

### `from`

Occurrences: 21

Context: ...tions under the License.   import collections.abc from collections.abc import Callable from dataclasses ...

[View in documentation](modular_internvl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ce = "cuda"         >>> processor = AutoProcessor.from_pretrained("OpenGVLab/InternVL3-1B-hf")         >>> model = ...

[View in documentation](modular_internvl.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...return_tensors="pt").to(torch_device)         >>> generate_ids = model.generate(**inputs, max_new_tokens=200)   ...

[View in documentation](modular_internvl.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...iguous()          return vision_features      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_internvl.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modular_internvl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...VLConfig, InternVLVisionConfig   logger = logging.get_logger(__name__)   def eager_attention_forward(     modu...

[View in documentation](modular_internvl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_internvl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modular_internvl.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...reshape(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)         key_states = key_states....

[View in documentation](modular_internvl.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...s = None         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def interpolate_pos_encoding(self, embeddin...

[View in documentation](modular_internvl.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Average of the last layer hidden stat...

[View in documentation](modular_internvl.py_docs.md)

### `hidden_states`

Occurrences: 30

Context: ...dentity()      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_internvl.py_docs.md)

### `image_features`

Occurrences: 9

Context: ...g.text_config.hidden_size)      def forward(self, image_features):         hidden_states = self.layer_norm(image_f...

[View in documentation](modular_internvl.py_docs.md)

### `image_hidden_states`

Occurrences: 1

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_internvl.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`.         """         vision_feature_...

[View in documentation](modular_internvl.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modular_internvl.py_docs.md)

### `init_values`

Occurrences: 3

Context: ....hidden_size, eps=config.layer_norm_eps)          init_values = config.layer_scale_init_value         self.lamb...

[View in documentation](modular_internvl.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_internvl.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_internvl.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ..._vision"     main_input_name = "pixel_values"     input_modalities = ["image", "video"]     supports_gradient_checkp...

[View in documentation](modular_internvl.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         visi...

[View in documentation](modular_internvl.py_docs.md)

### `internvl_vision`

Occurrences: 1

Context: ...ig: InternVLVisionConfig     base_model_prefix = "internvl_vision"     main_input_name = "pixel_values"     input_m...

[View in documentation](modular_internvl.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modular_internvl.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...        # Needed for flash attention         self.is_causal = False         qk_norm = config.use_qk_norm     ...

[View in documentation](modular_internvl.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modular_internvl.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...d_dim) if qk_norm else nn.Identity()         self.k_norm = InternVLVisionRMSNorm(self.embed_dim) if qk_nor...

[View in documentation](modular_internvl.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...f.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states = self.v_proj...

[View in documentation](modular_internvl.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modular_internvl.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = key     value_states = value      attn_weights ...

[View in documentation](modular_internvl.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_internvl.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,         )   @auto_docstring class ...

[View in documentation](modular_internvl.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...  ) -> Union[tuple, BaseModelOutput]:         for layer_module in self.layer:             hidden_states = layer_...

[View in documentation](modular_internvl.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...nternVLVisionMLP(CLIPMLP):     pass   NORM2FN = {"layer_norm": nn.LayerNorm, "rms_norm": InternVLVisionRMSNorm...

[View in documentation](modular_internvl.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...[config.norm_type](config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = NORM2FN[config.no...

[View in documentation](modular_internvl.py_docs.md)

### `layer_output`

Occurrences: 10

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)          la...

[View in documentation](modular_internvl.py_docs.md)

### `layer_scale_init_value`

Occurrences: 3

Context: ...fig.layer_norm_eps)          init_values = config.layer_scale_init_value         self.lambda_1 = nn.Parameter(init_values ...

[View in documentation](modular_internvl.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = NORM2FN[config.norm_type](config.hidden_size, e...

[View in documentation](modular_internvl.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...implementations for different models         self.layernorm_before = NORM2FN[config.norm_type](config.hidden_size, e...

[View in documentation](modular_internvl.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...fig     base_model_prefix = "internvl_vision"     main_input_name = "pixel_values"     input_modalities = ["image",...

[View in documentation](modular_internvl.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...       if config.use_mask_token:             self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modular_internvl.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modular_internvl.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_internvl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=200)         >>> print(processor.decode(generate_...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...ils.generic import check_model_inputs from ..clip.modeling_clip import CLIPMLP from ..janus.modeling_janus import...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_janus`

Occurrences: 1

Context: ... ..clip.modeling_clip import CLIPMLP from ..janus.modeling_janus import JanusVisionAttention from ..llama.modeling...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...ng_janus import JanusVisionAttention from ..llama.modeling_llama import LlamaRMSNorm from ..llava.modeling_llava i...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...a.modeling_llama import LlamaRMSNorm from ..llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modular_internvl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_internvl.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...ti-modal projector         vision_features = self.multi_modal_projector(vision_features)         return vision_features  ...

[View in documentation](modular_internvl.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size[0]         new_width ...

[View in documentation](modular_internvl.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...new_height = height // self.patch_size[0]         new_width = width // self.patch_size[1]          sqrt_num_p...

[View in documentation](modular_internvl.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ions": InternVLVisionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_internvl.py_docs.md)

### `norm_type`

Occurrences: 2

Context: ...ls         self.layernorm_before = NORM2FN[config.norm_type](config.hidden_size, eps=config.layer_norm_eps)  ...

[View in documentation](modular_internvl.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modular_internvl.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ... = query_states.reshape(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)         key_state...

[View in documentation](modular_internvl.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...InternVLVisionLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modular_internvl.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`.         """         v...

[View in documentation](modular_internvl.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...        super().__init__(config)         del self.num_key_value_groups          # Needed for flash attention         sel...

[View in documentation](modular_internvl.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ... config.num_channels, config.hidden_size          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modular_internvl.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modular_internvl.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_internvl.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...:             self.mask_token = None         self.patch_embeddings = InternVLVisionPatchEmbeddings(config)         s...

[View in documentation](modular_internvl.py_docs.md)

### `patch_height`

Occurrences: 4

Context: ...mbeddings = self.projection(pixel_values)         patch_height, patch_width = embeddings.shape[2], embeddings.sh...

[View in documentation](modular_internvl.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modular_internvl.py_docs.md)

### `patch_shape`

Occurrences: 3

Context: ...ze[1]) * (image_size[0] // patch_size[0])         patch_shape = (image_size[0] // patch_size[0], image_size[1] ...

[View in documentation](modular_internvl.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...):         super().__init__()         image_size, patch_size = config.image_size, config.patch_size         nu...

[View in documentation](modular_internvl.py_docs.md)

### `patch_width`

Occurrences: 4

Context: ...lf.projection(pixel_values)         patch_height, patch_width = embeddings.shape[2], embeddings.shape[3]       ...

[View in documentation](modular_internvl.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...  pass   class InternVLModel(LlavaModel):     def pixel_shuffle(self, vision_features: torch.Tensor, scale_factor...

[View in documentation](modular_internvl.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modular_internvl.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...Pooling(BaseModelOutputWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modular_internvl.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...se_absolute_position_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modular_internvl.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_internvl.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_internvl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_internvl.py_docs.md)

### `projection_dropout`

Occurrences: 1

Context: ...ojection_layer(attn_output)         output = self.projection_dropout(output)          return output, attn_weights   @d...

[View in documentation](modular_internvl.py_docs.md)

### `projection_layer`

Occurrences: 1

Context: ..., seq_len, self.embed_dim)          output = self.projection_layer(attn_output)         output = self.projection_dro...

[View in documentation](modular_internvl.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...n_size         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(config.text_co...

[View in documentation](modular_internvl.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...       qk_norm = config.use_qk_norm          self.q_norm = InternVLVisionRMSNorm(self.embed_dim) if qk_nor...

[View in documentation](modular_internvl.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states = self.k_proj(h...

[View in documentation](modular_internvl.py_docs.md)

### `qk_norm`

Occurrences: 3

Context: ... attention         self.is_causal = False         qk_norm = config.use_qk_norm          self.q_norm = Inter...

[View in documentation](modular_internvl.py_docs.md)

### `query_states`

Occurrences: 6

Context: ..._size, seq_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modular_internvl.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ter(init_values * torch.ones(config.hidden_size), requires_grad=True)         self.lambda_2 = nn.Parameter(init_v...

[View in documentation](modular_internvl.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to(torch_device)      ...

[View in documentation](modular_internvl.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to(torch_device)         >>> generate_ids =...

[View in documentation](modular_internvl.py_docs.md)

### `rms_norm`

Occurrences: 1

Context: ...   pass   NORM2FN = {"layer_norm": nn.LayerNorm, "rms_norm": InternVLVisionRMSNorm}   class InternVLVisionLa...

[View in documentation](modular_internvl.py_docs.md)

### `scale_factor`

Occurrences: 14

Context: ...ixel_shuffle(self, vision_features: torch.Tensor, scale_factor: float = 0.5):         """Perform pixel shuffle d...

[View in documentation](modular_internvl.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...k[TransformersKwargs],     ):         batch_size, seq_len, _ = hidden_states.size()          query_states =...

[View in documentation](modular_internvl.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = InternVLVisionAttent...

[View in documentation](modular_internvl.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modular_internvl.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ..._outputs = self.encoder(embedding_output)         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modular_internvl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...(generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True))         The images depict the Statue of Li...

[View in documentation](modular_internvl.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_internvl.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ... new_width = width // self.patch_size[1]          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modular_internvl.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...LlavaForConditionalGeneration):     def forward(**super_kwargs):         r"""         Example:          ```pytho...

[View in documentation](modular_internvl.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...es"     input_modalities = ["image", "video"]     supports_gradient_checkpointing = True     _no_split_modules = ["InternVLVisionLa...

[View in documentation](modular_internvl.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...e * int(1 / config.downsample_ratio) ** 2, config.text_config.hidden_size         )         self.act = ACT2FN[c...

[View in documentation](modular_internvl.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modular_internvl.py_docs.md)

### `torch`

Occurrences: 50

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_internvl.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_internvl.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ocessor, AutoModelForImageTextToText          >>> torch_device = "cuda"         >>> processor = AutoProcessor.fr...

[View in documentation](modular_internvl.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...wargs, auto_docstring, can_return_tuple, logging, torch_int from ...utils.generic import check_model_inputs f...

[View in documentation](modular_internvl.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from transformers import AutoProcessor, AutoModelForImageTextToText...

[View in documentation](modular_internvl.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modular_internvl.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...ens             w = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modular_internvl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modular_internvl.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...lf.patch_embeddings.num_patches         if config.use_absolute_position_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modular_internvl.py_docs.md)

### `use_mask_token`

Occurrences: 1

Context: ...eros(1, 1, config.hidden_size))         if config.use_mask_token:             self.mask_token = nn.Parameter(torch...

[View in documentation](modular_internvl.py_docs.md)

### `use_mean_pooling`

Occurrences: 2

Context: ... (excluding the *[CLS]* token) if         *config.use_mean_pooling* is set to True. If set to False, then the final ...

[View in documentation](modular_internvl.py_docs.md)

### `use_qk_norm`

Occurrences: 1

Context: ...  self.is_causal = False         qk_norm = config.use_qk_norm          self.q_norm = InternVLVisionRMSNorm(self...

[View in documentation](modular_internvl.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_states = self.q_nor...

[View in documentation](modular_internvl.py_docs.md)

### `value_states`

Occurrences: 6

Context: ... = 0.0,     **kwargs, ):     key_states = key     value_states = value      attn_weights = torch.matmul(query, k...

[View in documentation](modular_internvl.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ..._()         self.layer_norm = nn.LayerNorm(config.vision_config.hidden_size * int(1 / config.downsample_ratio) **...

[View in documentation](modular_internvl.py_docs.md)

### `vision_feature_layer`

Occurrences: 15

Context: ...         pixel_values: torch.FloatTensor,         vision_feature_layer: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](modular_internvl.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 13

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](modular_internvl.py_docs.md)

### `vision_features`

Occurrences: 30

Context: ...nVLModel(LlavaModel):     def pixel_shuffle(self, vision_features: torch.Tensor, scale_factor: float = 0.5):       ...

[View in documentation](modular_internvl.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...         else:             vision_features = self.vision_model(pixel_values=pixel_values).hidden_states[vision_f...

[View in documentation](modular_internvl.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...e_layer == -1:             vision_features = self.vision_tower(pixel_values=pixel_values).last_hidden_state     ...

[View in documentation](modular_internvl.py_docs.md)

### `vision_transformer`

Occurrences: 3

Context: ...tman/pytorch-image-models/blob/master/timm/models/vision_transformer.py class InternVLVisionEmbeddings(nn.Module):    ...

[View in documentation](modular_internvl.py_docs.md)

