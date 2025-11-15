# Keywords: modeling_chameleon.py

**File**: `src/transformers/models/chameleon/modeling_chameleon.py`
**Keywords extracted**: 290

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_chameleon.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_chameleon.py_docs.md)

### `AutoEncoder`

Occurrences: 1

Context: ...d in     the VQ-VAE (Vector Quantized Variational AutoEncoder) paper. It quantizes continuous     input vectors...

[View in documentation](modeling_chameleon.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_chameleon.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_chameleon.py_docs.md)

### `Callable`

Occurrences: 3

Context: ... Chameleon model."""  from collections.abc import Callable from functools import cached_property from typing...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class ChameleonAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonConfig`

Occurrences: 8

Context: ...  logging, ) from .configuration_chameleon import ChameleonConfig, ChameleonVQVAEConfig   logger = logging.get_logg...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonDecoderLayer`

Occurrences: 3

Context: ...yer with Llama->Chameleon, LLAMA->CHAMELEON class ChameleonDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonForConditionalGeneration`

Occurrences: 4

Context: ...logits for next token prediction.     """ ) class ChameleonForConditionalGeneration(ChameleonPreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonImageVocabularyMapping`

Occurrences: 2

Context: ...n_state)         return last_hidden_state   class ChameleonImageVocabularyMapping:     """     A class for mapping discrete image t...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonLayerNorm`

Occurrences: 3

Context: ...self.up_proj(x))         return down_proj   class ChameleonLayerNorm(nn.LayerNorm):     """     LayerNorm but computes...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonMLP`

Occurrences: 3

Context: ...deling_llama.LlamaMLP with Llama->Chameleon class ChameleonMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonModel`

Occurrences: 3

Context: ... quant, emb_loss, indices   @auto_docstring class ChameleonModel(ChameleonPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonPreTrainedModel`

Occurrences: 5

Context: ...urn img_tokens.to(device)   @auto_docstring class ChameleonPreTrainedModel(PreTrainedModel):     config: ChameleonConfig    ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import ChameleonProcessor, ChameleonForConditionalGeneration         >>> im...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonRMSNorm`

Occurrences: 7

Context: ...ng_llama.LlamaRMSNorm with Llama->Chameleon class ChameleonRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonRotaryEmbedding`

Occurrences: 2

Context: ....LlamaRotaryEmbedding with Llama->Chameleon class ChameleonRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonSwinDecoderLayer`

Occurrences: 3

Context: ...lf_attn_weights,)          return outputs   class ChameleonSwinDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonVQVAE`

Occurrences: 3

Context: ...uggingface.co/papers/2203.13131).     """ ) class ChameleonVQVAE(ChameleonPreTrainedModel):     config: ChameleonV...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonVQVAEEncoder`

Occurrences: 2

Context: ...ut)         return residual + attn_output   class ChameleonVQVAEEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonVQVAEEncoderAttnBlock`

Occurrences: 4

