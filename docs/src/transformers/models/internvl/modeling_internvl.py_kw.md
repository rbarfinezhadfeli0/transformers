# Keywords: modeling_internvl.py

**File**: `src/transformers/models/internvl/modeling_internvl.py`
**Keywords extracted**: 236

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_internvl.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_internvl.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_internvl import InternVLConfi...

[View in documentation](modeling_internvl.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText          >>> torch_device = "cuda"         >>> pr...

[View in documentation](modeling_internvl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoProcessor, AutoModelForImageTextToText          >>> torch_d...

[View in documentation](modeling_internvl.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, BaseModelOutputWithPool...

[View in documentation](modeling_internvl.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_internvl.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ... import BaseModelOutput, BaseModelOutputWithPast, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_internvl.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,     ) -> torch.Tensor:         _, _, hei...

[View in documentation](modeling_internvl.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_internvl.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_internvl.py_docs.md)

### `FloatTensor`

Occurrences: 22

Context: ...tWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         A...

[View in documentation](modeling_internvl.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_internvl.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...l_forward_from_hub from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class InternVLCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLConfig`

Occurrences: 5

Context: ...ort AutoModel from .configuration_internvl import InternVLConfig, InternVLVisionConfig   @use_kernel_forward_from_...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLForConditionalGeneration`

Occurrences: 2

Context: ...on backbone and a language model.     """ ) class InternVLForConditionalGeneration(InternVLPreTrainedModel, GenerationMixin):     _c...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class InternVLModel(InternVLPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class InternVLModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLMultiModalProjector`

Occurrences: 2

Context: ...ue     _supports_attention_backend = True   class InternVLMultiModalProjector(nn.Module):     def __init__(self, config: Intern...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLPreTrainedModel`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class InternVLPreTrainedModel(PreTrainedModel):     config: InternVLConfig     ...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class InternVLVisionAttention(nn.Module):     """Attention Class for InternVL V...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionEmbeddings`

Occurrences: 3

Context: ...ob/master/timm/models/vision_transformer.py class InternVLVisionEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionEncoder`

Occurrences: 2

Context: ...idden_states          return layer_output   class InternVLVisionEncoder(nn.Module):     def __init__(self, config: Intern...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionLayer`

Occurrences: 5

Context: ...rNorm, "rms_norm": InternVLVisionRMSNorm}   class InternVLVisionLayer(GradientCheckpointingLayer):     """This correspo...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionMLP`

Occurrences: 2

Context: ...n embeddings, (patch_height, patch_width)   class InternVLVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionModel`

Occurrences: 3

Context: ...(     custom_intro="""     Class for outputs of [`InternVLVisionModel`].     """ ) class InternVLVisionModelOutputWithP...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionModelOutputWithPooling`

Occurrences: 3

Context: ...tputs of [`InternVLVisionModel`].     """ ) class InternVLVisionModelOutputWithPooling(BaseModelOutputWithPooling):     r"""     pooler_...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionPatchEmbeddings`

Occurrences: 2

Context: ...* token         will be returned.     """   class InternVLVisionPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionPreTrainedModel`

Occurrences: 3

Context: ...=hidden_states,         )   @auto_docstring class InternVLVisionPreTrainedModel(PreTrainedModel):     config: InternVLVisionConfi...

[View in documentation](modeling_internvl.py_docs.md)

### `InternVLVisionRMSNorm`

Occurrences: 5

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class InternVLVisionRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_internvl.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...eturn hidden_states   NORM2FN = {"layer_norm": nn.LayerNorm, "rms_norm": InternVLVisionRMSNorm}   class Inter...

[View in documentation](modeling_internvl.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_internvl.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_internvl.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([InternVLVisionLayer(config) for i in range(confi...

[View in documentation](modeling_internvl.py_docs.md)

### `Optional`

Occurrences: 36

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_internvl.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_internvl.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_internvl.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, torch_int from...

[View in documentation](modeling_internvl.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_internvl.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_internvl.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...) class InternVLVisionRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_internvl.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_internvl.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_internvl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... inputs = processor.apply_chat_template(messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](modeling_internvl.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_internvl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(messages, add_generation_prompt=True, tokenize=Tr...

[View in documentation](modeling_internvl.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ..._dim, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_internvl.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...    self.scale = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         proj_dropout =...

[View in documentation](modeling_internvl.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_internvl.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_internvl.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...sor], tuple[torch.Tensor, torch.Tensor]]:         attention_output, _ = self.attention(             self.layernorm_b...

[View in documentation](modeling_internvl.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_internvl.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...   key_states = key     value_states = value      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_internvl.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, torch_int from ...utils.generi...

[View in documentation](modeling_internvl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: InternVLVisionConfig     base_model_prefix = "internvl_vision"     main_input_name = "pixel_...

[View in documentation](modeling_internvl.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...wargs: Unpack[TransformersKwargs],     ):         batch_size, seq_len, _ = hidden_states.size()          query...

[View in documentation](modeling_internvl.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,     ) -> torc...

[View in documentation](modeling_internvl.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...re_select_strategy: Optional[str] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_internvl.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_internvl.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, torch_int from ...utils.generic import check_mod...

[View in documentation](modeling_internvl.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_internvl.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...urn_tuple, torch_int from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_internvl.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_internvl.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_internvl.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_internvl.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...= embeddings * (1 - w) + mask_tokens * w          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_internvl.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...ons and # limitations under the License.   import collections.abc from collections.abc import Callable from datacla...

[View in documentation](modeling_internvl.py_docs.md)

### `configuration_internvl`

Occurrences: 1

Context: ...k_model_inputs from ..auto import AutoModel from .configuration_internvl import InternVLConfig, InternVLVisionConfig   @us...

[View in documentation](modeling_internvl.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...t, attn_weights   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`InternVLVisionMode...

[View in documentation](modeling_internvl.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_internvl.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_internvl.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...OpenGVLab/InternVL3-1B-hf", dtype=torch.bfloat16, device_map=torch_device         ... )          >>> messages ...

[View in documentation](modeling_internvl.py_docs.md)

### `downsample_ratio`

Occurrences: 5

Context: ...config.vision_config.hidden_size * int(1 / config.downsample_ratio) ** 2)         self.linear_1 = nn.Linear(        ...

[View in documentation](modeling_internvl.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...eight.shape)}, eps={self.variance_epsilon}"   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_internvl.py_docs.md)

### `embed_dim`

Occurrences: 15

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_internvl.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: InternVL...

[View in documentation](modeling_internvl.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ked (1) and which aren't (0).         """         embedding_output, _ = self.embeddings(pixel_values, bool_masked_po...

[View in documentation](modeling_internvl.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...values, bool_masked_pos=bool_masked_pos)          encoder_outputs = self.encoder(embedding_output)         sequence...

[View in documentation](modeling_internvl.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_internvl.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_internvl.py_docs.md)

### `feature_size`

Occurrences: 3

Context: ...      channels = vision_features.shape[1]         feature_size = int(channels**0.5)         batch_size = vision_...

[View in documentation](modeling_internvl.py_docs.md)

### `forward`

Occurrences: 12

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_internvl.py_docs.md)

### `from`

Occurrences: 23

Context: ...#           This file was automatically generated from src/transformers/models/internvl/modular_internvl...

[View in documentation](modeling_internvl.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_internvl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ce = "cuda"         >>> processor = AutoProcessor.from_pretrained("OpenGVLab/InternVL3-1B-hf")         >>> model = ...

[View in documentation](modeling_internvl.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...return_tensors="pt").to(torch_device)         >>> generate_ids = model.generate(**inputs, max_new_tokens=200)   ...

[View in documentation](modeling_internvl.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_internvl.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_internvl.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_internvl.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_internvl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...features)         return vision_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_internvl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_internvl.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_internvl.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_internvl.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...s = None         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def interpolate_pos_encoding(self, embeddin...

[View in documentation](modeling_internvl.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...LVisionRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         InternVLVisionRMS...

[View in documentation](modeling_internvl.py_docs.md)

### `hidden_states`

Occurrences: 51

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_internvl.py_docs.md)

### `image_features`

Occurrences: 13

Context: ...g.text_config.hidden_size)      def forward(self, image_features):         hidden_states = self.layer_norm(image_f...

[View in documentation](modeling_internvl.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_internvl.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`.         """         vision_feature_...

[View in documentation](modeling_internvl.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_internvl.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         image_sizes: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_internvl.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_internvl.py_docs.md)

### `init_values`

Occurrences: 3

Context: ....hidden_size, eps=config.layer_norm_eps)          init_values = config.layer_scale_init_value         self.lamb...

[View in documentation](modeling_internvl.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_internvl.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_internvl.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_internvl.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ..._vision"     main_input_name = "pixel_values"     input_modalities = ["image", "video"]     supports_gradient_checkp...

[View in documentation](modeling_internvl.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_internvl.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_internvl.py_docs.md)

### `internvl_vision`

Occurrences: 1

Context: ...ig: InternVLVisionConfig     base_model_prefix = "internvl_vision"     main_input_name = "pixel_values"     input_m...

[View in documentation](modeling_internvl.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_internvl.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...        # Needed for flash attention         self.is_causal = False          self.q_proj = nn.Linear(self.emb...

[View in documentation](modeling_internvl.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_internvl.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...d_dim) if qk_norm else nn.Identity()         self.k_norm = InternVLVisionRMSNorm(self.embed_dim) if qk_nor...

[View in documentation](modeling_internvl.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_internvl.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_internvl.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = key     value_states = value      attn_weights ...

[View in documentation](modeling_internvl.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_internvl.py_docs.md)

### `language_model`

Occurrences: 12

Context: ... InternVLMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_internvl.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,         )   @auto_docstring class ...

[View in documentation](modeling_internvl.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...  ) -> Union[tuple, BaseModelOutput]:         for layer_module in self.layer:             hidden_states = layer_...

[View in documentation](modeling_internvl.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...tates)         return hidden_states   NORM2FN = {"layer_norm": nn.LayerNorm, "rms_norm": InternVLVisionRMSNorm...

[View in documentation](modeling_internvl.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...[config.norm_type](config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = NORM2FN[config.no...

[View in documentation](modeling_internvl.py_docs.md)

### `layer_output`

Occurrences: 10

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)          la...

[View in documentation](modeling_internvl.py_docs.md)

### `layer_scale_init_value`

Occurrences: 3

Context: ...fig.layer_norm_eps)          init_values = config.layer_scale_init_value         self.lambda_1 = nn.Parameter(init_values ...

[View in documentation](modeling_internvl.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = NORM2FN[config.norm_type](config.hidden_size, e...

[View in documentation](modeling_internvl.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...implementations for different models         self.layernorm_before = NORM2FN[config.norm_type](config.hidden_size, e...

[View in documentation](modeling_internvl.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...multi_modal_projector",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_internvl.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modeling_internvl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_internvl.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...fig     base_model_prefix = "internvl_vision"     main_input_name = "pixel_values"     input_modalities = ["image",...

[View in documentation](modeling_internvl.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...       if config.use_mask_token:             self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_internvl.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_internvl.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_internvl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=200)         >>> print(processor.decode(generate_...

[View in documentation](modeling_internvl.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_internvl.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_internvl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, ...

[View in documentation](modeling_internvl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...utputWithPast, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_internvl.py_docs.md)

### `modular_internvl`

Occurrences: 2

Context: ...y generated from src/transformers/models/internvl/modular_internvl.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_internvl.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = InternVLMultiModalProjector(config)         sel...

[View in documentation](modeling_internvl.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_internvl.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_internvl.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size[0]         new_width ...

[View in documentation](modeling_internvl.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...new_height = height // self.patch_size[0]         new_width = width // self.patch_size[1]          sqrt_num_p...

[View in documentation](modeling_internvl.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ions": InternVLVisionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_internvl.py_docs.md)

### `norm_type`

Occurrences: 2

Context: ...ls         self.layernorm_before = NORM2FN[config.norm_type](config.hidden_size, eps=config.layer_norm_eps)  ...

[View in documentation](modeling_internvl.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_internvl.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_internvl.py_docs.md)

### `num_heads`

Occurrences: 12

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_internvl.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...InternVLVisionLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_internvl.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_internvl.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ... config.num_channels, config.hidden_size          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_internvl.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_internvl.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"      _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_internvl.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...:             self.mask_token = None         self.patch_embeddings = InternVLVisionPatchEmbeddings(config)         s...

[View in documentation](modeling_internvl.py_docs.md)

### `patch_height`

Occurrences: 4

Context: ...mbeddings = self.projection(pixel_values)         patch_height, patch_width = embeddings.shape[2], embeddings.sh...

[View in documentation](modeling_internvl.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_internvl.py_docs.md)

### `patch_shape`

Occurrences: 3

Context: ...ze[1]) * (image_size[0] // patch_size[0])         patch_shape = (image_size[0] // patch_size[0], image_size[1] ...

[View in documentation](modeling_internvl.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...):         super().__init__()         image_size, patch_size = config.image_size, config.patch_size         nu...

[View in documentation](modeling_internvl.py_docs.md)

### `patch_width`

Occurrences: 4

Context: ...lf.projection(pixel_values)         patch_height, patch_width = embeddings.shape[2], embeddings.shape[3]       ...

[View in documentation](modeling_internvl.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...sing pixel shuffle         vision_features = self.pixel_shuffle(vision_features, scale_factor=downsample_ratio)  ...

[View in documentation](modeling_internvl.py_docs.md)

### `pixel_values`

Occurrences: 32

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_internvl.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...Pooling(BaseModelOutputWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_internvl.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...se_absolute_position_embeddings:             self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_internvl.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_internvl.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_internvl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_internvl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_internvl.py_docs.md)

### `proj_dropout`

Occurrences: 3

Context: ...ention_dropout = config.attention_dropout         proj_dropout = config.projection_dropout         qk_norm = con...

[View in documentation](modeling_internvl.py_docs.md)

### `projection_dropout`

Occurrences: 3

Context: ...g.attention_dropout         proj_dropout = config.projection_dropout         qk_norm = config.use_qk_norm          # N...

[View in documentation](modeling_internvl.py_docs.md)

### `projection_layer`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.projection_layer = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_internvl.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...n_size         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(config.text_co...

[View in documentation](modeling_internvl.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...proj_dropout > 0 else nn.Identity()          self.q_norm = InternVLVisionRMSNorm(self.embed_dim) if qk_nor...

[View in documentation](modeling_internvl.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...tion         self.is_causal = False          self.q_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_internvl.py_docs.md)

### `qk_norm`

Occurrences: 3

Context: ... proj_dropout = config.projection_dropout         qk_norm = config.use_qk_norm          # Needed for flash ...

[View in documentation](modeling_internvl.py_docs.md)

### `query_states`

Occurrences: 6

Context: ..._size, seq_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_internvl.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ter(init_values * torch.ones(config.hidden_size), requires_grad=True)         self.lambda_2 = nn.Parameter(init_v...

[View in documentation](modeling_internvl.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to(torch_device)      ...

[View in documentation](modeling_internvl.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to(torch_device)         >>> generate_ids =...

[View in documentation](modeling_internvl.py_docs.md)

### `rms_norm`

Occurrences: 1

Context: ..._states   NORM2FN = {"layer_norm": nn.LayerNorm, "rms_norm": InternVLVisionRMSNorm}   class InternVLVisionLa...

[View in documentation](modeling_internvl.py_docs.md)

### `scale_factor`

Occurrences: 14

Context: ...on_features = self.pixel_shuffle(vision_features, scale_factor=downsample_ratio)          # Reshape tensor to pr...

[View in documentation](modeling_internvl.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...k[TransformersKwargs],     ):         batch_size, seq_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_internvl.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = InternVLVisionAttent...

[View in documentation](modeling_internvl.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_internvl.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_internvl.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ..._outputs = self.encoder(embedding_output)         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_internvl.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_internvl.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_internvl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...(generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True))         The images depict the Statue of Li...

[View in documentation](modeling_internvl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_internvl.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_internvl.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ... new_width = width // self.patch_size[1]          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_internvl.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...es"     input_modalities = ["image", "video"]     supports_gradient_checkpointing = True     _no_split_modules = ["InternVLVisionLa...

[View in documentation](modeling_internvl.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...e * int(1 / config.downsample_ratio) ** 2, config.text_config.hidden_size         )         self.act = ACT2FN[c...

[View in documentation](modeling_internvl.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_internvl.py_docs.md)

### `torch`

Occurrences: 82

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modeling_internvl.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modeling_internvl.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ocessor, AutoModelForImageTextToText          >>> torch_device = "cuda"         >>> processor = AutoProcessor.fr...

[View in documentation](modeling_internvl.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, torch_int from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_internvl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/internvl/modular_internvl.py. #           ...

[View in documentation](modeling_internvl.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_internvl.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...ens             w = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_internvl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_internvl.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...lf.patch_embeddings.num_patches         if config.use_absolute_position_embeddings:             self.position_embeddings = nn.Parame...

[View in documentation](modeling_internvl.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_internvl.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_internvl.py_docs.md)

### `use_mask_token`

Occurrences: 1

Context: ...eros(1, 1, config.hidden_size))         if config.use_mask_token:             self.mask_token = nn.Parameter(torch...

[View in documentation](modeling_internvl.py_docs.md)

### `use_mean_pooling`

Occurrences: 2

Context: ... (excluding the *[CLS]* token) if         *config.use_mean_pooling* is set to True. If set to False, then the final ...

[View in documentation](modeling_internvl.py_docs.md)

### `use_qk_norm`

Occurrences: 1

Context: ...onfig.projection_dropout         qk_norm = config.use_qk_norm          # Needed for flash attention         sel...

[View in documentation](modeling_internvl.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_internvl.py_docs.md)

### `value_states`

Occurrences: 6

Context: ... = 0.0,     **kwargs, ):     key_states = key     value_states = value      attn_weights = torch.matmul(query, k...

[View in documentation](modeling_internvl.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ..._()         self.layer_norm = nn.LayerNorm(config.vision_config.hidden_size * int(1 / config.downsample_ratio) **...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_feature_layer`

Occurrences: 25

Context: ...         pixel_values: torch.FloatTensor,         vision_feature_layer: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 23

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_features`

Occurrences: 30

Context: ...tract features from.         Returns:             vision_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...         else:             vision_features = self.vision_model(pixel_values=pixel_values).hidden_states[vision_f...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_internvl.py_docs.md)

### `vision_transformer`

Occurrences: 3

Context: ...tman/pytorch-image-models/blob/master/timm/models/vision_transformer.py class InternVLVisionEmbeddings(nn.Module):    ...

[View in documentation](modeling_internvl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_internvl.py_docs.md)

