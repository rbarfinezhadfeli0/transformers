# Keywords: modeling_gemma3.py

**File**: `src/transformers/models/gemma3/modeling_gemma3.py`
**Keywords extracted**: 322

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_gemma3.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_gemma3.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_gemma3 import Gemma3Config, G...

[View in documentation](modeling_gemma3.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, Gemma3ForConditionalGeneration          >>> mode...

[View in documentation](modeling_gemma3.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Gemma3ForCausalLM          >>> model = Gemma3For...

[View in documentation](modeling_gemma3.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modeling_gemma3.py_docs.md)

### `Cache`

Occurrences: 13

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modeling_gemma3.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_gemma3.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...   # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()              flat_logits = shift_logits.view(-1...

[View in documentation](modeling_gemma3.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_gemma3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GenericForSequence...

[View in documentation](modeling_gemma3.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...thPast):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3Attention`

Occurrences: 3

Context: ...us()     return attn_output, attn_weights   class Gemma3Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3CausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Gemma3CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3Config`

Occurrences: 5

Context: ...mport AutoModel from .configuration_gemma3 import Gemma3Config, Gemma3TextConfig   logger = logging.get_logger(_...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3DecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Gemma3DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3ForCausalLM`

Occurrences: 4

Context: ...all_self_attns,         )   @auto_docstring class Gemma3ForCausalLM(Gemma3PreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3ForConditionalGeneration`

Occurrences: 6

Context: ...      >>> from transformers import AutoProcessor, Gemma3ForConditionalGeneration          >>> model = Gemma3ForConditionalGenerati...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3ForSequenceClassification`

Occurrences: 2

Context: ...tems() if k != "pixel_values"},         )   class Gemma3ForSequenceClassification(Gemma3PreTrainedModel):     _checkpoint_conversio...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3MLP`

Occurrences: 2

Context: ... * self.embed_scale.to(self.weight.dtype)   class Gemma3MLP(nn.Module):     def __init__(self, config: Gemma3...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3Model`

Occurrences: 4

Context: ... without language modeling head.,     """ ) class Gemma3Model(Gemma3PreTrainedModel):     _checkpoint_conversio...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3ModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Gemma3ModelOutputWithPast(BaseModelOutputWithPast):     r"""     image_hidd...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3MultiModalProjector`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, Gemma3MultiModalProjector):             init.zeros_(module.mm_input_project...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3PreTrainedModel`

Occurrences: 8

Context: ...)          return outputs   @auto_docstring class Gemma3PreTrainedModel(PreTrainedModel):     config: Gemma3Config     ba...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3RMSNorm`

Occurrences: 9

Context: ...self.up_proj(x))         return down_proj   class Gemma3RMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3RotaryEmbedding`

Occurrences: 2

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class Gemma3RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3TextForSequenceClassification`

Occurrences: 3

Context: ...transformer_outputs.attentions,         )   class Gemma3TextForSequenceClassification(GenericForSequenceClassification, Gemma3PreTraine...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3TextModel`

Occurrences: 3

Context: ...ow      return inner_mask   @auto_docstring class Gemma3TextModel(Gemma3PreTrainedModel):     config: Gemma3TextCon...

[View in documentation](modeling_gemma3.py_docs.md)

### `Gemma3TextScaledWordEmbedding`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class Gemma3TextScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_gemma3.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_gemma3.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modeling_gemma3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_gemma3.py_docs.md)

### `Image`

Occurrences: 5

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_gemma3.py_docs.md)

### `LongTensor`

Occurrences: 28

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_gemma3.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_gemma3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...dden_size**0.5         )         self.layers = nn.ModuleList(             [Gemma3DecoderLayer(config, layer_id...

[View in documentation](modeling_gemma3.py_docs.md)

### `Optional`

Occurrences: 93

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_gemma3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_gemma3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_gemma3.py_docs.md)

### `PrefixTuning`

Occurrences: 1

Context: ... attn mask in case it is longer, which happens in PrefixTuning with peft                 shift_attention_mask = ...

[View in documentation](modeling_gemma3.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_gemma3.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_gemma3.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 1

Context: ...ayer",         "SiglipVisionEmbeddings",         "SiglipEncoderLayer",         "SiglipMultiheadAttentionPoolingHead", ...

[View in documentation](modeling_gemma3.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 1

Context: ...beddings",         "SiglipEncoderLayer",         "SiglipMultiheadAttentionPoolingHead",     ]     _skip_keys_device_placement = ["past_...

[View in documentation](modeling_gemma3.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 1

Context: ...odules = [         "Gemma3DecoderLayer",         "SiglipVisionEmbeddings",         "SiglipEncoderLayer",         "SiglipMu...

[View in documentation](modeling_gemma3.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_gemma3.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_gemma3.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_gemma3.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_gemma3.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...ltiplying with embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, pa...

[View in documentation](modeling_gemma3.py_docs.md)

### `_bidirectional_window_overlay`

Occurrences: 2

Context: ...e__:             init.zeros_(module.weight)   def _bidirectional_window_overlay(sliding_window: int) -> Callable[[int, int, int, ...

[View in documentation](modeling_gemma3.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...= ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_gemma3.py_docs.md)

### `_norm`

Occurrences: 2

Context: ....weight = nn.Parameter(torch.zeros(dim))      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_gemma3.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...t divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__(self, config: Gemma3Con...

[View in documentation](modeling_gemma3.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_activation]      def forwa...

[View in documentation](modeling_gemma3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...     ...     return_tensors="pt",         ...     add_generation_prompt=True         ... )         >>> # Generate        ...

[View in documentation](modeling_gemma3.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...ds, layer_type)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_gemma3.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_gemma3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages,         ...     tokeni...

[View in documentation](modeling_gemma3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...= config.query_pre_attn_scalar**-0.5         self.attention_dropout = self.config.attention_dropout         self.is_c...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     dropout: float = 0.0...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ...= getattr(self, f"{layer_type}_inv_freq")         attention_scaling = getattr(self, f"{layer_type}_attention_scaling"...

[View in documentation](modeling_gemma3.py_docs.md)

### `attention_type`

Occurrences: 3

Context: ...e         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]         self.self...

[View in documentation](modeling_gemma3.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.attn_logit_softcapping = self.config.attn_logit_softcapping         self...

[View in documentation](modeling_gemma3.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_gemma3.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_gemma3.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_gemma3.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ...es_per_image // self.tokens_per_side         self.avg_pool = nn.AvgPool2d(kernel_size=self.kernel_size, stri...

[View in documentation](modeling_gemma3.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...el(PreTrainedModel):     config: Gemma3Config     base_model_prefix = ""     supports_gradient_checkpointing = True  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_gemma3.py_docs.md)

### `batch_idx`

Occurrences: 6

Context: ...n the sliding window.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> ...

[View in documentation](modeling_gemma3.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_gemma3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_gemma3.py_docs.md)

### `cache_position`

Occurrences: 38

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_gemma3.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modeling_gemma3.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_gemma3.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ... # no matter the length, we just slice it         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_gemma3.py_docs.md)

### `causal_mask_mapping`

Occurrences: 6

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modeling_gemma3.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_gemma3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 3

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "What is your favorite condimen...

[View in documentation](modeling_gemma3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_gemma3.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_gemma3.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ..._type"]             rope_init_fn: Callable = self.compute_default_rope_parameters             if self.rope_type[layer_type] != "def...

[View in documentation](modeling_gemma3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_gemma3.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_masks_for_generate, create_sliding_window...

[View in documentation](modeling_gemma3.py_docs.md)

### `create_causal_mask_mapping`

Occurrences: 3

Context: ...k & same_image_block      return inner_mask   def create_causal_mask_mapping(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](modeling_gemma3.py_docs.md)

### `create_masks_for_generate`

Occurrences: 5

Context: ... from ...masking_utils import create_causal_mask, create_masks_for_generate, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_gemma3.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ...rt create_causal_mask, create_masks_for_generate, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_gemma3.py_docs.md)

### `curr_attention_scaling`

Occurrences: 2

Context: ...rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.config, device, layer_type=la...

[View in documentation](modeling_gemma3.py_docs.md)

### `curr_inv_freq`

Occurrences: 3

Context: ...FUNCTIONS[self.rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.confi...

[View in documentation](modeling_gemma3.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Gemma3 outputs, with hidde...

[View in documentation](modeling_gemma3.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_gemma3.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_gemma3.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_gemma3.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...         )         # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_gemma3.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_gemma3.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_gemma3.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_gemma3.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_gemma3.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_gemma3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_gemma3.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_outputs = self.vis...

[View in documentation](modeling_gemma3.py_docs.md)

### `embed_scale`

Occurrences: 5

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: float = 1.0):         super().__init__(num_embed...

[View in documentation](modeling_gemma3.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: .../huggingface/transformers/pull/29402         self.embed_tokens = Gemma3TextScaledWordEmbedding(             conf...

[View in documentation](modeling_gemma3.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: float = 1.0)...

[View in documentation](modeling_gemma3.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_gemma3.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...loat())         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_gemma3.py_docs.md)

### `final_logit_softcapping`

Occurrences: 3

Context: ...ates[:, slice_indices, :])         if self.config.final_logit_softcapping is not None:             logits = logits / self.c...

[View in documentation](modeling_gemma3.py_docs.md)

### `flat_labels`

Occurrences: 2

Context: ..., self.config.text_config.vocab_size)             flat_labels = shift_labels.view(-1).to(shift_logits.device)  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `flat_logits`

Occurrences: 2

Context: ...    loss_fct = nn.CrossEntropyLoss()              flat_logits = shift_logits.view(-1, self.config.text_config.v...

[View in documentation](modeling_gemma3.py_docs.md)

### `forward`

Occurrences: 15

Context: ...     """     This module overrides nn.Embeddings' forward by multiplying with embeddings scale.     """    ...

[View in documentation](modeling_gemma3.py_docs.md)

### `from`

Occurrences: 30

Context: ...#           This file was automatically generated from src/transformers/models/gemma3/modular_gemma3.py....

[View in documentation](modeling_gemma3.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config=config.vision_config)         self.multi_m...

[View in documentation](modeling_gemma3.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...orCausalLM          >>> model = Gemma3ForCausalLM.from_pretrained("google/gemma-2-9b")         >>> tokenizer = Auto...

[View in documentation](modeling_gemma3.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_gemma3.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_gemma3.py_docs.md)

### `generate_ids`

Occurrences: 6

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_input_embeddings`

Occurrences: 8

Context: ...ot None else -1         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...Gemma3Config, Gemma3TextConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...n_outputs)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_gemma3.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...g")      mask_kwargs = {         "config": config.get_text_config(),         "input_embeds": input_embeds,         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._emb = Gemma3RotaryEmbedding(config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_gemma3.py_docs.md)

### `head_dim`

Occurrences: 19

Context: ...ype]["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_gemma3.py_docs.md)

### `head_idx`

Occurrences: 2

Context: ...ndow.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         "...

[View in documentation](modeling_gemma3.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_activation]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_gemma3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_gemma3.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_gemma3.py_docs.md)

### `hidden_states`

Occurrences: 59

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_features`

Occurrences: 14

Context: ...to the input images.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_group_ids`

Occurrences: 9

Context: ...(     token_type_ids: Optional[torch.Tensor],     image_group_ids: Optional[torch.Tensor], ) -> Optional[Callable]:...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_group_ids_at_kv_idx`

Occurrences: 4

Context: ....shape[1], image_group_ids_at_q_idx, -1)          image_group_ids_at_kv_idx = image_group_ids[batch_idx, safe_kv_idx]        ...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_group_ids_at_q_idx`

Occurrences: 4

Context: ...s.shape[1], token_type_ids_at_kv_idx, 0)          image_group_ids_at_q_idx = image_group_ids[batch_idx, safe_q_idx]         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_outputs...

[View in documentation](modeling_gemma3.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...self.patches_per_image = int(config.vision_config.image_size // config.vision_config.patch_size)         self....

[View in documentation](modeling_gemma3.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_gemma3.py_docs.md)

### `inner_mask`

Occurrences: 4

Context: ... mask within the sliding window.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](modeling_gemma3.py_docs.md)

### `input_embeds`

Occurrences: 6

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modeling_gemma3.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ..._scale), persistent=False)      def forward(self, input_ids: torch.Tensor):         return super().forward(in...

[View in documentation](modeling_gemma3.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...        self.mlp = Gemma3MLP(config)         self.input_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modeling_gemma3.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...         "attentions": Gemma3Attention,     }     input_modalities = ["image", "text"]      @torch.no_grad()     def...

[View in documentation](modeling_gemma3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_gemma3.py_docs.md)

### `inputs_embeds`

Occurrences: 47

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_gemma3.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_gemma3.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...s}"   class Gemma3RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_gemma3.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...self, f"{layer_type}_attention_scaling")          inv_freq_expanded = inv_freq[None, :, None].float().expand(position...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...pout = self.config.attention_dropout         self.is_causal = not self.config.use_bidirectional_attention    ...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_image`