Context: ...          return residual + hidden_states   class ChameleonVQVAEEncoderAttnBlock(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonVQVAEEncoderConvDownsample`

Occurrences: 2

Context: ...n_state_quant, loss, min_encoding_indices   class ChameleonVQVAEEncoderConvDownsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonVQVAEEncoderResnetBlock`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class ChameleonVQVAEEncoderResnetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ChameleonVQVAEVectorQuantizer`

Occurrences: 3

Context: ...lf_attn_weights,)          return outputs   class ChameleonVQVAEVectorQuantizer(nn.Module):     """     A module for vector quant...

[View in documentation](modeling_chameleon.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_chameleon.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_chameleon.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_chameleon.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_chameleon.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_chameleon.py_docs.md)

### `GroupNorm`

Occurrences: 4

Context: ...ut = conv_shortcut          self.norm1 = torch.nn.GroupNorm(num_groups=32, num_channels=in_channels, eps=1e-6...

[View in documentation](modeling_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_chameleon.py_docs.md)

### `Image`

Occurrences: 4

Context: ...:             raise ValueError(                 f"Image features and image tokens do not match: tokens: {...

[View in documentation](modeling_chameleon.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...   return down_proj   class ChameleonLayerNorm(nn.LayerNorm):     """     LayerNorm but computes stats only o...

[View in documentation](modeling_chameleon.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaDecoderLayer with Llama->Chameleon, LLAMA->CHAMELEON class Cha...

[View in documentation](modeling_chameleon.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Chameleon class ChameleonRotaryEmbedd...

[View in documentation](modeling_chameleon.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_chameleon.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...er = in_channel_multiplier         self.down = nn.ModuleList()         for i_level in range(self.num_resolutio...

[View in documentation](modeling_chameleon.py_docs.md)

### `Optional`

Occurrences: 51

Context: ...nctools import cached_property from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_chameleon.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_chameleon.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_chameleon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Chameleon model."""  from collections.abc import ...

[View in documentation](modeling_chameleon.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_chameleon.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modeling_chameleon.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modeling_chameleon.py_docs.md)

### `VQGAN`

Occurrences: 3

Context: ...   A class for mapping discrete image tokens from VQGAN to BPE tokens.     """      def __init__(self, vo...

[View in documentation](modeling_chameleon.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...num_heads) != self.hidden_size:             raise ValueError(                 f"hidden_size must be divisible ...

[View in documentation](modeling_chameleon.py_docs.md)

### `__init__`

Occurrences: 31

Context: ...meleon class ChameleonRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_chameleon.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      # Ignore copy   ...

[View in documentation](modeling_chameleon.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_chameleon.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_chameleon.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_chameleon.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...size, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modeling_chameleon.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_chameleon.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_chameleon.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_chameleon.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_chameleon.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_chameleon.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_chameleon.py_docs.md)

### `attn_resolutions`

Occurrences: 2

Context: ...t                 if (                     config.attn_resolutions is not None                     and curr_res in c...

[View in documentation](modeling_chameleon.py_docs.md)

### `attn_type`

Occurrences: 2

Context: ...g.attn_resolutions                     and config.attn_type == "vanilla"                 ):                  ...

[View in documentation](modeling_chameleon.py_docs.md)

### `attn_weights`

Occurrences: 19

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_chameleon.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from .confi...

[View in documentation](modeling_chameleon.py_docs.md)

### `base_channels`

Occurrences: 5

Context: ...lf.num_res_blocks = config.num_res_blocks         base_channels = config.base_channels         resolution = confi...

[View in documentation](modeling_chameleon.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: ChameleonConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_chameleon.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...okens=100, do_sample=False)         >>> processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_chameleon.py_docs.md)

### `block_in`

Occurrences: 12

Context: ...()             attn = nn.ModuleList()             block_in = base_channels * in_channel_multiplier[i_level] ...

[View in documentation](modeling_chameleon.py_docs.md)

### `block_out`

Occurrences: 3

Context: ...nels * in_channel_multiplier[i_level]             block_out = base_channels * channel_multiplier[i_level]    ...

[View in documentation](modeling_chameleon.py_docs.md)

### `bpe2img`

Occurrences: 4

Context: ...rtswith("IMGIMG")])      @cached_property     def bpe2img(self):         img_tkn_chr_mapping = {chr(ord("A"...

[View in documentation](modeling_chameleon.py_docs.md)

### `bpe2img_search_tensors`

Occurrences: 1

Context: ...lf.bpe2img.items()}      @cached_property     def bpe2img_search_tensors(self):         return torch.tensor(sorted(self.bp...

[View in documentation](modeling_chameleon.py_docs.md)

### `bpe_toks`

Occurrences: 4

Context: ..._toks = self.vqmodel.encode(pixel_values)         bpe_toks = self.vocabulary_mapping.convert_img2bpe(image_t...

[View in documentation](modeling_chameleon.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...ition_ids needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_chameleon.py_docs.md)

### `cache_position`

Occurrences: 26

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_chameleon.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_chameleon.py_docs.md)

### `cached_property`

Occurrences: 7

Context: ...ections.abc import Callable from functools import cached_property from typing import Optional, Union  import torch ...

[View in documentation](modeling_chameleon.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...(     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from .configuration_chameleon imp...

[View in documentation](modeling_chameleon.py_docs.md)

### `causal_mask`

Occurrences: 5

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_chameleon.py_docs.md)

### `channel_multiplier`

Occurrences: 5

Context: ...it__()          self.num_resolutions = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blo...

[View in documentation](modeling_chameleon.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...the License. """PyTorch Chameleon model."""  from collections.abc import Callable from functools import cached_prop...

[View in documentation](modeling_chameleon.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_chameleon.py_docs.md)

### `configuration_chameleon`

Occurrences: 1

Context: ...tring,     can_return_tuple,     logging, ) from .configuration_chameleon import ChameleonConfig, ChameleonVQVAEConfig   lo...

[View in documentation](modeling_chameleon.py_docs.md)

### `conv_in`

Occurrences: 2

Context: ...tiplier = config.channel_multiplier          self.conv_in = torch.nn.Conv2d(in_channels, base_channels, ker...

[View in documentation](modeling_chameleon.py_docs.md)

### `conv_out`

Occurrences: 2

Context: ...els=block_in, eps=1e-6, affine=True)         self.conv_out = torch.nn.Conv2d(             block_in,         ...

[View in documentation](modeling_chameleon.py_docs.md)

### `conv_shortcut`

Occurrences: 4

Context: ...  in_channels,         out_channels=None,         conv_shortcut=False,     ):         super().__init__()         ...

[View in documentation](modeling_chameleon.py_docs.md)

### `convert_img2bpe`

Occurrences: 2

Context: ...   mapping[k] = v         return mapping      def convert_img2bpe(self, img_batch: torch.Tensor) -> torch.Tensor:  ...

[View in documentation](modeling_chameleon.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_chameleon.py_docs.md)

### `curr_res`

Occurrences: 4

Context: ...els, kernel_size=3, stride=1, padding=1)          curr_res = resolution         in_channel_multiplier = (1,)...

[View in documentation](modeling_chameleon.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s_attention_backend = True   @auto_docstring(     custom_intro="""     The VQ-VAE model used in Chameleon for en...

[View in documentation](modeling_chameleon.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_chameleon.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_chameleon.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_chameleon.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...eVocabularyMapping(config.vocabulary_map)         decoder_layer = ChameleonDecoderLayer if not self.config.swin_n...

[View in documentation](modeling_chameleon.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_chameleon.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds = model.generate(**inputs, max_new_tokens=100, do_sample=False)         >>> processor.batch_decode(generat...

[View in documentation](modeling_chameleon.py_docs.md)

### `double_latent`

Occurrences: 3

Context: ...         in_channels = config.in_channels         double_latent = config.double_latent         latent_channels = ...

[View in documentation](modeling_chameleon.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_chameleon.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_chameleon.py_docs.md)

### `each`

Occurrences: 5

Context: ...because Chameleon applies gamma and beta     from each shard separately to each head, instead of reducin...

[View in documentation](modeling_chameleon.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_chameleon.py_docs.md)

### `emb_loss`

Occurrences: 2

Context: ...s = self.quant_conv(hidden_states)         quant, emb_loss, indices = self.quantize(hidden_states)         r...

[View in documentation](modeling_chameleon.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_chameleon.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_chameleon.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...m_embeddings = config.num_embeddings         self.embedding_dim = config.embed_dim         self.beta = getattr(co...

[View in documentation](modeling_chameleon.py_docs.md)

### `encode`

Occurrences: 2

Context: ...eval()  # Chameleon's VQ model is frozen      def encode(self, pixel_values: torch.LongTensor):         hi...

[View in documentation](modeling_chameleon.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_chameleon.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_chameleon.py_docs.md)

### `forward`

Occurrences: 16

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_chameleon.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...    >>> model = ChameleonForConditionalGeneration.from_pretrained("facebook/chameleon-7b", dtype=torch.bfloat16)   ...

[View in documentation](modeling_chameleon.py_docs.md)

### `functools`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from functools import cached_property from typing import Optiona...

[View in documentation](modeling_chameleon.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_chameleon.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...t").to(model.device, torch.bfloat16)          >>> generated_ids = model.generate(**inputs, max_new_tokens=100, do...

[View in documentation](modeling_chameleon.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...(batch_size, -1)         return bpe_toks      def get_image_features(self, pixel_values: torch.FloatTensor):         "...

[View in documentation](modeling_chameleon.py_docs.md)

### `get_image_tokens`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_image_tokens(self, pixel_values: torch.FloatTensor):         "...

[View in documentation](modeling_chameleon.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...ns(pixel_values)         vision_embeddings = self.get_input_embeddings()(image_tokens)         return vision_embeddings ...

[View in documentation](modeling_chameleon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onConfig, ChameleonVQVAEConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.lla...

[View in documentation](modeling_chameleon.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...tokens)         return vision_embeddings      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_chameleon.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_chameleon.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...meleonRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_chameleon.py_docs.md)

### `head_dim`

Occurrences: 22

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_chameleon.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      # Ignore copy     def forward(self, x):    ...

[View in documentation](modeling_chameleon.py_docs.md)

### `hidden_size`

Occurrences: 34

Context: ...ameleonRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         ChameleonRMSNorm ...

[View in documentation](modeling_chameleon.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...dings, self.embedding_dim)      def forward(self, hidden_state: torch.Tensor):         hidden_state = hidden_sta...

[View in documentation](modeling_chameleon.py_docs.md)

### `hidden_state_flattened`

Occurrences: 3

Context: ...en_state.permute(0, 2, 3, 1).contiguous()         hidden_state_flattened = hidden_state.view(-1, self.embedding_dim)      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `hidden_state_quant`

Occurrences: 8

Context: ..._indices = torch.argmin(distances, dim=1)         hidden_state_quant = self.embedding(min_encoding_indices).view(hidde...

[View in documentation](modeling_chameleon.py_docs.md)

### `hidden_states`

Occurrences: 116

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `i_block`

Occurrences: 4

Context: ...els * channel_multiplier[i_level]             for i_block in range(self.num_res_blocks):                 bl...

[View in documentation](modeling_chameleon.py_docs.md)

### `i_level`

Occurrences: 10

Context: ...r         self.down = nn.ModuleList()         for i_level in range(self.num_resolutions):             block...

[View in documentation](modeling_chameleon.py_docs.md)

### `image_embeds`

Occurrences: 3

Context: ...         if pixel_values is not None:             image_embeds = self.get_image_features(pixel_values)          ...

[View in documentation](modeling_chameleon.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...rch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTensor     ):         """         Obt...

[View in documentation](modeling_chameleon.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)):                 The tensors corres...

[View in documentation](modeling_chameleon.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...:         self.vocab_map = vocab_map         self.image_token_id = vocab_map.get("<image>")      @cached_property ...

[View in documentation](modeling_chameleon.py_docs.md)

### `image_tokens`

Occurrences: 7

Context: ....vocab_map.items()}      @cached_property     def image_tokens(self):         return sorted([val for name, val i...

[View in documentation](modeling_chameleon.py_docs.md)

### `image_toks`

Occurrences: 2

Context: ... batch_size = pixel_values.shape[0]         _, _, image_toks = self.vqmodel.encode(pixel_values)         bpe_t...

[View in documentation](modeling_chameleon.py_docs.md)

### `img2bpe`

Occurrences: 3

Context: ... self.image_tokens}      @cached_property     def img2bpe(self):         return {v: k for k, v in self.bpe2...

[View in documentation](modeling_chameleon.py_docs.md)

### `img2bpe_mapping_tensor`

Occurrences: 2

Context: ....bpe2img.values()))      @cached_property     def img2bpe_mapping_tensor(self):         mapping = torch.zeros(max(self.img...

[View in documentation](modeling_chameleon.py_docs.md)

### `img_batch`

Occurrences: 3

Context: ...    return mapping      def convert_img2bpe(self, img_batch: torch.Tensor) -> torch.Tensor:         device = ...

[View in documentation](modeling_chameleon.py_docs.md)

### `img_tkn_chr_mapping`

Occurrences: 2

Context: ...  @cached_property     def bpe2img(self):         img_tkn_chr_mapping = {chr(ord("A") + i): str(i) for i in range(10)} ...

[View in documentation](modeling_chameleon.py_docs.md)

### `img_tokens`

Occurrences: 2

Context: ...Tensor:         device = img_batch.device         img_tokens = self.img2bpe_mapping_tensor[img_batch.to("cpu")...

[View in documentation](modeling_chameleon.py_docs.md)

### `in_channel_multiplier`

Occurrences: 4

Context: ...padding=1)          curr_res = resolution         in_channel_multiplier = (1,) + tuple(channel_multiplier)         self.i...

[View in documentation](modeling_chameleon.py_docs.md)

### `in_channels`

Occurrences: 31

Context: ...ConvDownsample(nn.Module):     def __init__(self, in_channels):         super().__init__()         self.conv = ...

[View in documentation](modeling_chameleon.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_chameleon.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_chameleon.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...ings      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_chameleon.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...     self.mlp = ChameleonMLP(config)         self.input_layernorm = ChameleonRMSNorm(config.hidden_size, eps=config...

[View in documentation](modeling_chameleon.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ameleonConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_chameleon.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_chameleon.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_chameleon.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...on class ChameleonRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_chameleon.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_chameleon.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...gs = config.max_position_embeddings          self.is_causal = True         self.model_parallel_size = config....

[View in documentation](modeling_chameleon.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...che and past_key_values is None and not torch.jit.is_tracing():             past_key_values = DynamicCache(con...

[View in documentation](modeling_chameleon.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_chameleon.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...orm((self.num_heads, self.head_dim))         self.k_norm = ChameleonLayerNorm((self.num_key_value_heads, s...

[View in documentation](modeling_chameleon.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_chameleon.py_docs.md)

### `kernel_size`

Occurrences: 11

Context: ...  self.conv = nn.Conv2d(in_channels, in_channels, kernel_size=3, stride=2, padding=0)      def forward(self, hi...

[View in documentation](modeling_chameleon.py_docs.md)

### `key_sequence_length`

Occurrences: 2

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_chameleon.py_docs.md)

### `key_states`

Occurrences: 19

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_chameleon.py_docs.md)

### `last_hidden_state`

Occurrences: 15

Context: ...ple(hidden_states[-1]))          # middle         last_hidden_state = hidden_states[-1]         last_hidden_state = s...

[View in documentation](modeling_chameleon.py_docs.md)

### `latent_channels`

Occurrences: 6

Context: ...     double_latent = config.double_latent         latent_channels = config.latent_channels         channel_multipli...

[View in documentation](modeling_chameleon.py_docs.md)

### `layer_idx`

Occurrences: 15

Context: ...      def __init__(self, config: ChameleonConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_chameleon.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...d(self, hidden_states):         hidden_states = F.layer_norm(hidden_states, self.normalized_shape, None, None,...

[View in documentation](modeling_chameleon.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_chameleon.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_chameleon.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_chameleon.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_chameleon.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_chameleon.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_embeds)          # torc...

[View in documentation](modeling_chameleon.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_chameleon.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=100, do_sample=False)         >>> processor.batch...

[View in documentation](modeling_chameleon.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_chameleon.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_chameleon.py_docs.md)

### `min_encoding_indices`

Occurrences: 3

Context: ...edding.weight.transpose(0, 1))         )          min_encoding_indices = torch.argmin(distances, dim=1)         hidden_s...

[View in documentation](modeling_chameleon.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_chameleon.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_chameleon.py_docs.md)

### `model_parallel_size`

Occurrences: 2

Context: ...dings          self.is_causal = True         self.model_parallel_size = config.model_parallel_size         self.scaling...

[View in documentation](modeling_chameleon.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_chameleon.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_chameleon.py_docs.md)

### `modeling_llama`

Occurrences: 8

Context: ...name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Chameleon class Chameleo...

[View in documentation](modeling_chameleon.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_chameleon.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_chameleon.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_chameleon.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_chameleon.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ...= self.vocabulary_mapping.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_chameleon.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_chameleon.py_docs.md)

### `nin_shortcut`

Occurrences: 2

Context: ...padding=1)             else:                 self.nin_shortcut = torch.nn.Conv2d(in_channels, out_channels, kern...

[View in documentation](modeling_chameleon.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_chameleon.py_docs.md)

### `norm_out`

Occurrences: 2

Context: ...   out_channels=block_in,         )          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=...

[View in documentation](modeling_chameleon.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ...init__(hidden_size, *args, **kwargs)         self.normalized_shape = (hidden_size[-1],)      def forward(self, hidde...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...   self.norm1 = torch.nn.GroupNorm(num_groups=32, num_channels=in_channels, eps=1e-6, affine=True)         self....

[View in documentation](modeling_chameleon.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ... config):         super().__init__()         self.num_embeddings = config.num_embeddings         self.embedding_di...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_groups`

Occurrences: 4

Context: ...shortcut          self.norm1 = torch.nn.GroupNorm(num_groups=32, num_channels=in_channels, eps=1e-6, affine=Tr...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = ChameleonRMSNorm(...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_key_value_heads`

Occurrences: 13

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_res_blocks`

Occurrences: 4

Context: ...ons = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blocks         base_channels = c...

[View in documentation](modeling_chameleon.py_docs.md)

### `num_resolutions`

Occurrences: 5

Context: ...config):         super().__init__()          self.num_resolutions = len(config.channel_multiplier)         self.num...

[View in documentation](modeling_chameleon.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.o_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_chameleon.py_docs.md)

### `old_name`

Occurrences: 2

Context: ...i): str(i) for i in range(10)}          def remap(old_name: str) -> str:             return "".join(img_tkn_...

[View in documentation](modeling_chameleon.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_chameleon.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_chameleon.py_docs.md)

### `out_channels`

Occurrences: 15

Context: ...elf,         config,         in_channels,         out_channels=None,         conv_shortcut=False,     ):        ...

