# Keywords: modeling_llama4.py

**File**: `src/transformers/models/llama4/modeling_llama4.py`
**Keywords extracted**: 347

---

## Keyword Index

### `.configuration_llama4`

Occurrences: 1

Context: ...n.functional as F  from transformers.models.llama4.configuration_llama4 import Llama4VisionConfig  from ... import initia...

[View in documentation](modeling_llama4.py_docs.md)

### `ACT2FN`

Occurrences: 5

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_llama4.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...amic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_llama4.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, MllamaVisionModel          >>> checkpoint = "met...

[View in documentation](modeling_llama4.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Llama4ForCausalLM          >>> model = Llama4For...

[View in documentation](modeling_llama4.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast,...

[View in documentation](modeling_llama4.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, CausalLMOutputWithPast, ModelOutput from ...mode...

[View in documentation](modeling_llama4.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_llama4.py_docs.md)

### `Callable`

Occurrences: 4

Context: ... License. import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_llama4.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...   # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()             loss = loss_fct(                 sh...

[View in documentation](modeling_llama4.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_llama4.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_llama4.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_llama4.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_llama4.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_llama4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The LLAMA4 and HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_llama4.py_docs.md)

### `Image`

Occurrences: 6

Context: ...e:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_llama4.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...ionMLP(config)          self.input_layernorm = nn.LayerNorm(config.hidden_size)         self.post_attention_l...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4CausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Llama4CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4Config`

Occurrences: 4

Context: ...ck_model_inputs from .configuration_llama4 import Llama4Config, Llama4TextConfig   logger = logging.get_logger(_...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4ForCausalLM`

Occurrences: 5

Context: ..._values if use_cache else None,         )   class Llama4ForCausalLM(Llama4PreTrainedModel, GenerationMixin):     _no_...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4ForConditionalGeneration`

Occurrences: 2

Context: ...         attentions=attentions,         )   class Llama4ForConditionalGeneration(Llama4PreTrainedModel, GenerationMixin):     _no_...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4MultiModalProjector`

Occurrences: 2

Context: ...lf.activation_fn(self.fc2(hidden_states))   class Llama4MultiModalProjector(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4PreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class Llama4PreTrainedModel(PreTrainedModel):     config: Llama4Config     in...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4Router`

Occurrences: 2

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class Llama4Router(nn.Linear):     def __init__(self, config):      ...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Llama4TextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextDecoderLayer`

Occurrences: 6

Context: ...         return attn_output, attn_weights   class Llama4TextDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextExperts`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class Llama4TextExperts(nn.Module):     def __init__(self, config: Llama4...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextL2Norm`

Occurrences: 2

Context: ...         return self.down_proj(down_proj)   class Llama4TextL2Norm(torch.nn.Module):     def __init__(self, eps: flo...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextMLP`

Occurrences: 3

Context: ...ize)         return next_states   # Phi3MLP class Llama4TextMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextModel`

Occurrences: 3

Context: ...ng_vlm, std=module.scale)   @auto_docstring class Llama4TextModel(Llama4PreTrainedModel):     _no_split_modules = [...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextMoe`

Occurrences: 4

Context: ...es, router_logits   @use_kernel_forward_from_hub("Llama4TextMoe") class Llama4TextMoe(nn.Module):     def __init_...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextRMSNorm`

Occurrences: 4

Context: ...r(self):         return f"eps={self.eps}"   class Llama4TextRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4TextRotaryEmbedding`

Occurrences: 2

Context: ...LlamaRotaryEmbedding with Llama->Llama4Text class Llama4TextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4UnfoldConvolution`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class Llama4UnfoldConvolution(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionAttention`

Occurrences: 2

Context: ...ut.type_as(key)  # but this drops to 8e-3   class Llama4VisionAttention(nn.Module):     def __init__(self, config: Llama4...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionConfig`

Occurrences: 7

Context: ...formers.models.llama4.configuration_llama4 import Llama4VisionConfig  from ... import initialization as init from ...a...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionEncoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class Llama4VisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionEncoderLayer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class Llama4VisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Llama4VisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionMLP2`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class Llama4VisionMLP2(torch.nn.Module):     def __init__(self, config):...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionModel`

Occurrences: 4

Context: ...ean=0.0, std=std)         elif isinstance(module, Llama4VisionModel):             init.normal_(module.class_embedding...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionPixelShuffleMLP`

Occurrences: 2

Context: ...ensor.shape[-1])     return output_tensor   class Llama4VisionPixelShuffleMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_llama4.py_docs.md)

### `Llama4VisionRotaryEmbedding`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Llama4VisionRotaryEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_llama4.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Llama4Text class Llama4TextRotaryEmbe...

[View in documentation](modeling_llama4.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, LlavaForConditionalGeneration          >>> model = LlavaForConditionalGeneratio...

[View in documentation](modeling_llama4.py_docs.md)

### `LongTensor`

Occurrences: 17

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_llama4.py_docs.md)

### `MllamaVisionModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, MllamaVisionModel          >>> checkpoint = "meta-llama/Llama-3.2-1...

[View in documentation](modeling_llama4.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, ModelOutput from ...modeling_rope_utils import (     ROPE_INI...

[View in documentation](modeling_llama4.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Llama4TextDecoderLayer(config, laye...

[View in documentation](modeling_llama4.py_docs.md)

### `Optional`

Occurrences: 66

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modeling_llama4.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_llama4.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_llama4.py_docs.md)

### `PrefixTuning`

Occurrences: 1

Context: ... attn mask in case it is longer, which happens in PrefixTuning with peft                 shift_attention_mask = ...

[View in documentation](modeling_llama4.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_llama4.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_llama4.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_llama4.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_llama4.py_docs.md)

### `__init__`

Occurrences: 44

Context: ...__)   class Llama4TextExperts(nn.Module):     def __init__(self, config: Llama4TextConfig):         super()....

[View in documentation](modeling_llama4.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_llama4.py_docs.md)

### `_norm`

Occurrences: 4

Context: ...uper().__init__()         self.eps = eps      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_llama4.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...self.expert_dim, self.hidden_size)))         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_llama4.py_docs.md)

### `activation_fn`

Occurrences: 7

Context: ...ize, config.hidden_size, bias=False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_llama4.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_llama4.py_docs.md)

### `apply_rotary_emb`

Occurrences: 2

Context: ...attention_scaling          return freqs_cis   def apply_rotary_emb(     xq: torch.Tensor,     xk: torch.Tensor,     ...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...ing = config.attn_temperature_tuning         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_states`

Occurrences: 2

Context: ...(hidden_states)          # Self Attention         attention_states, _ = self.self_attn(             hidden_states=hi...

[View in documentation](modeling_llama4.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...e         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]         self.self...

[View in documentation](modeling_llama4.py_docs.md)

### `attn_output`

Occurrences: 20

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_llama4.py_docs.md)

### `attn_scale`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attn_scale = config.attn_scale         self.floor_scale = co...

[View in documentation](modeling_llama4.py_docs.md)

### `attn_scales`

Occurrences: 4

Context: ...erature_tuning and not self.use_rope:             attn_scales = (                 torch.log1p(torch.floor((cach...

[View in documentation](modeling_llama4.py_docs.md)

### `attn_temperature_tuning`

Occurrences: 3

Context: ...elf.floor_scale = config.floor_scale         self.attn_temperature_tuning = config.attn_temperature_tuning         self.att...

[View in documentation](modeling_llama4.py_docs.md)

### `attn_weights`

Occurrences: 24

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_llama4.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_llama4.py_docs.md)

### `base_model_prefix`

Occurrences: 4

Context: ...no_split_modules = ["Llama4TextDecoderLayer"]     base_model_prefix = "model"     input_modalities = "text"     confi...

[View in documentation](modeling_llama4.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_llama4.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ... Args:             hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)             selected_ex...

[View in documentation](modeling_llama4.py_docs.md)

### `batch_size_times_num_tiles`

Occurrences: 4

Context: ...media and num_chunks are both currently 1         batch_size_times_num_tiles, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_llama4.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_llama4.py_docs.md)

### `cache_position`

Occurrences: 26

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_llama4.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_llama4.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_llama4.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_llama4.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modeling_llama4.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from .configuration_llama4 import Llama4Config, L...

[View in documentation](modeling_llama4.py_docs.md)

### `chunked_attention`

Occurrences: 1

Context: ...eate_causal_mask(**mask_kwargs),                 "chunked_attention": create_chunked_causal_mask(**mask_kwargs),     ...

[View in documentation](modeling_llama4.py_docs.md)

### `class_embedding`

Occurrences: 5

Context: ...ama4VisionModel):             init.normal_(module.class_embedding, std=module.scale)             init.normal_(modul...

[View in documentation](modeling_llama4.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_llama4.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_llama4.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     config: Llama4TextConfig      def __init__(...

[View in documentation](modeling_llama4.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_llama4.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_chunked_causal_mask from ...modeling_flas...

[View in documentation](modeling_llama4.py_docs.md)

### `create_chunked_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_chunked_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_llama4.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...ions,         )   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava causal language mode...

[View in documentation](modeling_llama4.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_llama4.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_llama4.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_llama4.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_llama4.py_docs.md)

### `down_proj`

Occurrences: 7

Context: ...f.hidden_size, 2 * self.expert_dim))         self.down_proj = nn.Parameter(torch.empty((self.num_experts, sel...

[View in documentation](modeling_llama4.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_llama4.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...ted from transformers.models.llama.modeling_llama.eager_attention_forward -> llama4 doesn't cast attn weights to fp32 def e...

[View in documentation](modeling_llama4.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_llama4.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_llama4.py_docs.md)

### `encoded_patches`

Occurrences: 4

Context: ...= Llama4VisionMLP2(config)      def forward(self, encoded_patches: torch.Tensor) -> torch.Tensor:         encoded_p...

[View in documentation](modeling_llama4.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_llama4.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_llama4.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_llama4.py_docs.md)

### `expert_dim`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.expert_dim = self.intermediate_size         self.gate_up_pro...

[View in documentation](modeling_llama4.py_docs.md)

### `extra_repr`

Occurrences: 2

Context: ... return self._norm(x.float()).type_as(x)      def extra_repr(self):         return f"eps={self.eps}"   class L...

[View in documentation](modeling_llama4.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...model interleaves dense / sparse             self.feed_forward = Llama4TextMoe(config)         else:            ...

[View in documentation](modeling_llama4.py_docs.md)

### `flex_attention`

Occurrences: 1

Context: ...elf.config._attn_implementation not in ["eager", "flex_attention"]:             attention_interface = ALL_ATTENTIO...

[View in documentation](modeling_llama4.py_docs.md)

### `floor_scale`

Occurrences: 3

Context: ... self.attn_scale = config.attn_scale         self.floor_scale = config.floor_scale         self.attn_temperatur...

[View in documentation](modeling_llama4.py_docs.md)

### `forward`

Occurrences: 25

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_llama4.py_docs.md)

### `freq_cis`

Occurrences: 4

Context: ...gs to be shared across the decoder layers         freq_cis = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modeling_llama4.py_docs.md)

### `freq_dim`

Occurrences: 4

Context: ... the coordinates of the 2d matrix along y         freq_dim = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_llama4.py_docs.md)

### `freqs_ci`

Occurrences: 25

Context: ...coder, defined as below def reshape_for_broadcast(freqs_ci: torch.Tensor, query: torch.Tensor):     ndim = q...

[View in documentation](modeling_llama4.py_docs.md)

### `freqs_cis`

Occurrences: 7

Context: ...osition_ids_expanded).transpose(1, 2)             freqs_cis = torch.polar(torch.ones_like(freqs), freqs)  # C...

[View in documentation](modeling_llama4.py_docs.md)

### `freqs_x`

Occurrences: 2

Context: ...)[: (freq_dim // 2)].float() / freq_dim))         freqs_x = ((frequencies_x + 1)[..., None] * rope_freq[Non...

[View in documentation](modeling_llama4.py_docs.md)

### `freqs_y`

Occurrences: 2

Context: ...e, None, :]).repeat_interleave(2, dim=-1)         freqs_y = ((frequencies_y + 1)[..., None] * rope_freq[Non...

[View in documentation](modeling_llama4.py_docs.md)

### `frequencies_x`

Occurrences: 2

Context: ...     img_idx[-1, -1] = -2  # ID_CLS_TOKEN         frequencies_x = img_idx % idx  # get the coordinates of the 2d ...

[View in documentation](modeling_llama4.py_docs.md)

### `frequencies_y`

Occurrences: 2

Context: ... the coordinates of the 2d matrix along x         frequencies_y = img_idx // idx  # get the coordinates of the 2d...

[View in documentation](modeling_llama4.py_docs.md)

### `from`

Occurrences: 33

Context: ... and # limitations under the License. import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_llama4.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...orCausalLM          >>> model = Llama4ForCausalLM.from_pretrained("meta-llama4/Llama4-2-7b-hf")         >>> tokeniz...

[View in documentation](modeling_llama4.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_llama4.py_docs.md)

### `full_like`

Occurrences: 1

Context: ... self.top_k, dim=1)         router_scores = torch.full_like(router_logits, float("-inf")).scatter_(1, router_...

[View in documentation](modeling_llama4.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...e_size          self.config = config         self.gate_proj = nn.Linear(config.hidden_size, intermediate_size...

[View in documentation](modeling_llama4.py_docs.md)

### `gate_up`

Occurrences: 2

Context: ...e_up_proj.shape[0], -1, self.hidden_size)         gate_up = torch.bmm(hidden_states, self.gate_up_proj)    ...

[View in documentation](modeling_llama4.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ....expert_dim = self.intermediate_size         self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modeling_llama4.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_llama4.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self.language_model.set_decoder(decoder)      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modeling_llama4.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...return self.language_model.get_decoder()      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_llama4.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...ffleMLP(config)         self.post_init()      def get_input_embeddings(self):         """         This function is used ...

[View in documentation](modeling_llama4.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...Llama4Config, Llama4TextConfig   logger = logging.get_logger(__name__)   class Llama4TextExperts(nn.Module):  ...

[View in documentation](modeling_llama4.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_output_embeddings(self):         return self.language_model.get_out...

[View in documentation](modeling_llama4.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...hidden_state         return hidden_state      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_llama4.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_llama4.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...a4TextRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_llama4.py_docs.md)

### `head_dim`

Occurrences: 24

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_llama4.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...idden_size)))         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_llama4.py_docs.md)

### `hidden_dim`

Occurrences: 6

Context: ...f.top_k = config.num_experts_per_tok         self.hidden_dim = config.hidden_size         self.num_experts = c...

[View in documentation](modeling_llama4.py_docs.md)

### `hidden_shape`

Occurrences: 7

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_llama4.py_docs.md)

### `hidden_size`

Occurrences: 49

Context: ...iate_size = config.intermediate_size         self.hidden_size = config.hidden_size         self.expert_dim = se...

[View in documentation](modeling_llama4.py_docs.md)

### `hidden_state`

Occurrences: 47

Context: ...den_size)      def forward(         self,         hidden_state: torch.Tensor,         freqs_ci: torch.Tensor,   ...

[View in documentation](modeling_llama4.py_docs.md)

### `hidden_states`

Occurrences: 103

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](modeling_llama4.py_docs.md)

### `https`

Occurrences: 4

Context: ...ey_states)          # Use temperature tuning from https://huggingface.co/papers/2501.19399) to NoROPE lay...

[View in documentation](modeling_llama4.py_docs.md)

### `image_features`

Occurrences: 11

Context: ...     bias=False,         )      def forward(self, image_features):         hidden_states = self.linear_1(image_fea...

[View in documentation](modeling_llama4.py_docs.md)

### `image_hidden_states`

Occurrences: 4

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_llama4.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         if vision_feat...

[View in documentation](modeling_llama4.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ... k, v in kwargs.items() if v is not None}         image_outputs = self.vision_model(pixel_values, output_hidden_s...

[View in documentation](modeling_llama4.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...:         super().__init__()         idx = config.image_size // config.patch_size         img_idx = torch.aran...

[View in documentation](modeling_llama4.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_llama4.py_docs.md)

### `img_idx`

Occurrences: 8

Context: ... = config.image_size // config.patch_size         img_idx = torch.arange(idx**2, dtype=torch.int32).reshape...

[View in documentation](modeling_llama4.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...llama4 import Llama4VisionConfig  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_llama4.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...s(module)         std = (             self.config.initializer_range             if hasattr(self.config, "initializer_...

[View in documentation](modeling_llama4.py_docs.md)

### `inner_dim`

Occurrences: 1

Context: ...e_ratio = config.pixel_shuffle_ratio         self.inner_dim = int(config.projector_input_dim // (self.pixel_s...

[View in documentation](modeling_llama4.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modeling_llama4.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_llama4.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ..._size=config.intermediate_size_mlp)          self.input_layernorm = Llama4TextRMSNorm(config.hidden_size, eps=confi...

[View in documentation](modeling_llama4.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...el(PreTrainedModel):     config: Llama4Config     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_llama4.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_llama4.py_docs.md)

### `input_tensor`

Occurrences: 7

Context: ...         return hidden_states   def pixel_shuffle(input_tensor, shuffle_ratio):     # input_tensor: [batch_size,...

[View in documentation](modeling_llama4.py_docs.md)

### `inputs_embeds`

Occurrences: 38

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_llama4.py_docs.md)

### `intermediate_size`

Occurrences: 16

Context: ...m_experts = config.num_local_experts         self.intermediate_size = config.intermediate_size         self.hidden_si...

[View in documentation](modeling_llama4.py_docs.md)

### `intermediate_size_mlp`

Occurrences: 1

Context: ... = Llama4TextMLP(config, intermediate_size=config.intermediate_size_mlp)          self.input_layernorm = Llama4TextRMSNor...

[View in documentation](modeling_llama4.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...t class Llama4TextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_llama4.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_llama4.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         self.use_rope = config.no_rope_lay...

[View in documentation](modeling_llama4.py_docs.md)

### `is_moe_layer`

Occurrences: 3

Context: ...ama4TextAttention(config, layer_idx)         self.is_moe_layer = layer_idx in config.moe_layers         if self....

[View in documentation](modeling_llama4.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_llama4.py_docs.md)

### `kernel_size`

Occurrences: 9

Context: ...self, config):         super().__init__()         kernel_size = config.patch_size         if isinstance(kernel_...

[View in documentation](modeling_llama4.py_docs.md)

### `key_out`

Occurrences: 2

Context: ...ch.view_as_real(query_ * freqs_ci).flatten(3)     key_out = torch.view_as_real(key_ * freqs_ci).flatten(3) ...

[View in documentation](modeling_llama4.py_docs.md)

### `key_states`

Occurrences: 22

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_llama4.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_llama4.py_docs.md)

### `language_model`

Occurrences: 10

Context: ...Llama4TextDecoderLayer"]     base_model_prefix = "language_model"     _tied_weights_keys = {"lm_head.weight": "mod...

[View in documentation](modeling_llama4.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_llama4.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ...     def __init__(self, config: Llama4TextConfig, layer_idx):         super().__init__()         self.config ...

[View in documentation](modeling_llama4.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ... = encoder_states + (hidden_states,)              layer_outputs = encoder_layer(                 hidden_state=hid...

[View in documentation](modeling_llama4.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ... = layer_idx         self.attention_type = config.layer_types[layer_idx]         self.self_attn = Llama4TextAtt...

[View in documentation](modeling_llama4.py_docs.md)

### `layernorm_post`

Occurrences: 2

Context: ...pre = nn.LayerNorm(self.hidden_size)         self.layernorm_post = nn.LayerNorm(self.hidden_size)          # encod...

[View in documentation](modeling_llama4.py_docs.md)

### `layernorm_pre`

Occurrences: 2

Context: ...dding(config)          # layer norms         self.layernorm_pre = nn.LayerNorm(self.hidden_size)         self.lay...

[View in documentation](modeling_llama4.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...fix = "language_model"     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_llama4.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_llama4.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()             loss = loss_f...

[View in documentation](modeling_llama4.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_llama4.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_llama4.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...at().contiguous()[..., ::2]         freqs = freqs.masked_fill(img_idx.reshape(-1, 1, 1) < 0, 0)         freq_ci...

[View in documentation](modeling_llama4.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, projected_vision_flat)       ...

[View in documentation](modeling_llama4.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_chunked_causal_...

[View in documentation](modeling_llama4.py_docs.md)

### `math`

Occurrences: 2

Context: ...sions and # limitations under the License. import math from collections.abc import Callable from datacla...

[View in documentation](modeling_llama4.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_llama4.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_llama4.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_llama4.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_llama4.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = self.language_model.prepare_inputs_for_generati...

[View in documentation](modeling_llama4.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...e_causal_mask, create_chunked_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_llama4.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_llama4.py_docs.md)

### `modeling_llama`

Occurrences: 3

Context: ..._logits   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Llama4Text class...

[View in documentation](modeling_llama4.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast, ...

[View in documentation](modeling_llama4.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...Past, CausalLMOutputWithPast, ModelOutput from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rop...

[View in documentation](modeling_llama4.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...NIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_llama4.py_docs.md)

### `moe_layers`

Occurrences: 1

Context: ...)         self.is_moe_layer = layer_idx in config.moe_layers         if self.is_moe_layer:  # the 128E model i...

[View in documentation](modeling_llama4.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...a4VisionModel(config.vision_config)          self.multi_modal_projector = Llama4MultiModalProjector(config)         self....

[View in documentation](modeling_llama4.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_llama4.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...(xk)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_llama4.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_model.set_output_embeddin...

[View in documentation](modeling_llama4.py_docs.md)

### `next_states`

Occurrences: 4

Context: ...(2, dim=-1)  # not supported for DTensors         next_states = torch.bmm((up * self.act_fn(gate)), self.down_p...

[View in documentation](modeling_llama4.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...q, attention_factor      # Ignore copy     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_llama4.py_docs.md)

### `no_rope_layers`

Occurrences: 1

Context: ...f.is_causal = True         self.use_rope = config.no_rope_layers[layer_idx]         self.q_proj = nn.Linear(      ...

[View in documentation](modeling_llama4.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_llama4.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      self.linear = nn.Linear(             config.num_channels * kernel_size[0] * kernel_size[1],             co...

[View in documentation](modeling_llama4.py_docs.md)

### `num_chunks`

Occurrences: 4

Context: ...e_return_dict          # num_concurrent_media and num_chunks are both currently 1         batch_size_times_num...

[View in documentation](modeling_llama4.py_docs.md)

### `num_concurrent_media`

Occurrences: 4

Context: ... None else self.config.use_return_dict          # num_concurrent_media and num_chunks are both currently 1         batch...

[View in documentation](modeling_llama4.py_docs.md)

### `num_expert`

Occurrences: 1

Context: ...the weights are viewed with another dim, to match num_expert, 1, shape * num_tokens, shape          Args:     ...

[View in documentation](modeling_llama4.py_docs.md)

### `num_experts`

Occurrences: 5

Context: ...tConfig):         super().__init__()         self.num_experts = config.num_local_experts         self.intermedi...

[View in documentation](modeling_llama4.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ...fig.num_local_experts         self.top_k = config.num_experts_per_tok      def forward(self, hidden_states):         ro...

[View in documentation](modeling_llama4.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_llama4.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Llama4TextRMSNorm...

[View in documentation](modeling_llama4.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...       A `torch.FloatTensor` of size (batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_llama4.py_docs.md)

### `num_key_value_groups`

Occurrences: 6

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_llama4.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_llama4.py_docs.md)

### `num_local_experts`

Occurrences: 4

Context: ...er().__init__()         self.num_experts = config.num_local_experts         self.intermediate_size = config.intermedi...

[View in documentation](modeling_llama4.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ... shuffle_ratio):     # input_tensor: [batch_size, num_patches, channels]     batch_size, num_patches, channels ...

[View in documentation](modeling_llama4.py_docs.md)

### `num_tokens`

Occurrences: 1

Context: ...with another dim, to match num_expert, 1, shape * num_tokens, shape          Args:             hidden_states (...

[View in documentation](modeling_llama4.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_llama4.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...e(1, 2)             freqs_cis = torch.polar(torch.ones_like(freqs), freqs)  # Convert to complex representati...

[View in documentation](modeling_llama4.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_llama4.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_llama4.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = None,     ):         # Self Att...

[View in documentation](modeling_llama4.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...im // (self.pixel_shuffle_ratio**2))         self.output_dim = config.projector_output_dim         self.mlp = ...

[View in documentation](modeling_llama4.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_llama4.py_docs.md)

### `output_tensor`

Occurrences: 2

Context: ...aped_tensor.permute(0, 2, 1, 3).contiguous()      output_tensor = reshaped_tensor.view(batch_size, -1, reshaped_t...

[View in documentation](modeling_llama4.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_llama4.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_llama4.py_docs.md)

### `past_key_values`

Occurrences: 35

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_llama4.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_llama4.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...lf.scale = config.hidden_size**-0.5          self.patch_embedding = Llama4UnfoldConvolution(config)          self.c...

[View in documentation](modeling_llama4.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...e, num_patches, channels = input_tensor.shape     patch_size = int(math.sqrt(num_patches))      input_tensor =...

[View in documentation](modeling_llama4.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...mage_features)         return hidden_states   def pixel_shuffle(input_tensor, shuffle_ratio):     # input_tensor:...

[View in documentation](modeling_llama4.py_docs.md)

### `pixel_shuffle_ratio`

Occurrences: 4

Context: ... config):         super().__init__()         self.pixel_shuffle_ratio = config.pixel_shuffle_ratio         self.inner_d...

[View in documentation](modeling_llama4.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...embedding      def forward(         self,         pixel_values: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_llama4.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_llama4.py_docs.md)

### `position_ids`

Occurrences: 18

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_llama4.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_llama4.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...chunks, num_patches, hidden_dim         )         positional_embedding = self.positional_embedding_vlm.to(dtype=hidden_s...

[View in documentation](modeling_llama4.py_docs.md)

### `positional_embedding_vlm`

Occurrences: 3

Context: ...std=module.scale)             init.normal_(module.positional_embedding_vlm, std=module.scale)   @auto_docstring class Llama4...

[View in documentation](modeling_llama4.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Llama4TextRMSNorm(config.hidden_size, eps=confi...

[View in documentation](modeling_llama4.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @check_model_inputs(...

[View in documentation](modeling_llama4.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ..._values is not None else None,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_llama4.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_llama4.py_docs.md)

### `projected_vision_flat`

Occurrences: 3

Context: ...res.view(-1, image_features.size(-1))             projected_vision_flat = self.multi_modal_projector(vision_flat).to(    ...

[View in documentation](modeling_llama4.py_docs.md)

### `projector_dropout`

Occurrences: 1

Context: ...[config.hidden_act]         self.dropout = config.projector_dropout      def forward(self, hidden_states):         hi...

[View in documentation](modeling_llama4.py_docs.md)

### `projector_input_dim`

Occurrences: 2

Context: ...lf.fc1 = nn.Linear(self.intermediate_size, config.projector_input_dim, bias=False)         self.fc2 = nn.Linear(config....

[View in documentation](modeling_llama4.py_docs.md)

### `projector_output_dim`

Occurrences: 3

Context: ..., bias=False)         self.fc2 = nn.Linear(config.projector_output_dim, config.projector_output_dim, bias=False)        ...

[View in documentation](modeling_llama4.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...e = config.no_rope_layers[layer_idx]         self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_llama4.py_docs.md)

### `qk_norm`

Occurrences: 5

Context: ...g.use_qk_norm and self.use_rope:             self.qk_norm = Llama4TextL2Norm(config.rms_norm_eps)      def ...

[View in documentation](modeling_llama4.py_docs.md)

### `query_out`

Occurrences: 2

Context: ...,:]     freqs_ci = freqs_ci.to(query_.device)     query_out = torch.view_as_real(query_ * freqs_ci).flatten(3...

[View in documentation](modeling_llama4.py_docs.md)

### `query_states`

Occurrences: 18

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modeling_llama4.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      # Ignore copy     def __init__(self, config...

[View in documentation](modeling_llama4.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_llama4.py_docs.md)

### `repeat_kv`

Occurrences: 5

Context: ...turn xq_out.type_as(xq), xk_out.type_as(xk)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_llama4.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_llama4.py_docs.md)

### `reshape_for_broadcast`

Occurrences: 2

Context: ...ent RoPE for vision encoder, defined as below def reshape_for_broadcast(freqs_ci: torch.Tensor, query: torch.Tensor):    ...

[View in documentation](modeling_llama4.py_docs.md)

### `reshaped_tensor`

Occurrences: 9

Context: ...eight, width, channels = input_tensor.size()      reshaped_tensor = input_tensor.view(batch_size, height, int(width...

[View in documentation](modeling_llama4.py_docs.md)

### `return_dict`

Occurrences: 18

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_llama4.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_llama4.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...           self.qk_norm = Llama4TextL2Norm(config.rms_norm_eps)      def forward(         self,         hidden_s...

[View in documentation](modeling_llama4.py_docs.md)

### `rope_freq`

Occurrences: 3

Context: ...n_size // config.num_attention_heads // 2         rope_freq = 1.0 / (config.rope_theta ** (torch.arange(0, fr...

[View in documentation](modeling_llama4.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_llama4.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_llama4.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_llama4.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_llama4.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Llama4TextRotaryEmbedding(config=config)       ...

[View in documentation](modeling_llama4.py_docs.md)

### `rotary_embedding`

Occurrences: 2

Context: ...self.num_patches, self.hidden_size))         self.rotary_embedding = Llama4VisionRotaryEmbedding(config)          # ...

[View in documentation](modeling_llama4.py_docs.md)

### `routed_in`

Occurrences: 4

Context: ...outer_logits = self.router(hidden_states)         routed_in = hidden_states.repeat(router_scores.shape[1], 1)...

[View in documentation](modeling_llama4.py_docs.md)

### `routed_out`

Occurrences: 3

Context: ...ter_scores.transpose(0, 1).reshape(-1, 1)         routed_out = self.experts(routed_in)         out = self.shar...

[View in documentation](modeling_llama4.py_docs.md)

### `router_indices`

Occurrences: 2

Context: ....forward(hidden_states)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=1)   ...

[View in documentation](modeling_llama4.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...ok      def forward(self, hidden_states):         router_logits = super().forward(hidden_states)         router_t...

[View in documentation](modeling_llama4.py_docs.md)

### `router_scores`

Occurrences: 9

Context: ...ch.topk(router_logits, self.top_k, dim=1)         router_scores = torch.full_like(router_logits, float("-inf")).s...

[View in documentation](modeling_llama4.py_docs.md)

### `router_top_value`

Occurrences: 2

Context: ...r_logits = super().forward(hidden_states)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_llama4.py_docs.md)

### `routing_weights`

Occurrences: 1

Context: ...sor): (batch_size * token_num, top_k)             routing_weights (torch.Tensor): (batch_size * token_num, top_k)  ...

[View in documentation](modeling_llama4.py_docs.md)

### `selected_experts`

Occurrences: 1

Context: ...(batch_size * token_num, hidden_size)             selected_experts (torch.Tensor): (batch_size * token_num, top_k)  ...

[View in documentation](modeling_llama4.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...type = config.layer_types[layer_idx]         self.self_attn = Llama4TextAttention(config, layer_idx)         ...

[View in documentation](modeling_llama4.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_llama4.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_llama4.py_docs.md)

### `set_decoder`

Occurrences: 2

Context: ...el.set_output_embeddings(new_embeddings)      def set_decoder(self, decoder):         self.language_model.set_d...

[View in documentation](modeling_llama4.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_llama4.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...f.language_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.language_mode...

[View in documentation](modeling_llama4.py_docs.md)

### `shared_expert`

Occurrences: 2

Context: ...  self.router = Llama4Router(config)         self.shared_expert = Llama4TextMLP(config)      def forward(self, hi...

[View in documentation](modeling_llama4.py_docs.md)

### `shift_attention_mask`

Occurrences: 3

Context: ...happens in PrefixTuning with peft                 shift_attention_mask = attention_mask[:, -(logits.shape[1] - 1) :].to(...

[View in documentation](modeling_llama4.py_docs.md)

### `shift_labels`

Occurrences: 3

Context: ...logits.device) != 0].contiguous()                 shift_labels = labels[..., 1:][shift_attention_mask.to(labels....

[View in documentation](modeling_llama4.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ...hape[1] - 1) :].to(logits.device)                 shift_logits = logits[..., :-1, :][shift_attention_mask.to(log...

[View in documentation](modeling_llama4.py_docs.md)

### `shuffle_ratio`

Occurrences: 6

Context: ...n hidden_states   def pixel_shuffle(input_tensor, shuffle_ratio):     # input_tensor: [batch_size, num_patches, c...

[View in documentation](modeling_llama4.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_llama4.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_llama4.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_llama4.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = ["past_k...

[View in documentation](modeling_llama4.py_docs.md)

### `text_config`

Occurrences: 4

Context: ..."initializer_range")             else self.config.text_config.initializer_range         )         if isinstance...

[View in documentation](modeling_llama4.py_docs.md)

### `token_num`

Occurrences: 3

Context: ...      hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)             selected_experts (torch...

[View in documentation](modeling_llama4.py_docs.md)

### `top_k`

Occurrences: 5

Context: ..._experts (torch.Tensor): (batch_size * token_num, top_k)             routing_weights (torch.Tensor): (bat...

[View in documentation](modeling_llama4.py_docs.md)

### `torch`

Occurrences: 165

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_llama4.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from trans...

[View in documentation](modeling_llama4.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from transformers.models.llama4.configurati...

[View in documentation](modeling_llama4.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.models.llama4.configuration_llama4 import Llama4V...

[View in documentation](modeling_llama4.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...        return out, router_logits   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Llama4Text class Llama4TextRotaryEmbe...

[View in documentation](modeling_llama4.py_docs.md)

### `transformers.models.llama.modeling_llama.eager_attention_forward`

Occurrences: 2

Context: ...e_heads * n_rep, slen, head_dim)   # Adapted from transformers.models.llama.modeling_llama.eager_attention_forward -> llama4 doesn't cast attn weights to fp32 def e...

[View in documentation](modeling_llama4.py_docs.md)

### `transformers.models.llama4.configuration_llama4`

Occurrences: 1

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.models.llama4.configuration_llama4 import Llama4VisionConfig  from ... import initia...

[View in documentation](modeling_llama4.py_docs.md)

### `type_as`

Occurrences: 6

Context: ...rd(self, x):         return self._norm(x.float()).type_as(x)      def extra_repr(self):         return f"ep...

[View in documentation](modeling_llama4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_llama4.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.up_proj = nn.Linear(config.hidden_size, intermediate_size...

[View in documentation](modeling_llama4.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_llama4.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_llama4.py_docs.md)

### `use_qk_norm`

Occurrences: 1

Context: ...g.attention_bias         )         if self.config.use_qk_norm and self.use_rope:             self.qk_norm = Lla...

[View in documentation](modeling_llama4.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_llama4.py_docs.md)

### `use_rope`

Occurrences: 4

Context: ...ropout         self.is_causal = True         self.use_rope = config.no_rope_layers[layer_idx]         self.q...

[View in documentation](modeling_llama4.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_llama4.py_docs.md)

### `value_states`

Occurrences: 12

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_llama4.py_docs.md)

### `view_as_complex`

Occurrences: 5

Context: ...uple[torch.Tensor, torch.Tensor]:     xq_ = torch.view_as_complex(xq.float().reshape(*xq.shape[:-1], -1, 2))     xk...

[View in documentation](modeling_llama4.py_docs.md)

### `view_as_real`

Occurrences: 4

Context: ...eshape(*xk.shape[:-1], -1, 2))     xq_out = torch.view_as_real(xq_ * freqs_cis[:, :, None, :]).flatten(3)     xk...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_adapter`

Occurrences: 2

Context: ....model = Llama4VisionEncoder(config)         self.vision_adapter = Llama4VisionPixelShuffleMLP(config)         sel...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_apply_rotary_emb`

Occurrences: 2

Context: ...ry.shape)]     return freqs_ci.view(*shape)   def vision_apply_rotary_emb(     query: torch.Tensor,     key: torch.Tensor, ...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...    self.linear_1 = nn.Linear(             config.vision_config.vision_output_dim,             config.text_config...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_eager_attention_forward`

Occurrences: 2

Context: ...d -> llama4 doesn't cast attn weights to fp32 def vision_eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 11

Context: ...         pixel_values: torch.FloatTensor,         vision_feature_select_strategy: str,         **kwargs,     ):         """       ...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_flat`

Occurrences: 2

Context: ...ature_select_strategy,             )              vision_flat = image_features.view(-1, image_features.size(-1)...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...(Llama4PreTrainedModel):     base_model_prefix = "vision_model"     input_modalities = "image"     _no_split_mod...

[View in documentation](modeling_llama4.py_docs.md)

### `vision_output_dim`

Occurrences: 1

Context: ...r_1 = nn.Linear(             config.vision_config.vision_output_dim,             config.text_config.hidden_size,     ...

[View in documentation](modeling_llama4.py_docs.md)

### `vocab_size`

Occurrences: 15

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_llama4.py_docs.md)

### `xk_out`

Occurrences: 2

Context: ...al(xq_ * freqs_cis[:, :, None, :]).flatten(3)     xk_out = torch.view_as_real(xk_ * freqs_cis[:, :, None, ...

[View in documentation](modeling_llama4.py_docs.md)

### `xq_out`

Occurrences: 2

Context: ...ex(xk.float().reshape(*xk.shape[:-1], -1, 2))     xq_out = torch.view_as_real(xq_ * freqs_cis[:, :, None, ...

[View in documentation](modeling_llama4.py_docs.md)