Occurrences: 4

Context: ...prev images and to itself bidirectionally         is_image = (token_type_ids == 1).to(cache_position.device)...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_image_block`

Occurrences: 2

Context: ...shape[1], image_group_ids_at_kv_idx, -1)          is_image_block = (token_type_ids_at_q_idx == 1) & (token_type_id...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ... = past_key_values is None or not past_key_values.is_initialized or pixel_values is not None     if token_type_ids...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_previous_image`

Occurrences: 2

Context: ..._type_ids == 1).to(cache_position.device)         is_previous_image = nn.functional.pad(is_image, (1, 0), value=0)[:,...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_sliding`

Occurrences: 1

Context: ...ype == "sliding_attention" else None         self.is_sliding = self.layer_type == "sliding_attention"         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...l_values: Optional[torch.FloatTensor] = None,     is_training: bool = False,     **kwargs, ) -> dict:     """  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_gemma3.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...g.head_dim, eps=config.rms_norm_eps)         self.k_norm = Gemma3RMSNorm(dim=config.head_dim, eps=config.r...

[View in documentation](modeling_gemma3.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_gemma3.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...int(config.mm_tokens_per_image**0.5)         self.kernel_size = self.patches_per_image // self.tokens_per_side ...

[View in documentation](modeling_gemma3.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...one:         scaling = module.head_dim**-0.5      key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_gemma3.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_gemma3.py_docs.md)

### `kv_idx`

Occurrences: 8

Context: ...r_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         """A token can attend to a...

[View in documentation](modeling_gemma3.py_docs.md)

### `language_model`

Occurrences: 18

Context: ...nedModel):     _checkpoint_conversion_mapping = {"language_model.model": "language_model"}     # we are filtering ...

[View in documentation](modeling_gemma3.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_gemma3.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ...fig.text_config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ...     def __init__(self, config: Gemma3TextConfig, layer_idx: int):         super().__init__()         self.la...

[View in documentation](modeling_gemma3.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...sion_config.hidden_size, eps=config.vision_config.layer_norm_eps         )          self.patches_per_image = int(c...

[View in documentation](modeling_gemma3.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_gemma3.py_docs.md)

### `layer_type`

Occurrences: 23

Context: ...it__(self, config: Gemma3TextConfig, device=None, layer_type=None):         super().__init__()         self.ma...

[View in documentation](modeling_gemma3.py_docs.md)

### `layer_types`

Occurrences: 8

Context: ...dings          self.config = config          self.layer_types = list(set(config.layer_types))         self.rope...

[View in documentation](modeling_gemma3.py_docs.md)

### `llm_input_ids`

Occurrences: 4

Context: ...put_ids == self.config.image_token_id             llm_input_ids = input_ids.clone()             llm_input_ids[spe...

[View in documentation](modeling_gemma3.py_docs.md)

### `lm_head`

Occurrences: 10

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_gemma3.py_docs.md)

### `lm_kwargs`

Occurrences: 4

Context: ...    return_dict: Optional[bool] = None,         **lm_kwargs,     ) -> Union[tuple, Gemma3ModelOutputWithPast]...

[View in documentation](modeling_gemma3.py_docs.md)

### `logits_to_keep`

Occurrences: 11

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_gemma3.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()              flat_logits ...

[View in documentation](modeling_gemma3.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_gemma3.py_docs.md)

### `mask_kwargs`

Occurrences: 7

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_gemma3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          # It...

[View in documentation](modeling_gemma3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_masks_for_gener...

[View in documentation](modeling_gemma3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_gemma3.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_gemma3.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...pe=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_gemma3.py_docs.md)

### `may_have_image_input`

Occurrences: 3

Context: ...ition_ids": position_ids,     }     # NOTE: this `may_have_image_input` logic is not flawless, it fails when we're using...

[View in documentation](modeling_gemma3.py_docs.md)

### `mm_input_projection_weight`

Occurrences: 3

Context: ...tiModalProjector):             init.zeros_(module.mm_input_projection_weight)         # We initialize with 0s to be 1 centered...

[View in documentation](modeling_gemma3.py_docs.md)

### `mm_soft_emb_norm`

Occurrences: 2

Context: ....text_config.hidden_size)         )          self.mm_soft_emb_norm = Gemma3RMSNorm(             config.vision_config...

[View in documentation](modeling_gemma3.py_docs.md)

### `mm_tokens_per_image`

Occurrences: 1

Context: ...h_size)         self.tokens_per_side = int(config.mm_tokens_per_image**0.5)         self.kernel_size = self.patches_per...

[View in documentation](modeling_gemma3.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...position_ids` and `pixel_values` handling         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nerate, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_gemma3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modeling_gemma3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_gemma3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_gemma3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_gemma3.py_docs.md)