[View in documentation](modeling_chameleon.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_chameleon.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_chameleon.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_chameleon.py_docs.md)

### `past_key_values`

Occurrences: 36

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_chameleon.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_chameleon.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...      padding=1,         )      def forward(self, pixel_values: torch.LongTensor):         # downsampling       ...

[View in documentation](modeling_chameleon.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_chameleon.py_docs.md)

### `position_ids`

Occurrences: 35

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_chameleon.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_chameleon.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = ChameleonRMSNorm(config.hidden_size, eps=config...

[View in documentation](modeling_chameleon.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_image_tokens(self, pixel_values: t...

[View in documentation](modeling_chameleon.py_docs.md)

### `post_quant_conv`

Occurrences: 1

Context: ...atent_channels, config.embed_dim, 1)         self.post_quant_conv = torch.nn.Conv2d(config.embed_dim, config.latent...

[View in documentation](modeling_chameleon.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         pixel_v...

[View in documentation](modeling_chameleon.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modeling_chameleon.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ... kernel_size=1, stride=1, padding=0)         self.proj_out = torch.nn.Conv2d(in_channels, in_channels, kerne...

[View in documentation](modeling_chameleon.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_chameleon.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_chameleon.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...en_size, bias=config.attention_bias)         self.q_norm = ChameleonLayerNorm((self.num_heads, self.head_d...

[View in documentation](modeling_chameleon.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...: {self.num_heads})."             )          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_chameleon.py_docs.md)

### `quant_conv`

Occurrences: 2

Context: ...hameleonVQVAEVectorQuantizer(config)         self.quant_conv = torch.nn.Conv2d(config.latent_channels, config....

[View in documentation](modeling_chameleon.py_docs.md)

### `query_sequence_length`

Occurrences: 2

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_chameleon.py_docs.md)

### `query_states`

Occurrences: 15

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_chameleon.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: ChameleonConfig,...

[View in documentation](modeling_chameleon.py_docs.md)

### `remap`

Occurrences: 2

Context: ...A") + i): str(i) for i in range(10)}          def remap(old_name: str) -> str:             return "".join...

[View in documentation](modeling_chameleon.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_chameleon.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_chameleon.py_docs.md)

### `requests`

Occurrences: 3

Context: ...ation         >>> import torch         >>> import requests         >>> from PIL import Image          >>> mo...

[View in documentation](modeling_chameleon.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_chameleon.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...= processor(images=[image, image_2], text=prompt, return_tensors="pt").to(model.device, torch.bfloat16)          >...

[View in documentation](modeling_chameleon.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...= ChameleonRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Chameleo...

[View in documentation](modeling_chameleon.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_chameleon.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_chameleon.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_chameleon.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_chameleon.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...VQVAE._from_config(config.vq_config)         self.rotary_emb = ChameleonRotaryEmbedding(config=config)        ...

[View in documentation](modeling_chameleon.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_chameleon.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = ChameleonAttention(config=config, layer_idx=lay...

[View in documentation](modeling_chameleon.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_chameleon.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_chameleon.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...             attention mask of size `(batch_size, sequence_length)` if flash attention is used or `(batch_size, 1, ...

[View in documentation](modeling_chameleon.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        >>> processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         ```"""         output_attentions...

[View in documentation](modeling_chameleon.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_chameleon.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_chameleon.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["ChameleonDecoder...

[View in documentation](modeling_chameleon.py_docs.md)

### `swin_norm`

Occurrences: 1

Context: ..._layer = ChameleonDecoderLayer if not self.config.swin_norm else ChameleonSwinDecoderLayer         self.layer...

[View in documentation](modeling_chameleon.py_docs.md)

### `torch`

Occurrences: 134

Context: ...operty from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_chameleon.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ...activations im...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Lla...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaDecoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # copied from transformers.models.llama.modeling_llama.LlamaDecoderLayer with Llama->Chameleon, LLAMA->CHAMELEON class Cha...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaMLP`

Occurrences: 1

Context: ... sin)     return q_embed, k_embed   # Copied from transformers.models.llama.modeling_llama.LlamaMLP with Llama->Chameleon class ChameleonMLP(nn.Modul...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRMSNorm`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Chameleon class ChameleonRMSNorm(nn.M...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...e)}, eps={self.variance_epsilon}"   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Chameleon class ChameleonRotaryEmbedd...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.eager_attention_forward`

Occurrences: 1

Context: ...ue_heads * n_rep, slen, head_dim)   # Copied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...bias         return hidden_states   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_chameleon.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_chameleon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...llable from functools import cached_property from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_chameleon.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_chameleon.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_chameleon.py_docs.md)

### `use_cache`

Occurrences: 27

Context: ...         output_attentions: bool = False,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_chameleon.py_docs.md)

### `use_conv_shortcut`

Occurrences: 3

Context: ...t_channels is None else out_channels         self.use_conv_shortcut = conv_shortcut          self.norm1 = torch.nn.Gr...

[View in documentation](modeling_chameleon.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.gradient_checkpointing and self....

[View in documentation](modeling_chameleon.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_chameleon.py_docs.md)

### `val2name`

Occurrences: 2

Context: ..._map.get("<image>")      @cached_property     def val2name(self):         return {v: k for k, v in self.voca...

[View in documentation](modeling_chameleon.py_docs.md)

### `value_states`

Occurrences: 12

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_chameleon.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_chameleon.py_docs.md)

### `vision_embeddings`

Occurrences: 2

Context: ...ens = self.get_image_tokens(pixel_values)         vision_embeddings = self.get_input_embeddings()(image_tokens)      ...

[View in documentation](modeling_chameleon.py_docs.md)

### `vocab_map`

Occurrences: 6

Context: ...AN to BPE tokens.     """      def __init__(self, vocab_map):         self.vocab_map = vocab_map         self...

[View in documentation](modeling_chameleon.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_chameleon.py_docs.md)

### `vocabulary_map`

Occurrences: 1

Context: ..._mapping = ChameleonImageVocabularyMapping(config.vocabulary_map)         decoder_layer = ChameleonDecoderLayer if...

[View in documentation](modeling_chameleon.py_docs.md)

### `vocabulary_mapping`

Occurrences: 5

Context: ...onfig.hidden_size, self.padding_idx)         self.vocabulary_mapping = ChameleonImageVocabularyMapping(config.vocabula...

[View in documentation](modeling_chameleon.py_docs.md)

### `vq_config`

Occurrences: 1

Context: ...self.vqmodel = ChameleonVQVAE._from_config(config.vq_config)         self.rotary_emb = ChameleonRotaryEmbeddi...

[View in documentation](modeling_chameleon.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_chameleon.py_docs.md)

