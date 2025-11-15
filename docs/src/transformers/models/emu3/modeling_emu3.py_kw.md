# Keywords: modeling_emu3.py

**File**: `src/transformers/models/emu3/modeling_emu3.py`
**Keywords extracted**: 326

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_emu3.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_emu3.py_docs.md)

### `AutoEncoder`

Occurrences: 1

Context: ...d in     the VQ-VAE (Vector Quantized Variational AutoEncoder) paper. It quantizes continuous     input vectors...

[View in documentation](modeling_emu3.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: .... Image sizes can be obtained using             [`AutoImageProcessor`]. See [`Emu3ImageProcessor.__call__`] for detail...

[View in documentation](modeling_emu3.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_emu3.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_emu3.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...License.  import math from collections.abc import Callable from functools import cached_property from typing...

[View in documentation](modeling_emu3.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3Attention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Emu3Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3Config`

Occurrences: 7

Context: ...heck_model_inputs from .configuration_emu3 import Emu3Config, Emu3TextConfig, Emu3VQVAEConfig   def rotate_hal...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3DecoderLayer`

Occurrences: 4

Context: ...self.up_proj(x))         return down_proj   class Emu3DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3ForCausalLM`

Occurrences: 3

Context: ...ast_key_values,         )   @auto_docstring class Emu3ForCausalLM(Emu3PreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3ForConditionalGeneration`

Occurrences: 5

Context: ...      >>> from transformers import Emu3Processor, Emu3ForConditionalGeneration         >>> import torch         >>> import reque...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3ImageVocabularyMapping`

Occurrences: 2

Context: ...return video[:, 0] if is_image else video   class Emu3ImageVocabularyMapping:     """     A class for mapping discrete image t...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3MLP`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Emu3MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3Model`

Occurrences: 3

Context: ... attentions=outputs.attentions,         )   class Emu3Model(Emu3PreTrainedModel):     _checkpoint_conversion_...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3PreTrainedModel`

Occurrences: 6

Context: ...urn img_tokens.to(device)   @auto_docstring class Emu3PreTrainedModel(PreTrainedModel):     config: Emu3Config     base...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3Processor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import Emu3Processor, Emu3ForConditionalGeneration         >>> import ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3RMSNorm`

Occurrences: 5

Context: ...s   @use_kernel_forward_from_hub("RMSNorm") class Emu3RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3RotaryEmbedding`

Occurrences: 2

Context: ...ue     _supports_attention_backend = True   class Emu3RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3TextModel`

Occurrences: 4

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class Emu3TextModel(Emu3PreTrainedModel):     _can_record_outputs = {...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAE`

Occurrences: 3

Context: ...uggingface.co/papers/2203.13131).     """ ) class Emu3VQVAE(PreTrainedModel):     config: Emu3VQVAEConfig    ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEAttentionBlock`

Occurrences: 5

Context: ...          return residual + hidden_states   class Emu3VQVAEAttentionBlock(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEConv3d`

Occurrences: 7

Context: ...dden_states)         return hidden_states   class Emu3VQVAEConv3d(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEDecoder`

Occurrences: 2

Context: ...2, 1, 3, 4)          return hidden_states   class Emu3VQVAEDecoder(nn.Module):     def __init__(self, config: Emu3VQ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEDownBlock`

Occurrences: 2

Context: ...uant_states)         return hidden_states   class Emu3VQVAEDownBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEEncoder`

Occurrences: 2

Context: ...den_states)          return hidden_states   class Emu3VQVAEEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEEncoderConvDownsample`

Occurrences: 2

Context: ...idth)         return min_encoding_indices   class Emu3VQVAEEncoderConvDownsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEEncoderConvUpsample`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Emu3VQVAEEncoderConvUpsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEGroupNorm`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Emu3VQVAEGroupNorm(nn.GroupNorm):     """     Same as the torch Grou...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEMiddleBlock`

Occurrences: 3

Context: ...groups, self.weight, self.bias, self.eps)   class Emu3VQVAEMiddleBlock(nn.Module):     def __init__(self, config, in_cha...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEResnetBlock`

Occurrences: 6

Context: ...          return residual + hidden_states   class Emu3VQVAEResnetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAESpatialNorm`

Occurrences: 6

Context: ...dden_states)         return hidden_states   class Emu3VQVAESpatialNorm(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAETemporalDownsample`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Emu3VQVAETemporalDownsample(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAETemporalResnetBlock`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class Emu3VQVAETemporalResnetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAETemporalUpsample`

Occurrences: 2

Context: ...uant_states)         return hidden_states   class Emu3VQVAETemporalUpsample(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEUpBlock`

Occurrences: 2

Context: ...den_states)          return hidden_states   class Emu3VQVAEUpBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_emu3.py_docs.md)

### `Emu3VQVAEVectorQuantizer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class Emu3VQVAEVectorQuantizer(nn.Module):     """     A module for vector quant...

[View in documentation](modeling_emu3.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...    )      def forward(self, hidden_states: torch.FloatTensor, quant_states: Optional[torch.FloatTensor] = None...

[View in documentation](modeling_emu3.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_emu3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_emu3.py_docs.md)

### `GroupNorm`

Occurrences: 9

Context: ...  super().__init__()         self.norm_layer = nn.GroupNorm(             num_channels=out_channels,          ...

[View in documentation](modeling_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_emu3.py_docs.md)

### `Image`

Occurrences: 6

Context: ...  >>> import requests         >>> from PIL import Image          >>> model = Emu3ForCausalLM.from_pretrai...

[View in documentation](modeling_emu3.py_docs.md)

### `LongTensor`

Occurrences: 27

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_emu3.py_docs.md)

### `ModuleList`

Occurrences: 13

Context: ...er = in_channel_multiplier         self.down = nn.ModuleList()         for i_level in range(self.num_resolutio...

[View in documentation](modeling_emu3.py_docs.md)

### `Optional`

Occurrences: 55

Context: ...nctools import cached_property from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modeling_emu3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_emu3.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_emu3.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_emu3.py_docs.md)

### `SpatialNorm`

Occurrences: 1

Context: ...s not used. This class makes it easier to     use SpatialNorm or GroupNorm without conditionals     """      de...

[View in documentation](modeling_emu3.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_emu3.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_emu3.py_docs.md)

### `VQGAN`

Occurrences: 4

Context: ...   A class for mapping discrete image tokens from VQGAN to BPE tokens.     """      def __init__(self, vo...

[View in documentation](modeling_emu3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_emu3.py_docs.md)

### `__init__`

Occurrences: 53

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: Emu3Config, layer_idx: int):       ...

[View in documentation](modeling_emu3.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...orQuantizer",     ]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, (nn....

[View in documentation](modeling_emu3.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_emu3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...mpt = processor.apply_chat_template(conversation, add_generation_prompt=True)         >>> image = Image.open(requests.get...

[View in documentation](modeling_emu3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> prompt = processor.apply_chat_template(conversation, add_generation_prompt=True)        ...

[View in documentation](modeling_emu3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_emu3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_emu3.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_emu3.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_emu3.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_emu3.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_emu3.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_emu3.py_docs.md)

### `attn_norm`

Occurrences: 3

Context: ...      if quant_channels is None:             self.attn_norm = Emu3VQVAEGroupNorm(num_channels=in_channels, nu...

[View in documentation](modeling_emu3.py_docs.md)

### `attn_norms`

Occurrences: 10

Context: ...()             attn = nn.ModuleList()             attn_norms = nn.ModuleList()             block_in = base_cha...

[View in documentation](modeling_emu3.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_emu3.py_docs.md)

### `attn_resolutions`

Occurrences: 3

Context: ...   block_in = block_out                 if config.attn_resolutions is not None and i_level in config.attn_resolution...

[View in documentation](modeling_emu3.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_emu3.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_emu3.py_docs.md)

### `base_channels`

Occurrences: 12

Context: ...lf.num_res_blocks = config.num_res_blocks         base_channels = config.base_channels         channel_multiplier...

[View in documentation](modeling_emu3.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ...PreTrainedModel):     config: Emu3VQVAEConfig     base_model_prefix = "emuvideovq"     main_input_name = "pixel_value...

[View in documentation](modeling_emu3.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...okens=100, do_sample=False)         >>> processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_emu3.py_docs.md)

### `batch_size`

Occurrences: 34

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_emu3.py_docs.md)

### `block_in`

Occurrences: 20

Context: ...         attn_norms = nn.ModuleList()             block_in = base_channels * in_channel_multiplier[i_level] ...

[View in documentation](modeling_emu3.py_docs.md)

### `block_out`

Occurrences: 6

Context: ...nels * in_channel_multiplier[i_level]             block_out = base_channels * channel_multiplier[i_level]    ...

[View in documentation](modeling_emu3.py_docs.md)

### `bpe2img`

Occurrences: 3

Context: ...f.image_tokens_str}      @cached_property     def bpe2img(self):         return {v: k for k, v in self.img2...

[View in documentation](modeling_emu3.py_docs.md)

### `bpe2img_mapping_tensor`

Occurrences: 2

Context: ...lf.img2bpe.items()}      @cached_property     def bpe2img_mapping_tensor(self):         mapping = torch.zeros(max(self.bpe...

[View in documentation](modeling_emu3.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...latten() for tokens in image_tokens_list]         bpe_tokens = torch.cat(bpe_tokens_list)         return bpe_t...

[View in documentation](modeling_emu3.py_docs.md)

### `bpe_tokens_list`

Occurrences: 2

Context: ...vqmodel.encode(pixel_values, image_sizes)         bpe_tokens_list = [self.vocabulary_mapping.convert_img2bpe(tokens...

[View in documentation](modeling_emu3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_emu3.py_docs.md)

### `cache_position`

Occurrences: 28

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_emu3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_emu3.py_docs.md)

### `cached_property`

Occurrences: 7

Context: ...ections.abc import Callable from functools import cached_property from typing import Optional, Union  import torch ...

[View in documentation](modeling_emu3.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_emu3.py_docs.md)

### `causal_mask`

Occurrences: 5

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_emu3.py_docs.md)

### `channel_multiplier`

Occurrences: 15

Context: ...it__()          self.num_resolutions = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blo...

[View in documentation](modeling_emu3.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from .configuration_emu3 import Emu3Config, Emu3T...

[View in documentation](modeling_emu3.py_docs.md)

### `codebook_size`

Occurrences: 3

Context: ...__()         self.embedding = nn.Embedding(config.codebook_size, config.embed_dim)         self.embedding.weight....

[View in documentation](modeling_emu3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from functools import cached_prop...

[View in documentation](modeling_emu3.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_emu3.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_emu3.py_docs.md)

### `conv_b`

Occurrences: 2

Context: ...=1,             padding=0,         )         self.conv_b = nn.Conv2d(             in_channels,            ...

[View in documentation](modeling_emu3.py_docs.md)

### `conv_in`

Occurrences: 4

Context: ...e_channels * channel_multiplier[-1]          self.conv_in = torch.nn.Conv2d(in_channels, base_channels, ker...

[View in documentation](modeling_emu3.py_docs.md)

### `conv_out`

Occurrences: 4

Context: ...els=block_in, eps=1e-6, affine=True)         self.conv_out = torch.nn.Conv2d(             block_in,         ...

[View in documentation](modeling_emu3.py_docs.md)

### `conv_y`

Occurrences: 2

Context: ...             affine=True,         )          self.conv_y = nn.Conv2d(             in_channels,            ...

[View in documentation](modeling_emu3.py_docs.md)

### `convert_bpe2img`

Occurrences: 2

Context: ...-1)         return img_tokens.to(device)      def convert_bpe2img(self, img_batch: torch.Tensor) -> torch.Tensor:  ...

[View in documentation](modeling_emu3.py_docs.md)

### `convert_img2bpe`

Occurrences: 2

Context: ...   mapping[k] = v         return mapping      def convert_img2bpe(self, img_batch: list[torch.Tensor]) -> torch.Ten...

[View in documentation](modeling_emu3.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_emu3.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...      return hidden_states   @auto_docstring(     custom_intro="""     The VQ-VAE model used in Emu3 for encodin...

[View in documentation](modeling_emu3.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.text_model(             a...

[View in documentation](modeling_emu3.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...e_embeds)          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_emu3.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.text_model(    ...

[View in documentation](modeling_emu3.py_docs.md)

### `decode`

Occurrences: 2

Context: ...)         ]          return image_tokens      def decode(self, hidden_states: torch.Tensor):         is_im...

[View in documentation](modeling_emu3.py_docs.md)

### `decode_image_tokens`

Occurrences: 3

Context: ...turn image_features      @torch.no_grad()     def decode_image_tokens(self, image_tokens: torch.LongTensor, height: int...

[View in documentation](modeling_emu3.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_emu3.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_emu3.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ds = model.generate(**inputs, max_new_tokens=100, do_sample=False)         >>> processor.batch_decode(generat...

[View in documentation](modeling_emu3.py_docs.md)

### `double_latent`

Occurrences: 3

Context: ...         in_channels = config.in_channels         double_latent = config.double_latent         latent_channels = ...

[View in documentation](modeling_emu3.py_docs.md)

### `down_block`

Occurrences: 2

Context: ... kernel_size=3, stride=1, padding=1)         self.down_block = Emu3VQVAEDownBlock(config)         self.middle_...

[View in documentation](modeling_emu3.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_emu3.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_emu3.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_emu3.py_docs.md)

### `embed_dim`

Occurrences: 21

Context: ...dding = nn.Embedding(config.codebook_size, config.embed_dim)         self.embedding.weight.data.uniform_(-1.0...

[View in documentation](modeling_emu3.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_emu3.py_docs.md)

### `embedding_sum`

Occurrences: 2

Context: ..._state_flattened**2, dim=1, keepdim=True)         embedding_sum = torch.sum(self.embedding.weight**2, dim=1)     ...

[View in documentation](modeling_emu3.py_docs.md)

### `encode`

Occurrences: 2

Context: ...odel is frozen          self.post_init()      def encode(self, pixel_values: torch.Tensor, image_sizes: to...

[View in documentation](modeling_emu3.py_docs.md)

### `eol_row`

Occurrences: 2

Context: ...Tensor:         device = img_batch.device         eol_row = torch.ones((img_batch.shape[0], 1), dtype=torch...

[View in documentation](modeling_emu3.py_docs.md)

### `eol_token_id`

Occurrences: 2

Context: ...:         self.vocab_map = vocab_map         self.eol_token_id = vocab_map.get("<|extra_200|>")         self.ima...

[View in documentation](modeling_emu3.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_emu3.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_emu3.py_docs.md)

### `fan_in`

Occurrences: 5

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_emu3.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")             if module.bias...

[View in documentation](modeling_emu3.py_docs.md)

### `forward`

Occurrences: 26

Context: ...ze, bias=config.attention_bias         )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_emu3.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...import Image          >>> model = Emu3ForCausalLM.from_pretrained("BAAI/Emu3-Chat-hf", dtype=torch.bfloat16)       ...

[View in documentation](modeling_emu3.py_docs.md)

### `functools`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from functools import cached_property from typing import Optiona...

[View in documentation](modeling_emu3.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_emu3.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...eturn_tensors="pt").to(model.device)          >>> generated_ids = model.generate(**inputs, max_new_tokens=100, do...

[View in documentation](modeling_emu3.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...oder):         self.text_model = decoder      def get_decoder(self):         return self.text_model      def ge...

[View in documentation](modeling_emu3.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...e_tokens_list)         return bpe_tokens      def get_image_features(self, pixel_values: torch.FloatTensor, image_size...

[View in documentation](modeling_emu3.py_docs.md)

### `get_image_tokens`

Occurrences: 2

Context: ...er(self):         return self.text_model      def get_image_tokens(self, pixel_values: torch.FloatTensor, image_size...

[View in documentation](modeling_emu3.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.text_model.get_input_e...

[View in documentation](modeling_emu3.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_emu3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...ecode(image_tokens)         return image      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_emu3.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_emu3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...= Emu3RotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_emu3.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...self, input, quant_states=None):         return F.group_norm(input, self.num_groups, self.weight, self.bias, s...

[View in documentation](modeling_emu3.py_docs.md)

### `head_dim`

Occurrences: 23

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_quant_states`

Occurrences: 12

Context: ...orch.Tensor, quant_states: torch.Tensor):         hidden_quant_states = torch.cat((hidden_states, quant_states), dim=0)...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...elf.head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         self.num_k...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_state`

Occurrences: 5

Context: ....0 / config.codebook_size)      def forward(self, hidden_state: torch.Tensor):         batch_size, temporal, cha...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_state_flattened`

Occurrences: 3

Context: ...state.permute(0, 1, 3, 4, 2).contiguous()         hidden_state_flattened = hidden_state.view(-1, channels)          # dist...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_state_sum`

Occurrences: 2

Context: ...dings e_j (z - e)^2 = z^2 + e^2 - 2 e * z         hidden_state_sum = torch.sum(hidden_state_flattened**2, dim=1, kee...

[View in documentation](modeling_emu3.py_docs.md)

### `hidden_states`

Occurrences: 240

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_emu3.py_docs.md)

### `i_block`

Occurrences: 10

Context: ...els * channel_multiplier[i_level]             for i_block in range(self.num_res_blocks):                 bl...

[View in documentation](modeling_emu3.py_docs.md)

### `i_level`

Occurrences: 13

Context: ...r         self.down = nn.ModuleList()         for i_level in range(self.num_resolutions):             block...

[View in documentation](modeling_emu3.py_docs.md)

### `image_embeds`

Occurrences: 5

Context: ...         if pixel_values is not None:             image_embeds = self.get_image_features(pixel_values, image_siz...

[View in documentation](modeling_emu3.py_docs.md)

### `image_features`

Occurrences: 9

Context: ...or height, width in image_sizes         ]         image_features = self.get_input_embeddings()(image_tokens)      ...

[View in documentation](modeling_emu3.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modeling_emu3.py_docs.md)

### `image_sizes`

Occurrences: 13

Context: ...     def encode(self, pixel_values: torch.Tensor, image_sizes: torch.Tensor):         is_image = pixel_values.n...

[View in documentation](modeling_emu3.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ..._id = vocab_map.get("<|extra_200|>")         self.image_token_id = vocab_map.get("<image>")      @cached_property ...

[View in documentation](modeling_emu3.py_docs.md)

### `image_tokens`

Occurrences: 12

Context: ...    codes = self.quantize(hidden_states)          image_tokens = codes.squeeze(1) if is_image else codes        ...

[View in documentation](modeling_emu3.py_docs.md)

### `image_tokens_list`

Occurrences: 2

Context: ...eight, width) for each image.         """         image_tokens_list = self.vqmodel.encode(pixel_values, image_sizes) ...

[View in documentation](modeling_emu3.py_docs.md)

### `image_tokens_str`

Occurrences: 2

Context: ..."<|visual token")])      @cached_property     def image_tokens_str(self):         return sorted([name for name, val ...

[View in documentation](modeling_emu3.py_docs.md)

### `img2bpe`

Occurrences: 4

Context: ..."<|visual token")])      @cached_property     def img2bpe(self):         return {int(token[-8:-2]): self.vo...

[View in documentation](modeling_emu3.py_docs.md)

### `img2bpe_mapping_tensor`

Occurrences: 2

Context: ...     return mapping      @cached_property     def img2bpe_mapping_tensor(self):         mapping = torch.zeros(max(self.img...

[View in documentation](modeling_emu3.py_docs.md)

### `img_batch`

Occurrences: 9

Context: ...    return mapping      def convert_img2bpe(self, img_batch: list[torch.Tensor]) -> torch.Tensor:         dev...

[View in documentation](modeling_emu3.py_docs.md)

### `img_tokens`

Occurrences: 6

Context: ... 1), dtype=torch.int) * self.eol_token_id         img_tokens = self.img2bpe_mapping_tensor[img_batch.to("cpu")...

[View in documentation](modeling_emu3.py_docs.md)

### `in_channel`

Occurrences: 6

Context: ....Module):     def __init__(         self,         in_channel: int,         out_channel: int,         kernel_si...

[View in documentation](modeling_emu3.py_docs.md)

### `in_channel_multiplier`

Occurrences: 4

Context: ...l_multiplier = config.channel_multiplier          in_channel_multiplier = (1,) + tuple(channel_multiplier)         self.i...

[View in documentation](modeling_emu3.py_docs.md)

### `in_channels`

Occurrences: 44

Context: ...ConvDownsample(nn.Module):     def __init__(self, in_channels):         super().__init__()         self.conv = ...

[View in documentation](modeling_emu3.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_emu3.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_emu3.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_emu3.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_emu3.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...          self.mlp = Emu3MLP(config)         self.input_layernorm = Emu3RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modeling_emu3.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...videovq"     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdpa = True     _supports...

[View in documentation](modeling_emu3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_emu3.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modeling_emu3.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_emu3.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ... True   class Emu3RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_emu3.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_emu3.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_emu3.py_docs.md)

### `is_image`

Occurrences: 6

Context: ...torch.Tensor, image_sizes: torch.Tensor):         is_image = pixel_values.ndim == 4         if is_image:    ...

[View in documentation](modeling_emu3.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_emu3.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_emu3.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...module, (nn.Conv2d, nn.Conv3d)):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_emu3.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modeling_emu3.py_docs.md)

### `kernel_size`

Occurrences: 21

Context: ...  self.conv = nn.Conv2d(in_channels, in_channels, kernel_size=3, stride=2, padding=0)      def forward(self, hi...

[View in documentation](modeling_emu3.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_emu3.py_docs.md)

### `language`

Occurrences: 3

Context: ...ss or implied. # See the License for the specific language governing permissions and # limitations under the...

[View in documentation](modeling_emu3.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_emu3.py_docs.md)

### `latent_channels`

Occurrences: 11

Context: ...     double_latent = config.double_latent         latent_channels = config.latent_channels         channel_multipli...

[View in documentation](modeling_emu3.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...er"""      def __init__(self, config: Emu3Config, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_emu3.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.tex...

[View in documentation](modeling_emu3.py_docs.md)

### `lm_head`

Occurrences: 11

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_emu3.py_docs.md)

### `logits_to_keep`

Occurrences: 8

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_emu3.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_emu3.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...AEConfig     base_model_prefix = "emuvideovq"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_emu3.py_docs.md)

### `makes`

Occurrences: 2

Context: ... seq_len, head_dim], then setting unsqueeze_dim=1 makes             cos[position_ids] and sin[position_id...

[View in documentation](modeling_emu3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_embeds)          # deco...

[View in documentation](modeling_emu3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_emu3.py_docs.md)

### `math`

Occurrences: 6

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from functoo...

[View in documentation](modeling_emu3.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=100, do_sample=False)         >>> processor.batch...

[View in documentation](modeling_emu3.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_emu3.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_emu3.py_docs.md)

### `middle_block`

Occurrences: 4

Context: ...n_block = Emu3VQVAEDownBlock(config)         self.middle_block = Emu3VQVAEMiddleBlock(config, block_in)         ...

[View in documentation](modeling_emu3.py_docs.md)

### `min_encoding_indices`

Occurrences: 4

Context: ...en_state_sum + embedding_sum - distances          min_encoding_indices = torch.argmin(distances, dim=1)         min_enco...

[View in documentation](modeling_emu3.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_emu3.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_emu3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_emu3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_emu3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_emu3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_emu3.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_emu3.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ...= self.vocabulary_mapping.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_emu3.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_emu3.py_docs.md)

### `nin_shortcut`

Occurrences: 4

Context: ...n_channels != self.out_channels:             self.nin_shortcut = nn.Conv3d(                 in_channels,        ...

[View in documentation](modeling_emu3.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    "Emu3VQVAEVectorQuantizer",     ]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_emu3.py_docs.md)

### `norm_args`

Occurrences: 3

Context: ...channels: Optional[torch.Tensor] = None):         norm_args = () if self.quant_channels is None else (quant_c...

[View in documentation](modeling_emu3.py_docs.md)

### `norm_layer`

Occurrences: 2

Context: ...t,     ):         super().__init__()         self.norm_layer = nn.GroupNorm(             num_channels=out_chan...

[View in documentation](modeling_emu3.py_docs.md)

### `norm_out`

Occurrences: 4

Context: ...3VQVAEMiddleBlock(config, block_in)          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=...

[View in documentation](modeling_emu3.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_emu3.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...      self.norm_layer = nn.GroupNorm(             num_channels=out_channels,             num_groups=32,         ...

[View in documentation](modeling_emu3.py_docs.md)

### `num_groups`

Occurrences: 7

Context: ...           num_channels=out_channels,             num_groups=32,             eps=1e-6,             affine=True...

[View in documentation](modeling_emu3.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_emu3.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Emu3RMSNorm(confi...

[View in documentation](modeling_emu3.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_emu3.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_emu3.py_docs.md)

### `num_of_tokens`

Occurrences: 1

Context: ...tokens (`torch.LongTensor` of shape `(batch_size, num_of_tokens)`):                 The tensors corresponding to ...

[View in documentation](modeling_emu3.py_docs.md)

### `num_res_blocks`

Occurrences: 10

Context: ...ons = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blocks         base_channels = c...

[View in documentation](modeling_emu3.py_docs.md)

### `num_resolutions`

Occurrences: 6

Context: ...config):         super().__init__()          self.num_resolutions = len(config.channel_multiplier)         self.num...

[View in documentation](modeling_emu3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_emu3.py_docs.md)

### `one_kernel`

Occurrences: 2

Context: ...     super().__init__()          padding_sizes = [one_kernel - one_stride for one_kernel, one_stride in zip(ke...

[View in documentation](modeling_emu3.py_docs.md)

### `one_stride`

Occurrences: 2

Context: ...__init__()          padding_sizes = [one_kernel - one_stride for one_kernel, one_stride in zip(kernel_size[1:]...

[View in documentation](modeling_emu3.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_emu3.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_emu3.py_docs.md)

### `out_channel`

Occurrences: 6

Context: ..._(         self,         in_channel: int,         out_channel: int,         kernel_size: tuple[int],         st...

[View in documentation](modeling_emu3.py_docs.md)

### `out_channels`

Occurrences: 43

Context: ...(         self,         in_channels: int,         out_channels: int,     ):         super().__init__()         s...

[View in documentation](modeling_emu3.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_emu3.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ... GenerationMixin):     base_model_prefix = ""     output_modalities = ["image", "text"]     _tied_weights_keys = {"lm...

[View in documentation](modeling_emu3.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...tride[1:])]         self.padding = ()         for pad_size in padding_sizes[::-1]:             self.padding ...

[View in documentation](modeling_emu3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_emu3.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_emu3.py_docs.md)

### `padding_sizes`

Occurrences: 2

Context: ...[int],     ):         super().__init__()          padding_sizes = [one_kernel - one_stride for one_kernel, one_st...

[View in documentation](modeling_emu3.py_docs.md)

### `past_key_values`

Occurrences: 34

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_emu3.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_emu3.py_docs.md)

### `pixel_values`

Occurrences: 28

Context: ...tack.append(time_res_conv)      def forward(self, pixel_values: torch.LongTensor):         temporal_dim = pixel_...

[View in documentation](modeling_emu3.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_emu3.py_docs.md)

### `position_ids`

Occurrences: 35

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_emu3.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_emu3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Emu3RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modeling_emu3.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...eval()  # Emu3's VQ model is frozen          self.post_init()      def encode(self, pixel_values: torch.Tenso...

[View in documentation](modeling_emu3.py_docs.md)

### `post_quant`

Occurrences: 4

Context: ...nels).permute(0, 4, 1, 2, 3).contiguous()         post_quant = self.post_quant_conv(quant)          quant = qu...

[View in documentation](modeling_emu3.py_docs.md)

### `post_quant_conv`

Occurrences: 2

Context: ...3, 1, 1), stride=(1, 1, 1)         )         self.post_quant_conv = Emu3VQVAEConv3d(             config.embed_dim, ...

[View in documentation](modeling_emu3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_emu3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_emu3.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_emu3.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_emu3.py_docs.md)

### `quant_channels`

Occurrences: 24

Context: ...      out_channels: Optional[int] = None,         quant_channels: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_emu3.py_docs.md)

### `quant_conv`

Occurrences: 2

Context: ...len(config.channel_multiplier) - 1)          self.quant_conv = Emu3VQVAEConv3d(             config.latent_chan...

[View in documentation](modeling_emu3.py_docs.md)

### `quant_states`

Occurrences: 23

Context: ...   def forward(self, hidden_states: torch.Tensor, quant_states: torch.Tensor):         quant_states = F.interpol...

[View in documentation](modeling_emu3.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_emu3.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Emu3Config, devi...

[View in documentation](modeling_emu3.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_emu3.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_emu3.py_docs.md)

### `requests`

Occurrences: 3

Context: ...ation         >>> import torch         >>> import requests         >>> from PIL import Image          >>> mo...

[View in documentation](modeling_emu3.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...r(text=["Can you write me a poem about winter."], return_tensors="pt").to(model.device)          >>> generated_ids...

[View in documentation](modeling_emu3.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...norm = Emu3RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Emu3RMSN...

[View in documentation](modeling_emu3.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_emu3.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_emu3.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_emu3.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_emu3.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Emu3RotaryEmbedding(config=config)         self...

[View in documentation](modeling_emu3.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...Emu3Config, Emu3TextConfig, Emu3VQVAEConfig   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_emu3.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...     hidden_states = F.interpolate(hidden_states, scale_factor=2.0, mode="nearest")         hidden_states = self...

[View in documentation](modeling_emu3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = Emu3Attention(config=config, layer_idx=layer_id...

[View in documentation](modeling_emu3.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_emu3.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_emu3.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_emu3.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...f.text_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.text_model = decoder...

[View in documentation](modeling_emu3.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...n self.text_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.text_model.set_input_e...

[View in documentation](modeling_emu3.py_docs.md)

### `single_image`

Occurrences: 2

Context: ... else codes          image_tokens = [             single_image[: int(size[0] / self.vision_spatial_factor), : in...

[View in documentation](modeling_emu3.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...        >>> processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         ```"""         outputs: BaseMode...

[View in documentation](modeling_emu3.py_docs.md)

### `slice_indices`

Occurrences: 4

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_emu3.py_docs.md)

### `spatial_scale_factor`

Occurrences: 3

Context: ...3, 1, 1), stride=(1, 1, 1)         )         self.spatial_scale_factor = 2 ** (len(config.channel_multiplier) - 1)      ...

[View in documentation](modeling_emu3.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_emu3.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...t_image_tokens(pixel_values, image_sizes)         split_sizes = [             (height // self.vqmodel.vision_sp...

[View in documentation](modeling_emu3.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = [         "Emu3Dec...

[View in documentation](modeling_emu3.py_docs.md)

### `temp_upsample_block_num`

Occurrences: 2

Context: ...elf.time_res_stack.append(time_res_conv)          temp_upsample_block_num = int(math.log2(config.temporal_downsample_factor...

[View in documentation](modeling_emu3.py_docs.md)

### `temporal_dim`

Occurrences: 2

Context: ...rd(self, pixel_values: torch.LongTensor):         temporal_dim = pixel_values.shape[1]         pixel_values = pi...

[View in documentation](modeling_emu3.py_docs.md)

### `temporal_down_blocks`

Occurrences: 2

Context: ...ride=1,             padding=1,         )          temporal_down_blocks = int(math.log2(config.temporal_downsample_factor...

[View in documentation](modeling_emu3.py_docs.md)

### `temporal_downsample_factor`

Occurrences: 4

Context: ...      temporal_down_blocks = int(math.log2(config.temporal_downsample_factor))         self.time_conv = nn.ModuleList()       ...

[View in documentation](modeling_emu3.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...lf.text_model = Emu3TextModel._from_config(config.text_config)         self.vqmodel = Emu3VQVAE(config.vq_confi...

[View in documentation](modeling_emu3.py_docs.md)

### `text_model`

Occurrences: 14

Context: ...nedModel):     _checkpoint_conversion_mapping = {"text_model.model": "text_model"}      def __init__(self, con...

[View in documentation](modeling_emu3.py_docs.md)

### `time_conv`

Occurrences: 6

Context: ...(config.temporal_downsample_factor))         self.time_conv = nn.ModuleList()         self.time_res_stack = n...

[View in documentation](modeling_emu3.py_docs.md)

### `time_res_conv`

Occurrences: 4

Context: ...or _ in range(config.num_res_blocks):             time_res_conv = Emu3VQVAETemporalResnetBlock(                 i...

[View in documentation](modeling_emu3.py_docs.md)

### `time_res_stack`

Occurrences: 6

Context: ...    self.time_conv = nn.ModuleList()         self.time_res_stack = nn.ModuleList()          for i in range(tempora...

[View in documentation](modeling_emu3.py_docs.md)

### `torch`

Occurrences: 161

Context: ...operty from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_emu3.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modeling_emu3.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modeling_emu3.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/emu3/modular_emu3.py. #               Do N...

[View in documentation](modeling_emu3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...llable from functools import cached_property from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_emu3.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_emu3.py_docs.md)

### `up_block`

Occurrences: 2

Context: ...k_in, quant_channels=quant_channels)         self.up_block = Emu3VQVAEUpBlock(config)          block_in = co...

[View in documentation](modeling_emu3.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_emu3.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_emu3.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_emu3.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_emu3.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_emu3.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_emu3.py_docs.md)

### `vision_spatial_factor`

Occurrences: 5

Context: ...e = Emu3VQVAEVectorQuantizer(config)         self.vision_spatial_factor = 2 ** (len(config.channel_multiplier) - 1)      ...

[View in documentation](modeling_emu3.py_docs.md)

### `vocab_map`

Occurrences: 8

Context: ...AN to BPE tokens.     """      def __init__(self, vocab_map):         self.vocab_map = vocab_map         self...

[View in documentation](modeling_emu3.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_emu3.py_docs.md)

### `vocabulary_map`

Occurrences: 1

Context: ...ulary_mapping = Emu3ImageVocabularyMapping(config.vocabulary_map)          # Initialize weights and apply final pr...

[View in documentation](modeling_emu3.py_docs.md)

### `vocabulary_mapping`

Occurrences: 7

Context: ...qmodel = Emu3VQVAE(config.vq_config)         self.vocabulary_mapping = Emu3ImageVocabularyMapping(config.vocabulary_ma...

[View in documentation](modeling_emu3.py_docs.md)

### `vq_config`

Occurrences: 1

Context: ...t_config)         self.vqmodel = Emu3VQVAE(config.vq_config)         self.vocabulary_mapping = Emu3ImageVocab...

[View in documentation](modeling_emu3.py_docs.md)

### `vqmodel`

Occurrences: 9

Context: ...del._from_config(config.text_config)         self.vqmodel = Emu3VQVAE(config.vq_config)         self.vocabu...

[View in documentation](modeling_emu3.py_docs.md)