### `multi_modal_projector`

Occurrences: 8

Context: ..._config(config=config.vision_config)         self.multi_modal_projector = Gemma3MultiModalProjector(config)         self....

[View in documentation](modeling_gemma3.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_gemma3.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_gemma3.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_gemma3.py_docs.md)

### `new_image_start`

Occurrences: 2

Context: ...al.pad(is_image, (1, 0), value=0)[:, :-1]         new_image_start = is_image & ~is_previous_image         image_gro...

[View in documentation](modeling_gemma3.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_gemma3.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.text_config.pad_token...

[View in documentation](modeling_gemma3.py_docs.md)

### `normed_vision_outputs`

Occurrences: 2

Context: ... = pooled_vision_outputs.transpose(1, 2)          normed_vision_outputs = self.mm_soft_emb_norm(pooled_vision_outputs)   ...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Gemma3RMSNorm(con...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_items_in_batch`

Occurrences: 2

Context: ...s/labels so we shouldn't divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...dim**-0.5      key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_gemma3.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = Gemma3Mo...

[View in documentation](modeling_gemma3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_gemma3.py_docs.md)

### `or_mask_function`

Occurrences: 3

Context: ...rectional_attention:                 mask_kwargs["or_mask_function"] = lambda *args: torch.tensor(True, dtype=torch....

[View in documentation](modeling_gemma3.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_gemma3.py_docs.md)

### `output_attentions`

Occurrences: 34

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modeling_gemma3.py_docs.md)

### `output_hidden_states`

Occurrences: 29

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_gemma3.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_gemma3.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: float = 1.0):         super()....

[View in documentation](modeling_gemma3.py_docs.md)

### `past_key_values`

Occurrences: 54

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_gemma3.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gemma3.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ....vision_config.image_size // config.vision_config.patch_size)         self.tokens_per_side = int(config.mm_tok...

[View in documentation](modeling_gemma3.py_docs.md)

### `patches_per_image`

Occurrences: 4

Context: ...ion_config.layer_norm_eps         )          self.patches_per_image = int(config.vision_config.image_size // config.v...

[View in documentation](modeling_gemma3.py_docs.md)

### `pixel_values`

Occurrences: 29

Context: ...oken_type_ids: Optional[torch.Tensor] = None,     pixel_values: Optional[torch.FloatTensor] = None,     is_train...

[View in documentation](modeling_gemma3.py_docs.md)

### `pooled_logits`

Occurrences: 4

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_gemma3.py_docs.md)

### `pooled_vision_outputs`

Occurrences: 6

Context: ...s = reshaped_vision_outputs.contiguous()          pooled_vision_outputs = self.avg_pool(reshaped_vision_outputs)         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: torch.Tensor = None,         attention_mask: Opt...

[View in documentation](modeling_gemma3.py_docs.md)

### `position_ids`

Occurrences: 44

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids, layer_type=None):         inv_freq = getattr(sel...

[View in documentation](modeling_gemma3.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_gemma3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modeling_gemma3.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modeling_gemma3.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_gemma3.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.pre_feedforward_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modeling_gemma3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_gemma3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_gemma3.py_docs.md)

### `projected_vision_outputs`

Occurrences: 2

Context: ....mm_soft_emb_norm(pooled_vision_outputs)          projected_vision_outputs = torch.matmul(normed_vision_outputs, self.mm_inp...

[View in documentation](modeling_gemma3.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_gemma3.py_docs.md)

### `q_idx`

Occurrences: 8

Context: ...    def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         """A token ca...

[View in documentation](modeling_gemma3.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...f.layer_type == "sliding_attention"          self.q_norm = Gemma3RMSNorm(dim=config.head_dim, eps=config.r...

[View in documentation](modeling_gemma3.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ....config.use_bidirectional_attention          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_gemma3.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 1

Context: ...num_key_value_heads         self.scaling = config.query_pre_attn_scalar**-0.5         self.attention_dropout = self.confi...

[View in documentation](modeling_gemma3.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_gemma3.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...eddings, embedding_dim, padding_idx)         self.register_buffer("embed_scale", torch.tensor(embed_scale), persist...

[View in documentation](modeling_gemma3.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_gemma3.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_gemma3.py_docs.md)

### `requests`

Occurrences: 3

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_gemma3.py_docs.md)

### `reshaped_vision_outputs`

Occurrences: 6

Context: ...ze, _, seq_length = vision_outputs.shape          reshaped_vision_outputs = vision_outputs.transpose(1, 2)         reshaped...

[View in documentation](modeling_gemma3.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **lm_kwargs,     ...

[View in documentation](modeling_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ondiment?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_gemma3.py_docs.md)

### `rms_norm_eps`

Occurrences: 7

Context: ...m = Gemma3RMSNorm(dim=config.head_dim, eps=config.rms_norm_eps)         self.k_norm = Gemma3RMSNorm(dim=config.h...

[View in documentation](modeling_gemma3.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ...ayer_type] = rope_params["rope_type"]             rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_gemma3.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ayer_types:             rope_params = self.config.rope_parameters[layer_type]             if rope_params is None:  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `rope_parameters_dict`

Occurrences: 1

Context: ...    # For backward compatibility standardize the `rope_parameters_dict` if it uses old format         base = config.rope...

[View in documentation](modeling_gemma3.py_docs.md)

### `rope_params`

Occurrences: 3

Context: ...  for layer_type in self.layer_types:             rope_params = self.config.rope_parameters[layer_type]        ...

[View in documentation](modeling_gemma3.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       base = config.rope_parameters[layer_type]["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_gemma3.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...ypes = list(set(config.layer_types))         self.rope_type = {}         for layer_type in self.layer_types: ...

[View in documentation](modeling_gemma3.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Gemma3RotaryEmbedding(config)         self.grad...

[View in documentation](modeling_gemma3.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_gemma3.py_docs.md)

### `safe_kv_idx`

Occurrences: 3

Context: ..._idx < token_type_ids.shape[1], q_idx, 0)         safe_kv_idx = torch.where(kv_idx < token_type_ids.shape[1], k...

[View in documentation](modeling_gemma3.py_docs.md)

### `safe_q_idx`

Occurrences: 3

Context: ...ment` we workaround it with `torch.where`         safe_q_idx = torch.where(q_idx < token_type_ids.shape[1], q_...

[View in documentation](modeling_gemma3.py_docs.md)

### `same_image_block`

Occurrences: 2

Context: ...x == 1) & (token_type_ids_at_kv_idx == 1)         same_image_block = image_group_ids_at_q_idx == image_group_ids_at_...

[View in documentation](modeling_gemma3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...type = config.layer_types[layer_idx]         self.self_attn = Gemma3Attention(config=config, layer_idx=layer_...

[View in documentation](modeling_gemma3.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ..._layernorm(hidden_states)          hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_gemma3.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,         layer_type: Option...

[View in documentation](modeling_gemma3.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...on_outputs: torch.Tensor):         batch_size, _, seq_length = vision_outputs.shape          reshaped_vision_o...

[View in documentation](modeling_gemma3.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_gemma3.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_gemma3.py_docs.md)

### `set_input_embeddings`

Occurrences: 6

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_gemma3.py_docs.md)

### `shift_attention_mask`

Occurrences: 3

Context: ...happens in PrefixTuning with peft                 shift_attention_mask = attention_mask[:, -shift_logits.shape[1] :].to(...

[View in documentation](modeling_gemma3.py_docs.md)

### `shift_labels`

Occurrences: 7

Context: ...   shift_logits = logits[..., :-1, :]             shift_labels = labels[..., 1:]             if attention_mask i...

[View in documentation](modeling_gemma3.py_docs.md)

### `shift_logits`

Occurrences: 8

Context: ...s             logits = logits.float()             shift_logits = logits[..., :-1, :]             shift_labels = ...

[View in documentation](modeling_gemma3.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_gemma3.py_docs.md)

### `slice_indices`

Occurrences: 4

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gemma3.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None         self.is_sliding = self.layer_t...

[View in documentation](modeling_gemma3.py_docs.md)

### `sliding_mask_kwargs`

Occurrences: 3

Context: ...ion_ids": position_ids,             }             sliding_mask_kwargs = mask_kwargs.copy()              if self.config....

[View in documentation](modeling_gemma3.py_docs.md)

### `sliding_window`

Occurrences: 8

Context: ...= self.config.attn_logit_softcapping         self.sliding_window = config.sliding_window if self.layer_type == "sl...

[View in documentation](modeling_gemma3.py_docs.md)

### `special_image_mask`

Occurrences: 13

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig: Gemma3Config     base_model_prefix = ""     supports_gradient_checkpointing = True     _no_split_modules = [         "Gemma3D...

[View in documentation](modeling_gemma3.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...r` of shape `(batch_size, sequence_length, config.text_config.vocab_size)`):         Prediction scores of the l...

[View in documentation](modeling_gemma3.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_gemma3.py_docs.md)

### `token_type_ids`

Occurrences: 30

Context: ..._outputs)   def token_type_ids_mask_function(     token_type_ids: Optional[torch.Tensor],     image_group_ids: Opt...

[View in documentation](modeling_gemma3.py_docs.md)

### `token_type_ids_at_kv_idx`

Occurrences: 4

Context: ...ds.shape[1], token_type_ids_at_q_idx, 0)          token_type_ids_at_kv_idx = token_type_ids[batch_idx, safe_kv_idx]         ...

[View in documentation](modeling_gemma3.py_docs.md)

### `token_type_ids_at_q_idx`

Occurrences: 4

Context: ...dx < token_type_ids.shape[1], kv_idx, 0)          token_type_ids_at_q_idx = token_type_ids[batch_idx, safe_q_idx]         t...

[View in documentation](modeling_gemma3.py_docs.md)

### `token_type_ids_mask_function`

Occurrences: 2

Context: ...cted_vision_outputs.type_as(vision_outputs)   def token_type_ids_mask_function(     token_type_ids: Optional[torch.Tensor],     ...

[View in documentation](modeling_gemma3.py_docs.md)

### `tokens_per_side`

Occurrences: 2

Context: ... // config.vision_config.patch_size)         self.tokens_per_side = int(config.mm_tokens_per_image**0.5)         se...

[View in documentation](modeling_gemma3.py_docs.md)

### `torch`

Occurrences: 148

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modeling_gemma3.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modeling_gemma3.py_docs.md)

### `transformer_outputs`

Occurrences: 5

Context: ...is computed (Cross-Entropy).         """          transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_gemma3.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...   This file was automatically generated from src/transformers/models/gemma3/modular_gemma3.py. #               ...

[View in documentation](modeling_gemma3.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...(1.0 + self.weight.float())         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modeling_gemma3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_gemma3.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_gemma3.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_gemma3.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 2

Context: ..._dropout         self.is_causal = not self.config.use_bidirectional_attention          self.q_proj = nn.Linear(             con...

[View in documentation](modeling_gemma3.py_docs.md)

### `use_cache`

Occurrences: 34

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_gemma3.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # Replace image id with PAD if the image...

[View in documentation](modeling_gemma3.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_gemma3.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_gemma3.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...ht = nn.Parameter(             torch.zeros(config.vision_config.hidden_size, config.text_config.hidden_size)     ...

[View in documentation](modeling_gemma3.py_docs.md)

### `vision_outputs`

Occurrences: 6

Context: ..., stride=self.kernel_size)      def forward(self, vision_outputs: torch.Tensor):         batch_size, _, seq_length...

[View in documentation](modeling_gemma3.py_docs.md)

### `vision_tower`

Occurrences: 8

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config=config.vision_conf...

[View in documentation](modeling_gemma3.py_docs.md)

### `vocab_size`

Occurrences: 17

Context: ...`(batch_size, sequence_length, config.text_config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_gemma3.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modeling_gemma3.py_docs.md)

