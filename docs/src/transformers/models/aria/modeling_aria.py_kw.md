# Keywords: modeling_aria.py

**File**: `src/transformers/models/aria/modeling_aria.py`
**Keywords extracted**: 309

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_aria.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_aria.py_docs.md)

### `AriaCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class AriaCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_aria.py_docs.md)

### `AriaConfig`

Occurrences: 8

Context: ... import AutoModel from .configuration_aria import AriaConfig, AriaTextConfig   @use_kernel_forward_from_hub("R...

[View in documentation](modeling_aria.py_docs.md)

### `AriaCrossAttention`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class AriaCrossAttention(nn.Module):     """     Aria Cross-Attention modu...

[View in documentation](modeling_aria.py_docs.md)

### `AriaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["AriaDecoderLayer"]     _skip_keys_device_placement = ["past_key_va...

[View in documentation](modeling_aria.py_docs.md)

### `AriaExperts`

Occurrences: 2

Context: ...       tokens_per_expert.cpu(),         )   class AriaExperts(nn.Module):     def __init__(self, config: AriaTe...

[View in documentation](modeling_aria.py_docs.md)

### `AriaForConditionalGeneration`

Occurrences: 3

Context: ...volve both image and text inputs.     """ ) class AriaForConditionalGeneration(AriaPreTrainedModel, GenerationMixin):     _check...

[View in documentation](modeling_aria.py_docs.md)

### `AriaGroupedExpertsGemm`

Occurrences: 5

Context: ...output[start:end] = out     return output   class AriaGroupedExpertsGemm(nn.Module):     """     Grouped GEMM (General Mat...

[View in documentation](modeling_aria.py_docs.md)

### `AriaModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class AriaModel(AriaPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_aria.py_docs.md)

### `AriaModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class AriaModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_aria.py_docs.md)

### `AriaPreTrainedModel`

Occurrences: 4

Context: ...config.initializer_range)   @auto_docstring class AriaPreTrainedModel(PreTrainedModel):     config: AriaConfig     base...

[View in documentation](modeling_aria.py_docs.md)

### `AriaProjector`

Occurrences: 3

Context: ...attn_output))          return attn_output   class AriaProjector(nn.Module):     """     Aria Projector module.   ...

[View in documentation](modeling_aria.py_docs.md)

### `AriaProjectorMLP`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class AriaProjectorMLP(nn.Module):     """     Feed-Forward Network modu...

[View in documentation](modeling_aria.py_docs.md)

### `AriaSharedExpertsMLP`

Occurrences: 2

Context: ..._norm(attention_out))          return out   class AriaSharedExpertsMLP(nn.Module):     """     Shared Expert MLP for sha...

[View in documentation](modeling_aria.py_docs.md)

### `AriaText`

Occurrences: 2

Context: ...iaTextForCausalLM.from_pretrained("meta-aria_text/AriaText-2-7b-hf")         >>> tokenizer = AutoTokenizer.f...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class AriaTextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextConfig`

Occurrences: 13

Context: ...Model from .configuration_aria import AriaConfig, AriaTextConfig   @use_kernel_forward_from_hub("RMSNorm") class A...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextDecoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class AriaTextDecoderLayer(GradientCheckpointingLayer):     """     Aria Tex...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextForCausalLM`

Occurrences: 4

Context: ...ast_key_values,         )   @auto_docstring class AriaTextForCausalLM(AriaTextPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextMoELayer`

Occurrences: 2

Context: ...eze(-1)).sum(dim=1)         return output   class AriaTextMoELayer(nn.Module):     def __init__(self, config: AriaTe...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextModel`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class AriaTextModel(AriaTextPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class AriaTextPreTrainedModel(PreTrainedModel):     config: AriaTextConfig     ...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextRMSNorm`

Occurrences: 5

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class AriaTextRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_aria.py_docs.md)

### `AriaTextRotaryEmbedding`

Occurrences: 2

Context: ...query, std=self.config.initializer_range)   class AriaTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_aria.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_aria import AriaConfig, AriaT...

[View in documentation](modeling_aria.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort BytesIO          >>> from transformers import AutoProcessor, AutoModel         >>> from transformers.image_ut...

[View in documentation](modeling_aria.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, AriaTextForCausalLM          >>> model = AriaTex...

[View in documentation](modeling_aria.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, ModelOutput from ...mode...

[View in documentation](modeling_aria.py_docs.md)

### `BytesIO`

Occurrences: 1

Context: ... from PIL import Image         >>> from io import BytesIO          >>> from transformers import AutoProcess...

[View in documentation](modeling_aria.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_aria.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_aria.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_aria.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_aria.py_docs.md)

### `FloatTensor`

Occurrences: 26

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modeling_aria.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_aria.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2024 The Rhymes-AI Teams Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_aria.py_docs.md)

### `Image`

Occurrences: 3

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_aria.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...ot in self.patch_to_query_dict:             raise KeyError(                 f"Number of patches {num_patches...

[View in documentation](modeling_aria.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...opout(dropout_rate)          self.layer_norm = nn.LayerNorm(hidden_size)         self.layer_norm_kv = nn.Laye...

[View in documentation](modeling_aria.py_docs.md)

### `LongTensor`

Occurrences: 21

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_aria.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_aria.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [AriaTextDecoderLayer(config, layer_...

[View in documentation](modeling_aria.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...projector.py#L48         self.multihead_attn = nn.MultiheadAttention(hidden_size, num_heads, batch_first=True)        ...

[View in documentation](modeling_aria.py_docs.md)

### `Optional`

Occurrences: 59

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_aria.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_aria.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_aria.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...t, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_aria.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_aria.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_aria.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_aria.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_aria.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...SNorm") class AriaTextRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_aria.py_docs.md)

### `_create_patch_attention_mask`

Occurrences: 2

Context: ...yer         )         patch_attention_mask = self._create_patch_attention_mask(pixel_mask)         image_outputs = self.vision_t...

[View in documentation](modeling_aria.py_docs.md)

### `_init_weights`

Occurrences: 4

Context: ...extAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_aria.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_aria.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ompts = [processor.apply_chat_template([message], add_generation_prompt=True) for message in messages]         >>> images...

[View in documentation](modeling_aria.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...}         ... ]          >>> prompts = [processor.apply_chat_template([message], add_generation_prompt=True) for messag...

[View in documentation](modeling_aria.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_aria.py_docs.md)

### `aria_text`

Occurrences: 2

Context: ...model = AriaTextForCausalLM.from_pretrained("meta-aria_text/AriaText-2-7b-hf")         >>> tokenizer = AutoTo...

[View in documentation](modeling_aria.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_aria.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_aria.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_aria.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_aria.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_aria.py_docs.md)

### `attention_out`

Occurrences: 2

Context: ...ueeze(1).expand(-1, queries.size(1), -1)          attention_out = self.cross_attn(key_value_states, queries, attn...

[View in documentation](modeling_aria.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_aria.py_docs.md)

### `attn_mask`

Occurrences: 14

Context: ...ef forward(self, key_value_states, hidden_states, attn_mask=None):         """         Forward pass of the Ar...

[View in documentation](modeling_aria.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...   value = self.v_proj(key_value_states)          attn_output, _ = self.multihead_attn(query, key, value, attn_...

[View in documentation](modeling_aria.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_aria.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_aria.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...(PreTrainedModel):     config: AriaTextConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_aria.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_aria.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...n = nn.MultiheadAttention(hidden_size, num_heads, batch_first=True)         self.linear = nn.Linear(hidden_size...

[View in documentation](modeling_aria.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ....Tensor`):                 Input tensor of shape (batch_size, num_patches, kv_dim).             attn_mask (`to...

[View in documentation](modeling_aria.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_aria.py_docs.md)

### `cache_position`

Occurrences: 28

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_aria.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_aria.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_aria.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_aria.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_aria.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_aria.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_aria.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_aria.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_aria.py_docs.md)

### `configuration_aria`

Occurrences: 1

Context: ...k_model_inputs from ..auto import AutoModel from .configuration_aria import AriaConfig, AriaTextConfig   @use_kernel_f...

[View in documentation](modeling_aria.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_aria.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...h_to_query_dict, self.in_features))          self.cross_attn = AriaCrossAttention(config)          self.layer_...

[View in documentation](modeling_aria.py_docs.md)

### `cumsum_num_tokens`

Occurrences: 6

Context: ...en_states.dtype, device=token_states.device)      cumsum_num_tokens = torch.cumsum(tokens_per_expert, dim=0)     # In...

[View in documentation](modeling_aria.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ions,         )   @dataclass @auto_docstring(     custom_intro="""     Base class for Aria causal language model...

[View in documentation](modeling_aria.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_aria.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_aria.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_aria.py_docs.md)

### `defines`

Occurrences: 1

Context: ... """     Aria Text Decoder Layer.      This class defines a single decoder layer in the language model, inc...

[View in documentation](modeling_aria.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...retrained("Rhymes-AI/Aria", dtype=torch.bfloat16, device_map="auto")          >>> # Create inputs         >>> ...

[View in documentation](modeling_aria.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_aria.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_aria.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...  """      def __init__(self, config: AriaConfig, dropout_rate: float = 0):         super().__init__()         h...

[View in documentation](modeling_aria.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_aria.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_aria.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modeling_aria.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_aria.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_aria.py_docs.md)

### `expert_num`

Occurrences: 4

Context: ...ch.cat((zero_tensor, cumsum_num_tokens))      for expert_num in range(expert_weights.shape[0]):         start ...

[View in documentation](modeling_aria.py_docs.md)

### `expert_output`

Occurrences: 8

Context: ...t = nn.functional.silu(projection) * gate         expert_output = self.fc2(fc1_output, tokens_per_expert)        ...

[View in documentation](modeling_aria.py_docs.md)

### `expert_weights`

Occurrences: 5

Context: ..._proj   def sequential_experts_gemm(token_states, expert_weights, tokens_per_expert):     """     Compute the matr...

[View in documentation](modeling_aria.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_aria.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...orm = nn.LayerNorm(self.in_features)         self.feed_forward = AriaProjectorMLP(self.in_features, self.hidden_...

[View in documentation](modeling_aria.py_docs.md)

### `flatten_indices`

Occurrences: 2

Context: ...nal_dtype)         indices = top_k_index          flatten_indices = indices.view(-1)         sorted_indices = torch...

[View in documentation](modeling_aria.py_docs.md)

### `flattened_mask`

Occurrences: 2

Context: ... if patch_attention_mask is not None:             flattened_mask = patch_attention_mask.flatten(1)             ima...

[View in documentation](modeling_aria.py_docs.md)

### `forward`

Occurrences: 17

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_aria.py_docs.md)

### `from`

Occurrences: 31

Context: ...#           This file was automatically generated from src/transformers/models/aria/modular_aria.py. #  ...

[View in documentation](modeling_aria.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)         self.multi_modal_pr...

[View in documentation](modeling_aria.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...CausalLM          >>> model = AriaTextForCausalLM.from_pretrained("meta-aria_text/AriaText-2-7b-hf")         >>> to...

[View in documentation](modeling_aria.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...size * config.moe_num_shared_experts         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_aria.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...utput_dim, bias=False)         self.act = ACT2FN["gelu_new"]      def forward(self, hidden_states):         ...

[View in documentation](modeling_aria.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_aria.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...model.device)          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=256)   ...

[View in documentation](modeling_aria.py_docs.md)

### `generated_texts`

Occurrences: 3

Context: ...enerate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_aria.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_aria.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_aria.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_aria.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_aria.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...attn_mask)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_aria.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_aria.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...iaTextRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_aria.py_docs.md)

### `grouped_gemm`

Occurrences: 3

Context: ... expert computation.     This module utilizes the grouped_gemm library (https://github.com/fanshiqing/grouped_ge...

[View in documentation](modeling_aria.py_docs.md)

### `head_dim`

Occurrences: 17

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_aria.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_aria.py_docs.md)

### `hidden_features`

Occurrences: 6

Context: ...):             Input embedding dimension.         hidden_features (`int`):             Hidden dimension of the feed...

[View in documentation](modeling_aria.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_aria.py_docs.md)

### `hidden_size`

Occurrences: 43

Context: ...riaTextRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         AriaTextRMSNorm i...

[View in documentation](modeling_aria.py_docs.md)

### `hidden_states`

Occurrences: 77

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_aria.py_docs.md)

### `image_attn_mask`

Occurrences: 3

Context: ...mask, output_hidden_states=True         )         image_attn_mask = None         if patch_attention_mask is not Non...

[View in documentation](modeling_aria.py_docs.md)

### `image_features`

Occurrences: 14

Context: ...    vision features.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_aria.py_docs.md)

### `image_hidden_states`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_aria.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modeling_aria.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ...._create_patch_attention_mask(pixel_mask)         image_outputs = self.vision_tower(             pixel_values, pa...

[View in documentation](modeling_aria.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_aria.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rocessor, AutoModel         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modeling_aria.py_docs.md)

### `in_features`

Occurrences: 15

Context: ...module for the Aria Projector.      Args:         in_features (`int`):             Input embedding dimension.  ...

[View in documentation](modeling_aria.py_docs.md)

### `index_copy_`

Occurrences: 1

Context: ...utput.device,         )         unpermuted_tokens.index_copy_(0, sorted_indices, expert_output)         unpermu...

[View in documentation](modeling_aria.py_docs.md)

### `index_select`

Occurrences: 1

Context: ..._indices)         permuted_tokens = hidden_states.index_select(0, sorted_indices // self.config.moe_topk)       ...

[View in documentation](modeling_aria.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_aria.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   @auto_docstring class AriaPreTrainedModel(PreT...

[View in documentation](modeling_aria.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_aria.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_aria.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_aria.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ... self.mlp = AriaTextMoELayer(config)         self.input_layernorm = AriaTextRMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_aria.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...riaTextConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     _no_split_modules = ["Ari...

[View in documentation](modeling_aria.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_aria.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modeling_aria.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size * config.moe_num_share...

[View in documentation](modeling_aria.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...)   class AriaTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_aria.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_aria.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_aria.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_aria.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...idden_size, hidden_size, bias=False)         self.k_proj = nn.Linear(hidden_size, hidden_size, bias=False)...

[View in documentation](modeling_aria.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_aria.py_docs.md)

### `key_value_states`

Occurrences: 11

Context: ... nn.LayerNorm(hidden_size)      def forward(self, key_value_states, hidden_states, attn_mask=None):         """     ...

[View in documentation](modeling_aria.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_aria.py_docs.md)

### `kv_dim`

Occurrences: 2

Context: ...ig.vision_config.num_attention_heads         self.kv_dim = config.vision_config.hidden_size         self.h...

[View in documentation](modeling_aria.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...al_projector = AriaProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_aria.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_aria.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ..."      def __init__(self, config: AriaTextConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_aria.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ....dropout = nn.Dropout(dropout_rate)          self.layer_norm = nn.LayerNorm(hidden_size)         self.layer_no...

[View in documentation](modeling_aria.py_docs.md)

### `layer_norm_kv`

Occurrences: 2

Context: ...yer_norm = nn.LayerNorm(hidden_size)         self.layer_norm_kv = nn.LayerNorm(hidden_size)      def forward(self...

[View in documentation](modeling_aria.py_docs.md)

### `linear_in`

Occurrences: 2

Context: ...put_dim):         super().__init__()         self.linear_in = nn.Linear(in_features, hidden_features, bias=Fa...

[View in documentation](modeling_aria.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...atures, hidden_features, bias=False)         self.linear_out = nn.Linear(hidden_features, output_dim, bias=Fal...

[View in documentation](modeling_aria.py_docs.md)

### `lm_head`

Occurrences: 11

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_aria.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> # Note that passing the image urls (...

[View in documentation](modeling_aria.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...sk.flatten(1)             image_attn_mask = torch.logical_not(flattened_mask)          selected_image_feature =...

[View in documentation](modeling_aria.py_docs.md)

### `logits_to_keep`

Occurrences: 11

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_aria.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_aria.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_aria.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_aria.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_aria.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=256)         >>> generated_texts = processor.batc...

[View in documentation](modeling_aria.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_aria.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_aria.py_docs.md)

### `max_value_projector_patch_to_query_dict`

Occurrences: 1

Context: ...     self.query = nn.Parameter(torch.zeros(config.max_value_projector_patch_to_query_dict, self.in_features))          self.cross_attn = Ar...

[View in documentation](modeling_aria.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_aria.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ts_to_keep=None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_aria.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_aria.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_aria.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_aria.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...Past, CausalLMOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_aria.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_aria.py_docs.md)

### `modular_aria`

Occurrences: 2

Context: ...cally generated from src/transformers/models/aria/modular_aria.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_aria.py_docs.md)

### `moe_num_experts`

Occurrences: 5

Context: ...hidden_size, config.intermediate_size * 2, config.moe_num_experts)         self.fc2 = AriaGroupedExpertsGemm(config...

[View in documentation](modeling_aria.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 1

Context: ...rmediate_size = config.intermediate_size * config.moe_num_shared_experts         self.gate_proj = nn.Linear(self.hidden_si...

[View in documentation](modeling_aria.py_docs.md)

### `moe_topk`

Occurrences: 4

Context: ...indices = torch.topk(router_logits, k=self.config.moe_topk, dim=1)         scores = nn.functional.softmax(to...

[View in documentation](modeling_aria.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...el.from_config(config.vision_config)         self.multi_modal_projector = AriaProjector(config)         self.language_mod...

[View in documentation](modeling_aria.py_docs.md)

### `multihead_attn`

Occurrences: 2

Context: ...e0244fe1/aria/model/projector.py#L48         self.multihead_attn = nn.MultiheadAttention(hidden_size, num_heads, b...

[View in documentation](modeling_aria.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_aria.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_aria.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_aria.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...attentions": AriaTextAttention,     }      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_aria.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...den_size         num_heads = config.vision_config.num_attention_heads         self.num_heads = num_heads         self.q...

[View in documentation](modeling_aria.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...t_weights (torch.Tensor): Weight tensor of shape (num_experts, in_features, out_features).         tokens_per_e...

[View in documentation](modeling_aria.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...n_size = config.vision_config.hidden_size         num_heads = config.vision_config.num_attention_heads       ...

[View in documentation](modeling_aria.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = AriaTextRMSNorm(c...

[View in documentation](modeling_aria.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_aria.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_aria.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_aria.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...               Input tensor of shape (batch_size, num_patches, kv_dim).             attn_mask (`torch.Tensor`, ...

[View in documentation](modeling_aria.py_docs.md)

### `num_tokens`

Occurrences: 6

Context: ...ken_states (torch.Tensor): Input tensor of shape (num_tokens, in_features).         expert_weights (torch.Tens...

[View in documentation](modeling_aria.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_aria.py_docs.md)

### `original_dtype`

Occurrences: 2

Context: ...lf.route_tokens_to_experts(router_logits)         original_dtype = top_k_index.dtype         tokens_per_expert = t...

[View in documentation](modeling_aria.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_aria.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_aria.py_docs.md)

### `original_shape`

Occurrences: 3

Context: ...en_states: torch.Tensor) -> torch.Tensor:         original_shape = hidden_states.shape         hidden_states = hid...

[View in documentation](modeling_aria.py_docs.md)

### `out_features`

Occurrences: 10

Context: ...Weight tensor of shape (num_experts, in_features, out_features).         tokens_per_expert (torch.Tensor): Numbe...

[View in documentation](modeling_aria.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...en dimension of the feed-forward network.         output_dim (`int`):             Output dimension.     """   ...

[View in documentation](modeling_aria.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...alues, patch_attention_mask=patch_attention_mask, output_hidden_states=True         )         image_attn_mask = None    ...

[View in documentation](modeling_aria.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_aria.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_aria.py_docs.md)

### `past_key_values`

Occurrences: 42

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_aria.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_aria.py_docs.md)

### `patch_attention_mask`

Occurrences: 5

Context: ...elf.config.vision_feature_layer         )         patch_attention_mask = self._create_patch_attention_mask(pixel_mask)  ...

[View in documentation](modeling_aria.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...sion=1,             size=self.vision_tower.config.patch_size,             step=self.vision_tower.config.patch_...

[View in documentation](modeling_aria.py_docs.md)

### `patch_to_query_dict`

Occurrences: 5

Context: ...,     ):         super().__init__()          self.patch_to_query_dict = config.projector_patch_to_query_dict         se...

[View in documentation](modeling_aria.py_docs.md)

### `patches_subgrid`

Occurrences: 4

Context: ...el_mask is None:             return None          patches_subgrid = pixel_mask.unfold(             dimension=1,    ...

[View in documentation](modeling_aria.py_docs.md)

### `permuted_tokens`

Occurrences: 2

Context: ..._indices = torch.argsort(flatten_indices)         permuted_tokens = hidden_states.index_select(0, sorted_indices //...

[View in documentation](modeling_aria.py_docs.md)

### `pixel_mask`

Occurrences: 18

Context: ...         pixel_values: torch.FloatTensor,         pixel_mask: Optional[torch.FloatTensor] = None,         visi...

[View in documentation](modeling_aria.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         pixel_mask: Optional[...

[View in documentation](modeling_aria.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_aria.py_docs.md)

### `position_ids`

Occurrences: 32

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_aria.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_aria.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = AriaTextRMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_aria.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_aria.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_aria.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_aria.py_docs.md)

### `projector_patch_to_query_dict`

Occurrences: 1

Context: ...it__()          self.patch_to_query_dict = config.projector_patch_to_query_dict         self.in_features = config.vision_config.h...

[View in documentation](modeling_aria.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_aria.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...s         self.num_heads = num_heads         self.q_proj = nn.Linear(hidden_size, hidden_size, bias=False)...

[View in documentation](modeling_aria.py_docs.md)

### `query_num`

Occurrences: 2

Context: ...tch_to_query_dict.keys()}."             )         query_num = self.patch_to_query_dict[num_patches]          ...

[View in documentation](modeling_aria.py_docs.md)

### `query_number`

Occurrences: 1

Context: ...orch.Tensor`: Output tensor of shape (batch_size, query_number, output_dim).         """         batch_size, num...

[View in documentation](modeling_aria.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_aria.py_docs.md)

### `reconfigures`

Occurrences: 1

Context: ...rocess all tokens without routing.     This class reconfigures the intermediate size in comparison to the LlamaM...

[View in documentation](modeling_aria.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: AriaTextConfig, ...

[View in documentation](modeling_aria.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...sk is not None:             attn_mask = attn_mask.repeat_interleave(self.num_heads, 0)             attn_mask = attn_m...

[View in documentation](modeling_aria.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_aria.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_aria.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_aria.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... = AriaTextRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = AriaText...

[View in documentation](modeling_aria.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_aria.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_aria.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_aria.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_aria.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = AriaTextRotaryEmbedding(config=config)         ...

[View in documentation](modeling_aria.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...return expert_output + shared_expert_output   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_aria.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...fig.hidden_size, config.moe_num_experts)      def route_tokens_to_experts(self, router_logits):         top_logits, top_ind...

[View in documentation](modeling_aria.py_docs.md)

### `router_logits`

Occurrences: 6

Context: ...m_experts)      def route_tokens_to_experts(self, router_logits):         top_logits, top_indices = torch.topk(ro...

[View in documentation](modeling_aria.py_docs.md)

### `selected_image_feature`

Occurrences: 2

Context: ...mask = torch.logical_not(flattened_mask)          selected_image_feature = image_outputs.hidden_states[vision_feature_laye...

[View in documentation](modeling_aria.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = AriaTextAttention(config=config, layer_idx=laye...

[View in documentation](modeling_aria.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_aria.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_aria.py_docs.md)

### `sequential_experts_gemm`

Occurrences: 2

Context: ...* self.up_proj(x))         return down_proj   def sequential_experts_gemm(token_states, expert_weights, tokens_per_expert):...

[View in documentation](modeling_aria.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_aria.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_aria.py_docs.md)

### `shared_expert_output`

Occurrences: 2

Context: ...ates, router_logits).view(original_shape)         shared_expert_output = self.shared_experts(hidden_states.view(original...

[View in documentation](modeling_aria.py_docs.md)

### `shared_experts`

Occurrences: 2

Context: ...  self.experts = AriaExperts(config)         self.shared_experts = AriaSharedExpertsMLP(config)         self.confi...

[View in documentation](modeling_aria.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_aria.py_docs.md)

### `slice_indices`

Occurrences: 4

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_aria.py_docs.md)

### `sorted_indices`

Occurrences: 3

Context: ...       flatten_indices = indices.view(-1)         sorted_indices = torch.argsort(flatten_indices)         permuted...

[View in documentation](modeling_aria.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_aria.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...aTextDecoderLayer", "AriaGroupedExpertsGemm"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_aria.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...hidden_size         self.hidden_features = config.text_config.hidden_size         self.output_dim = config.text...

[View in documentation](modeling_aria.py_docs.md)

### `token_states`

Occurrences: 6

Context: ...   return down_proj   def sequential_experts_gemm(token_states, expert_weights, tokens_per_expert):     """     ...

[View in documentation](modeling_aria.py_docs.md)

### `tokens_per_expert`

Occurrences: 9

Context: ...ential_experts_gemm(token_states, expert_weights, tokens_per_expert):     """     Compute the matrix multiplication (...

[View in documentation](modeling_aria.py_docs.md)

### `top_indices`

Occurrences: 2

Context: ...experts(self, router_logits):         top_logits, top_indices = torch.topk(router_logits, k=self.config.moe_top...

[View in documentation](modeling_aria.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...n_states, router_logits) -> torch.Tensor:         top_k_index, top_k_weights = self.route_tokens_to_experts(rou...

[View in documentation](modeling_aria.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ter_logits) -> torch.Tensor:         top_k_index, top_k_weights = self.route_tokens_to_experts(router_logits)    ...

[View in documentation](modeling_aria.py_docs.md)

### `top_logits`

Occurrences: 2

Context: ...e_tokens_to_experts(self, router_logits):         top_logits, top_indices = torch.topk(router_logits, k=self.c...

[View in documentation](modeling_aria.py_docs.md)

### `torch`

Occurrences: 142

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_aria.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...   This file was automatically generated from src/transformers/models/aria/modular_aria.py. #               Do N...

[View in documentation](modeling_aria.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... import AutoProcessor, AutoModel         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modeling_aria.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...instance(module, AriaProjector):             init.trunc_normal_(module.query, std=self.config.initializer_range) ...

[View in documentation](modeling_aria.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_aria.py_docs.md)

### `unpermuted_tokens`

Occurrences: 5

Context: ... self.fc2(fc1_output, tokens_per_expert)          unpermuted_tokens = torch.zeros(             (top_k_weights.shape[0...

[View in documentation](modeling_aria.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_aria.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_aria.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_aria.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_aria.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...idden_size, hidden_size, bias=False)         self.v_proj = nn.Linear(hidden_size, hidden_size, bias=False)...

[View in documentation](modeling_aria.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_aria.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_aria.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...  super().__init__()         hidden_size = config.vision_config.hidden_size         num_heads = config.vision_con...

[View in documentation](modeling_aria.py_docs.md)

### `vision_feature_layer`

Occurrences: 12

Context: ...mask: Optional[torch.FloatTensor] = None,         vision_feature_layer: int = -1,     ):         """         Obtains ima...

[View in documentation](modeling_aria.py_docs.md)

### `vision_tower`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_aria.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_aria.py_docs.md)

### `zero_tensor`

Occurrences: 2

Context: ... the beginning for offset index's convenience     zero_tensor = torch.zeros(1, dtype=torch.long, device=cumsum_...

[View in documentation](modeling_aria.py_docs.md)

