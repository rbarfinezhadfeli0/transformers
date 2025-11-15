# Keywords: modeling_janus.py

**File**: `src/transformers/models/janus/modeling_janus.py`
**Keywords extracted**: 313

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_janus.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ooling, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_janus.py_docs.md)

### `AutoEncoder`

Occurrences: 1

Context: ...d in     the VQ-VAE (Vector Quantized Variational AutoEncoder) paper. It quantizes continuous     input vectors...

[View in documentation](modeling_janus.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_janus import JanusConfig, Jan...

[View in documentation](modeling_janus.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ModelOutput from ......

[View in documentation](modeling_janus.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ModelOutput from ...modeling_utils import ALL_AT...

[View in documentation](modeling_janus.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import ClassifierFreeGuidanceL...

[View in documentation](modeling_janus.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...License.  import copy from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_janus.py_docs.md)

### `ClassifierFreeGuidanceLogitsProcessor`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import ClassifierFreeGuidanceLogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessor...

[View in documentation](modeling_janus.py_docs.md)

### `FloatTensor`

Occurrences: 37

Context: ...utput):     r"""     decoded_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size,...

[View in documentation](modeling_janus.py_docs.md)

### `GenerateDecoderOnlyOutput`

Occurrences: 2

Context: ...gitsProcessorList from ...generation.utils import GenerateDecoderOnlyOutput from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_janus.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ion import ClassifierFreeGuidanceLogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessorList from ...gene...

[View in documentation](modeling_janus.py_docs.md)

### `GenerationMode`

Occurrences: 3

Context: ...fierFreeGuidanceLogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessorList from ...generation.utils imp...

[View in documentation](modeling_janus.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...eDecoderOnlyOutput from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_janus.py_docs.md)

### `GroupNorm`

Occurrences: 5

Context: ...ut = conv_shortcut          self.norm1 = torch.nn.GroupNorm(num_groups=32, num_channels=in_channels, eps=1e-6...

[View in documentation](modeling_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_janus.py_docs.md)

### `JanusAttention`

Occurrences: 3

Context: ...elOutput(last_hidden_state=hidden_states)   class JanusAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_janus.py_docs.md)

### `JanusBaseModelOutputWithPast`

Occurrences: 2

Context: ...to speed up sequential decoding).     """ ) class JanusBaseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_janus.py_docs.md)

### `JanusCausalLMOutputWithPast`

Occurrences: 2

Context: ...odel (or autoregressive) outputs.     """ ) class JanusCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_janus.py_docs.md)

### `JanusConfig`

Occurrences: 5

Context: ...import AutoModel from .configuration_janus import JanusConfig, JanusVisionConfig, JanusVQVAEConfig   logger = l...

[View in documentation](modeling_janus.py_docs.md)

### `JanusEncoderLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JanusEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_janus.py_docs.md)

### `JanusForConditionalGeneration`

Occurrences: 2

Context: ...l_values is not None else None,         )   class JanusForConditionalGeneration(JanusPreTrainedModel, GenerationMixin):     _tied...

[View in documentation](modeling_janus.py_docs.md)

### `JanusMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class JanusMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusModel`

Occurrences: 3

Context: ...ma language model and a VQ model.     """ ) class JanusModel(JanusPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_janus.py_docs.md)

### `JanusPreTrainedModel`

Occurrences: 6

Context: ...ging.get_logger(__name__)   @auto_docstring class JanusPreTrainedModel(PreTrainedModel):     config: JanusConfig     bas...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAE`

Occurrences: 3

Context: ...uggingface.co/papers/2203.13131).     """ ) class JanusVQVAE(JanusPreTrainedModel):     config: JanusVQVAEConf...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEAlignerMLP`

Occurrences: 2

Context: ...put(decoded_pixel_values, embedding_loss)   class JanusVQVAEAlignerMLP(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEAttnBlock`

Occurrences: 5

Context: ...          return residual + hidden_states   class JanusVQVAEAttnBlock(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEConvDownsample`

Occurrences: 2

Context: ...ut)         return residual + attn_output   class JanusVQVAEConvDownsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEConvUpsample`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JanusVQVAEConvUpsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEDecoder`

Occurrences: 2

Context: ...n_state)         return last_hidden_state   class JanusVQVAEDecoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JanusVQVAEEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JanusVQVAEHead(nn.Module):     """Head used for sampling tokens ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEMidBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class JanusVQVAEMidBlock(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEOutput`

Occurrences: 2

Context: ... Janus VQ-VAE mode model outputs.     """ ) class JanusVQVAEOutput(ModelOutput):     r"""     decoded_pixel_values (...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEResnetBlock`

Occurrences: 6

Context: ...uous()          return hidden_state_quant   class JanusVQVAEResnetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVQVAEVectorQuantizer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class JanusVQVAEVectorQuantizer(nn.Module):     """     A module for vector quant...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionAlignerMLP`

Occurrences: 2

Context: ...ngs(self):         return self.embeddings   class JanusVisionAlignerMLP(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class JanusVisionAttention(nn.Module):     """Attention Class for Janus Visi...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionConfig`

Occurrences: 10

Context: ...del from .configuration_janus import JanusConfig, JanusVisionConfig, JanusVQVAEConfig   logger = logging.get_logger(_...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class JanusVisionEmbeddings(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionEncoder`

Occurrences: 2

Context: ...dden_states          return hidden_states   class JanusVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionEncoderLayer`

Occurrences: 4

Context: ...ue     _no_split_modules = ["LlamaDecoderLayer", "JanusVisionEncoderLayer"]     _skip_keys_device_placement = ["past_key_va...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionMLP`

Occurrences: 2

Context: ...tput)         return output, attn_weights   class JanusVisionMLP(nn.Module):     def __init__(self, config: JanusV...

[View in documentation](modeling_janus.py_docs.md)

### `JanusVisionModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class JanusVisionModel(JanusPreTrainedModel):     main_input_name = "pix...

[View in documentation](modeling_janus.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ... > 0 else nn.Identity()          self.q_norm = nn.LayerNorm(self.embed_dim) if qk_norm else nn.Identity()    ...

[View in documentation](modeling_janus.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["LlamaDecoderLayer", "JanusVisionEncoderLayer"]     _skip_keys_devic...

[View in documentation](modeling_janus.py_docs.md)

### `LogitsProcessorList`

Occurrences: 3

Context: ...LogitsProcessor, GenerationMixin, GenerationMode, LogitsProcessorList from ...generation.utils import GenerateDecoderOn...

[View in documentation](modeling_janus.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ... def get_codebook_entry(self, image_tokens: torch.LongTensor) -> torch.FloatTensor:         batch_size = image...

[View in documentation](modeling_janus.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_janus.py_docs.md)

### `ModuleList`

Occurrences: 9

Context: ...    self.config = config         self.layers = nn.ModuleList([JanusVisionEncoderLayer(config) for _ in range(c...

[View in documentation](modeling_janus.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_janus.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_janus.py_docs.md)

### `SiglipModel`

Occurrences: 1

Context: ...This is necessary for backward compatibility, see SiglipModel initialization         self.vision_model = JanusV...

[View in documentation](modeling_janus.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_janus.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging, torch...

[View in documentation](modeling_janus.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_janus.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_janus.py_docs.md)

### `__init__`

Occurrences: 46

Context: ...  class JanusVisionEmbeddings(nn.Module):     def __init__(self, config: JanusVisionConfig):         super()...

[View in documentation](modeling_janus.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_janus.py_docs.md)

### `activation_fn`

Occurrences: 10

Context: ...nfig.hidden_size * config.mlp_ratio)         self.activation_fn = ACT2FN[config.hidden_act]  # Gelu act         s...

[View in documentation](modeling_janus.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_janus.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ..._dim, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_janus.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...    self.scale = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         proj_dropout =...

[View in documentation](modeling_janus.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_janus.py_docs.md)

### `attention_mask`

Occurrences: 35

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_janus.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_janus.py_docs.md)

### `attn_weights`

Occurrences: 21

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_janus.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from ...uti...

[View in documentation](modeling_janus.py_docs.md)

### `base_channels`

Occurrences: 9

Context: ...lf.num_res_blocks = config.num_res_blocks         base_channels = config.base_channels         in_channels = conf...

[View in documentation](modeling_janus.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: JanusConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_janus.py_docs.md)

### `batch_size`

Occurrences: 33

Context: ...oded_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):        ...

[View in documentation](modeling_janus.py_docs.md)

### `block_in`

Occurrences: 19

Context: ...()             attn = nn.ModuleList()             block_in = base_channels * in_channel_multiplier[i_level] ...

[View in documentation](modeling_janus.py_docs.md)

### `block_out`

Occurrences: 6

Context: ...nels * in_channel_multiplier[i_level]             block_out = base_channels * channel_multiplier[i_level]    ...

[View in documentation](modeling_janus.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...size:, :] != generation_config.generation_kwargs["boi_token_id"]         )         input_tokens[batch_size:, :]....

[View in documentation](modeling_janus.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...del_inputs(             inputs, generation_config.bos_token_id, model_kwargs         )         dtype, device = i...

[View in documentation](modeling_janus.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...t_key_values"] = self._get_cache(                 cache_implementation=generation_config.cache_implementation or "static...

[View in documentation](modeling_janus.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_janus.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Classifier...

[View in documentation](modeling_janus.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_janus.py_docs.md)

### `causal_mask`

Occurrences: 3

Context: ...skip_keys_device_placement = ["past_key_values", "causal_mask"]     _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_janus.py_docs.md)

### `channel_multiplier`

Occurrences: 8

Context: ...it__()          self.num_resolutions = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blo...

[View in documentation](modeling_janus.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_janus.py_docs.md)

### `codebook_entry`

Occurrences: 2

Context: ...pe `{image_tokens.shape}`."             )         codebook_entry = self.quantize.get_codebook_entry(image_tokens) ...

[View in documentation](modeling_janus.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import copy from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_janus.py_docs.md)

### `configuration_janus`

Occurrences: 1

Context: ...k_model_inputs from ..auto import AutoModel from .configuration_janus import JanusConfig, JanusVisionConfig, JanusVQVAE...

[View in documentation](modeling_janus.py_docs.md)

### `conv_in`

Occurrences: 4

Context: ...tiplier = config.channel_multiplier          self.conv_in = torch.nn.Conv2d(in_channels, base_channels, ker...

[View in documentation](modeling_janus.py_docs.md)

### `conv_out`

Occurrences: 4

Context: ...els=block_in, eps=1e-6, affine=True)         self.conv_out = torch.nn.Conv2d(             block_in,         ...

[View in documentation](modeling_janus.py_docs.md)

### `conv_shortcut`

Occurrences: 4

Context: ...  in_channels,         out_channels=None,         conv_shortcut=False,     ):         super().__init__()         ...

[View in documentation](modeling_janus.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_janus.py_docs.md)

### `curr_res`

Occurrences: 1

Context: ...nnels          # compute in_ch_mult, block_in and curr_res at lowest res         block_in = base_channels * ...

[View in documentation](modeling_janus.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ignment = False   @dataclass @auto_docstring(     custom_intro="""     Base class for Janus VQ-VAE mode model ou...

[View in documentation](modeling_janus.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_janus.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt copy from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_janus.py_docs.md)

### `decode`

Occurrences: 3

Context: ...         return quant, emb_loss, indices      def decode(self, image_tokens: torch.LongTensor) -> torch.Fl...

[View in documentation](modeling_janus.py_docs.md)

### `decode_image_tokens`

Occurrences: 1

Context: ...ixel_values          return model_inputs      def decode_image_tokens(self, image_tokens: torch.Tensor):         """   ...

[View in documentation](modeling_janus.py_docs.md)

### `decoded_image`

Occurrences: 4

Context: ...sponding to the input images.         """         decoded_image = self.model.vqmodel.decode(image_tokens)        ...

[View in documentation](modeling_janus.py_docs.md)

### `decoded_pixel_values`

Occurrences: 4

Context: ...class JanusVQVAEOutput(ModelOutput):     r"""     decoded_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_janus.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...erate and output_hidden_states) else None         decoder_attentions = () if (return_dict_in_generate and output_atten...

[View in documentation](modeling_janus.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ..._in_generate and output_logits) else None         decoder_hidden_states = () if (return_dict_in_generate and output_hidde...

[View in documentation](modeling_janus.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...mple next token.             if generation_config.do_sample:                 probs = torch.softmax(next_token...

[View in documentation](modeling_janus.py_docs.md)

### `double_latent`

Occurrences: 3

Context: ...         in_channels = config.in_channels         double_latent = config.double_latent         latent_channels = ...

[View in documentation](modeling_janus.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_janus.py_docs.md)

### `emb_dim`

Occurrences: 2

Context: ...       batch_size = image_tokens.shape[0]         emb_dim: int = self.embedding.weight.shape[-1]          #...

[View in documentation](modeling_janus.py_docs.md)

### `emb_loss`

Occurrences: 2

Context: ...s = self.quant_conv(hidden_states)         quant, emb_loss, indices = self.quantize(hidden_states)         r...

[View in documentation](modeling_janus.py_docs.md)

### `embed_dim`

Occurrences: 44

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_janus.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}     output_modalities = ["image", "text"...

[View in documentation](modeling_janus.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...m_embeddings = config.num_embeddings         self.embedding_dim = config.embed_dim         self.beta = getattr(co...

[View in documentation](modeling_janus.py_docs.md)

### `embedding_loss`

Occurrences: 4

Context: ...values after encoding and decoding the input.     embedding_loss (`torch.FloatTensor`):         Embedding loss.   ...

[View in documentation](modeling_janus.py_docs.md)

### `embeddings`

Occurrences: 17

Context: ...rch.FloatTensor` (one for the output of the image embeddings, `(batch_size, num_images,         sequence_lengt...

[View in documentation](modeling_janus.py_docs.md)

### `encode`

Occurrences: 2

Context: ...he VQVAE model.         self.post_init()      def encode(self, pixel_values: torch.LongTensor):         hi...

[View in documentation](modeling_janus.py_docs.md)

### `encoder_input_ids`

Occurrences: 1

Context: ...ut_ids_seq_length=input_ids.shape[1],             encoder_input_ids=input_ids,             prefix_allowed_tokens_fn=N...

[View in documentation](modeling_janus.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_janus.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...e_pos_encoding=interpolate_pos_encoding)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_janus.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_janus.py_docs.md)

### `expand_size`

Occurrences: 1

Context: ...       attention_mask=attention_mask,             expand_size=generation_config.num_return_sequences,          ...

[View in documentation](modeling_janus.py_docs.md)

### `forward`

Occurrences: 23

Context: ... -1, dim)         return patch_pos_embed      def forward(self, pixel_values: torch.Tensor, interpolate_pos...

[View in documentation](modeling_janus.py_docs.md)

### `from`

Occurrences: 26

Context: ...#           This file was automatically generated from src/transformers/models/janus/modular_janus.py. #...

[View in documentation](modeling_janus.py_docs.md)

### `from_config`

Occurrences: 1

Context: ....config)          self.language_model = AutoModel.from_config(config=config.text_config)          self.gradient...

[View in documentation](modeling_janus.py_docs.md)

### `generate`

Occurrences: 3

Context: ...eturn decoded_image      @torch.no_grad()     def generate(         self,         inputs: Optional[torch.Ten...

[View in documentation](modeling_janus.py_docs.md)

### `generated_tokens`

Occurrences: 4

Context: ...      # Placeholder for generated tokens.         generated_tokens = torch.zeros((batch_size, num_image_tokens), dty...

[View in documentation](modeling_janus.py_docs.md)

### `generation_aligner`

Occurrences: 2

Context: ...ings, self.vqmodel.config.embed_dim)         self.generation_aligner = JanusVQVAEAlignerMLP(self.vqmodel.config)      ...

[View in documentation](modeling_janus.py_docs.md)

### `generation_config`

Occurrences: 33

Context: ...Handle generation config and model kwargs         generation_config = kwargs.pop("generation_config", self.generation...

[View in documentation](modeling_janus.py_docs.md)

### `generation_embeddings`

Occurrences: 2

Context: ... instead of Janus vision embeddings.         self.generation_embeddings = nn.Embedding(self.vqmodel.config.num_embeddings...

[View in documentation](modeling_janus.py_docs.md)

### `generation_head`

Occurrences: 2

Context: ...VQVAEAlignerMLP(self.vqmodel.config)         self.generation_head = JanusVQVAEHead(self.vqmodel.config)          se...

[View in documentation](modeling_janus.py_docs.md)

### `generation_kwargs`

Occurrences: 1

Context: ...input_tokens[batch_size:, :] != generation_config.generation_kwargs["boi_token_id"]         )         input_tokens[ba...

[View in documentation](modeling_janus.py_docs.md)

### `generation_mode`

Occurrences: 3

Context: ... "text" generation if mode isn't provided         generation_mode = kwargs.pop("generation_mode", "text")         i...

[View in documentation](modeling_janus.py_docs.md)

### `get_codebook_entry`

Occurrences: 2

Context: ..._state_quant, loss, min_encoding_indices      def get_codebook_entry(self, image_tokens: torch.LongTensor) -> torch.Fl...

[View in documentation](modeling_janus.py_docs.md)

### `get_generation_mode`

Occurrences: 1

Context: ...date generation mode         if generation_config.get_generation_mode() not in (GenerationMode.SAMPLE, GenerationMode.G...

[View in documentation](modeling_janus.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_image_features(self, pixel_values):         image_embeds = self....

[View in documentation](modeling_janus.py_docs.md)

### `get_input_embeddings`

Occurrences: 8

Context: ...  pooler_output=pooled_output,         )      def get_input_embeddings(self):         return self.embeddings   class Jan...

[View in documentation](modeling_janus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...VisionConfig, JanusVQVAEConfig   logger = logging.get_logger(__name__)   @auto_docstring class JanusPreTrained...

[View in documentation](modeling_janus.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...idden_state)         return image_embeds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_janus.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_janus.py_docs.md)

### `guidance_scale`

Occurrences: 11

Context: ...  if generation_mode == "text":             # Set guidance_scale=None to prevent running UnbatchedCFG processor.  ...

[View in documentation](modeling_janus.py_docs.md)

### `head_dim`

Occurrences: 20

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ratio)         self.activation_fn = ACT2FN[config.hidden_act]  # Gelu act         self.fc1 = nn.Linear(config....

[View in documentation](modeling_janus.py_docs.md)

### `hidden_dropout_rate`

Occurrences: 2

Context: ...n_size)         self.dropout1 = nn.Dropout(config.hidden_dropout_rate)         self.dropout2 = nn.Dropout(config.hidden...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_layers`

Occurrences: 4

Context: ....hidden_size, config.projection_dim)         self.hidden_layers = nn.ModuleList(             [nn.Linear(config.pr...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_state`

Occurrences: 38

Context: ...= [config.num_patches] * 2      def forward(self, hidden_state: torch.Tensor):         hidden_state = hidden_sta...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_state_flattened`

Occurrences: 3

Context: ...en_state.permute(0, 2, 3, 1).contiguous()         hidden_state_flattened = hidden_state.view(-1, self.embedding_dim)      ...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_state_quant`

Occurrences: 16

Context: ..._indices = torch.argmin(distances, dim=1)         hidden_state_quant = self.embedding(min_encoding_indices).view(hidde...

[View in documentation](modeling_janus.py_docs.md)

### `hidden_states`

Occurrences: 165

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_janus.py_docs.md)

### `i_block`

Occurrences: 8

Context: ...els * channel_multiplier[i_level]             for i_block in range(self.num_res_blocks):                 bl...

[View in documentation](modeling_janus.py_docs.md)

### `i_level`

Occurrences: 21

Context: ...r         self.down = nn.ModuleList()         for i_level in range(self.num_resolutions):             block...

[View in documentation](modeling_janus.py_docs.md)

### `image_attention_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             image_attention_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modeling_janus.py_docs.md)

### `image_embeds`

Occurrences: 7

Context: ...f get_image_features(self, pixel_values):         image_embeds = self.vision_model(pixel_values)         image_e...

[View in documentation](modeling_janus.py_docs.md)

### `image_features`

Occurrences: 10

Context: ...rch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTensor     ):         """         Obt...

[View in documentation](modeling_janus.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...      input) to speed up sequential decoding.     image_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_janus.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):         Reconstructed pixel value...

[View in documentation](modeling_janus.py_docs.md)

### `image_token_embed_dim`

Occurrences: 1

Context: ...init__()         self.proj_out = nn.Linear(config.image_token_embed_dim, config.projection_dim)         self.activation_f...

[View in documentation](modeling_janus.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_janus.py_docs.md)

### `image_tokens`

Occurrences: 12

Context: ...ncoding_indices      def get_codebook_entry(self, image_tokens: torch.LongTensor) -> torch.FloatTensor:         ...

[View in documentation](modeling_janus.py_docs.md)

### `in_ch_mult`

Occurrences: 1

Context: ...channels = config.out_channels          # compute in_ch_mult, block_in and curr_res at lowest res         bloc...

[View in documentation](modeling_janus.py_docs.md)

### `in_channel_multiplier`

Occurrences: 4

Context: ...els, kernel_size=3, stride=1, padding=1)          in_channel_multiplier = (1,) + tuple(channel_multiplier)         self.i...

[View in documentation](modeling_janus.py_docs.md)

### `in_channels`

Occurrences: 36

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_janus.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ...beds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_janus.py_docs.md)

### `input_ids_seq_length`

Occurrences: 1

Context: ... generation_config=generation_config,             input_ids_seq_length=input_ids.shape[1],             encoder_input_ids...

[View in documentation](modeling_janus.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...: JanusConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_janus.py_docs.md)

### `input_tokens`

Occurrences: 6

Context: ...   batch_size, seq_len = input_ids.shape          input_tokens = input_ids.repeat(2, 1)  # Double batch size for...

[View in documentation](modeling_janus.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_janus.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...nit__()         self.config = config         self.intermediate_size = int(config.hidden_size * config.mlp_ratio)     ...

[View in documentation](modeling_janus.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 7

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_janus.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...        qk_norm = config.use_qk_norm         self.is_causal = False          # Janus has no MHA, hence for `e...

[View in documentation](modeling_janus.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_janus.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_janus.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...d_dim) if qk_norm else nn.Identity()         self.k_norm = nn.LayerNorm(self.embed_dim) if qk_norm else nn...

[View in documentation](modeling_janus.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_janus.py_docs.md)

### `kernel_size`

Occurrences: 15

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_janus.py_docs.md)

### `key_states`

Occurrences: 17

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_janus.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_janus.py_docs.md)

### `kwargs_has_attention_mask`

Occurrences: 2

Context: ...s which will be used generate internally.         kwargs_has_attention_mask = attention_mask is not None         self._prepar...

[View in documentation](modeling_janus.py_docs.md)

### `language`

Occurrences: 6

Context: ...ss or implied. # See the License for the specific language governing permissions and # limitations under the...

[View in documentation](modeling_janus.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...JanusVQVAEHead(self.vqmodel.config)          self.language_model = AutoModel.from_config(config=config.text_config...

[View in documentation](modeling_janus.py_docs.md)

### `last_hidden_state`

Occurrences: 25

Context: ...aseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_janus.py_docs.md)

### `latent_channels`

Occurrences: 9

Context: ...     double_latent = config.double_latent         latent_channels = config.latent_channels         channel_multipli...

[View in documentation](modeling_janus.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.self_attn = JanusVisionAttention(co...

[View in documentation](modeling_janus.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_janus.py_docs.md)

### `lm_output`

Occurrences: 5

Context: ...er(image_attention_mask, image_features)          lm_output = self.language_model(             inputs_embeds=...

[View in documentation](modeling_janus.py_docs.md)

### `logits_processor`

Occurrences: 9

Context: ..._mask: Optional[torch.LongTensor] = None,         logits_processor: Optional[LogitsProcessorList] = None,         **...

[View in documentation](modeling_janus.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_janus.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_janus.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...class JanusVisionModel(JanusPreTrainedModel):     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_janus.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ..."]         )         input_tokens[batch_size:, :].masked_fill_(mask, generation_config.pad_token_id)          in...

[View in documentation](modeling_janus.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_attention_mask, image_features)          lm...

[View in documentation](modeling_janus.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...en of seq_len + num_image_tokens.                 max_cache_len=max(generation_config.max_length, num_image_token...

[View in documentation](modeling_janus.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...              max_cache_len=max(generation_config.max_length, num_image_tokens + seq_len),                 mod...

[View in documentation](modeling_janus.py_docs.md)

### `min_encoding_indices`

Occurrences: 3

Context: ...edding.weight.transpose(0, 1))         )          min_encoding_indices = torch.argmin(distances, dim=1)         hidden_s...

[View in documentation](modeling_janus.py_docs.md)

### `mixed_qkv`

Occurrences: 6

Context: ...gt_len, embed_dim = hidden_states.size()          mixed_qkv = self.qkv(hidden_states)          mixed_qkv = mi...

[View in documentation](modeling_janus.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...termediate_size = int(config.hidden_size * config.mlp_ratio)         self.activation_fn = ACT2FN[config.hidde...

[View in documentation](modeling_janus.py_docs.md)

### `model_input_name`

Occurrences: 1

Context: ...     # 3. Prepare model inputs         input_ids, model_input_name, model_kwargs = self._prepare_model_inputs(      ...

[View in documentation](modeling_janus.py_docs.md)

### `model_inputs`

Occurrences: 10

Context: ...# Overwritten -- extra custom processing          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_janus.py_docs.md)

### `model_kwargs`

Occurrences: 20

Context: ...                 **kwargs,             )          model_kwargs = generation_config.update(**kwargs)  # All unuse...

[View in documentation](modeling_janus.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...on.utils import GenerateDecoderOnlyOutput from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_janus.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_janus.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..., BaseModelOutputWithPooling, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_janus.py_docs.md)

### `modular_janus`

Occurrences: 2

Context: ...ally generated from src/transformers/models/janus/modular_janus.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_janus.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...k].numel() != image_features.numel():             n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_janus.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_janus.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ings   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_janus.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...e(0)          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_janus.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_janus.py_docs.md)

### `next_token`

Occurrences: 9

Context: ...oftmax(next_token_scores, dim=-1)                 next_token = torch.multinomial(probs, num_samples=1).squeeze...

[View in documentation](modeling_janus.py_docs.md)

### `next_token_scores`

Occurrences: 3

Context: ...f.model.generation_head(hidden_state)             next_token_scores = logits_processor(input_ids, scores)            ...

[View in documentation](modeling_janus.py_docs.md)

### `nin_shortcut`

Occurrences: 2

Context: ...padding=1)             else:                 self.nin_shortcut = torch.nn.Conv2d(in_channels, out_channels, kern...

[View in documentation](modeling_janus.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...2, 3, 1)         return decoded_image      @torch.no_grad()     def generate(         self,         inputs:...

[View in documentation](modeling_janus.py_docs.md)

### `norm_out`

Occurrences: 4

Context: ...anusVQVAEMidBlock(config, block_in)          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=...

[View in documentation](modeling_janus.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_janus.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...sure that beam search is de-activated by setting `num_beams=1`."             )          # Validate the config...

[View in documentation](modeling_janus.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):         Reconstructed...

[View in documentation](modeling_janus.py_docs.md)

### `num_embeddings`

Occurrences: 5

Context: ...EConfig):         super().__init__()         self.num_embeddings = config.num_embeddings         self.embedding_di...

[View in documentation](modeling_janus.py_docs.md)

### `num_groups`

Occurrences: 5

Context: ...shortcut          self.norm1 = torch.nn.GroupNorm(num_groups=32, num_channels=in_channels, eps=1e-6, affine=Tr...

[View in documentation](modeling_janus.py_docs.md)

### `num_heads`

Occurrences: 23

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_janus.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Jan...

[View in documentation](modeling_janus.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...      # 7. Prepare input and model caches         num_image_tokens = self.model.vision_model.config.num_image_tokens...

[View in documentation](modeling_janus.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...the output of the image embeddings, `(batch_size, num_images,         sequence_length, hidden_size)`.         ...

[View in documentation](modeling_janus.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_janus.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_janus.py_docs.md)

### `num_of_tokens`

Occurrences: 1

Context: ...tokens (`torch.LongTensor` of shape `(batch_size, num_of_tokens)`):                 The tensors corresponding to ...

[View in documentation](modeling_janus.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...         padding="valid",         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_janus.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modeling_janus.py_docs.md)

### `num_res_blocks`

Occurrences: 8

Context: ...ons = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blocks         base_channels = c...

[View in documentation](modeling_janus.py_docs.md)

### `num_resolutions`

Occurrences: 12

Context: ...config):         super().__init__()          self.num_resolutions = len(config.channel_multiplier)         self.num...

[View in documentation](modeling_janus.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...n_mask,             expand_size=generation_config.num_return_sequences,             **model_kwargs,         )          #...

[View in documentation](modeling_janus.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...            next_token = torch.multinomial(probs, num_samples=1).squeeze(-1)             else:                 ...

[View in documentation](modeling_janus.py_docs.md)

### `out_channels`

Occurrences: 20

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_janus.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...attention / hidden states / scores tuples         output_attentions = generation_config.output_attentions         out...

[View in documentation](modeling_janus.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...ons = generation_config.output_attentions         output_hidden_states = generation_config.output_hidden_states         ...

[View in documentation](modeling_janus.py_docs.md)

### `output_logits`

Occurrences: 4

Context: ..._scores = generation_config.output_scores         output_logits = generation_config.output_logits         return_...

[View in documentation](modeling_janus.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...: "model.language_model.embed_tokens.weight"}     output_modalities = ["image", "text"]     _can_compile_fullgraph = ...

[View in documentation](modeling_janus.py_docs.md)

### `output_scores`

Occurrences: 4

Context: ... = generation_config.output_hidden_states         output_scores = generation_config.output_scores         output_...

[View in documentation](modeling_janus.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ch_size:, :].masked_fill_(mask, generation_config.pad_token_id)          inputs_embeds = self.get_input_embeddin...

[View in documentation](modeling_janus.py_docs.md)

### `past_key_values`

Occurrences: 25

Context: ...ncoderLayer"]     _skip_keys_device_placement = ["past_key_values", "causal_mask"]     _supports_flash_attn = True ...

[View in documentation](modeling_janus.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_janus.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_janus.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...lf.position_embedding(self.position_ids)          patch_pos_embed = self.position_embedding.weight.unsqueeze(0)    ...

[View in documentation](modeling_janus.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_janus.py_docs.md)

### `pixel_values`

Occurrences: 31

Context: ...    return patch_pos_embed      def forward(self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = F...

[View in documentation](modeling_janus.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...= self.post_layernorm(last_hidden_state)          pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modeling_janus.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,         )      def get_input_embed...

[View in documentation](modeling_janus.py_docs.md)

### `pos_embeds`

Occurrences: 3

Context: ...         if interpolate_pos_encoding:             pos_embeds = self.interpolate_pos_encoding(embeddings, heigh...

[View in documentation](modeling_janus.py_docs.md)

### `position_embedding`

Occurrences: 5

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_janus.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_janus.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...bed_dim, eps=config.layer_norm_eps)          self.post_init()      @check_model_inputs(tie_last_hidden_states...

[View in documentation](modeling_janus.py_docs.md)

### `post_layernorm`

Occurrences: 3

Context: ...encoder = JanusVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_janus.py_docs.md)

### `post_quant_conv`

Occurrences: 2

Context: ...atent_channels, config.embed_dim, 1)         self.post_quant_conv = torch.nn.Conv2d(config.embed_dim, config.latent...

[View in documentation](modeling_janus.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 1

Context: ...         encoder_input_ids=input_ids,             prefix_allowed_tokens_fn=None,             logits_processor=logits_process...

[View in documentation](modeling_janus.py_docs.md)

### `prepare_embeddings_for_image_generation`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def prepare_embeddings_for_image_generation(self, inputs: torch.Tensor) -> torch.Tensor:     ...

[View in documentation](modeling_janus.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         pixel_v...

[View in documentation](modeling_janus.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_janus.py_docs.md)

### `proj_dropout`

Occurrences: 3

Context: ...ention_dropout = config.attention_dropout         proj_dropout = config.projection_dropout         qk_norm = con...

[View in documentation](modeling_janus.py_docs.md)

### `proj_out`

Occurrences: 4

Context: ... kernel_size=1, stride=1, padding=0)         self.proj_out = torch.nn.Conv2d(in_channels, in_channels, kerne...

[View in documentation](modeling_janus.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.projection_dim)         self.hidden_layers = nn.ModuleList(     ...

[View in documentation](modeling_janus.py_docs.md)

### `projection_dropout`

Occurrences: 3

Context: ...g.attention_dropout         proj_dropout = config.projection_dropout         qk_norm = config.use_qk_norm         self...

[View in documentation](modeling_janus.py_docs.md)

### `projection_layer`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.projection_layer = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_janus.py_docs.md)

### `q_bias`

Occurrences: 4

Context: ...s=False)          if config.qkv_bias:             q_bias = nn.Parameter(torch.zeros(self.embed_dim))      ...

[View in documentation](modeling_janus.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...proj_dropout > 0 else nn.Identity()          self.q_norm = nn.LayerNorm(self.embed_dim) if qk_norm else nn...

[View in documentation](modeling_janus.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...      self.num_key_value_groups = 1          self.q_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_janus.py_docs.md)

### `qk_norm`

Occurrences: 3

Context: ... proj_dropout = config.projection_dropout         qk_norm = config.use_qk_norm         self.is_causal = Fal...

[View in documentation](modeling_janus.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ... * self.embed_dim, bias=False)          if config.qkv_bias:             q_bias = nn.Parameter(torch.zeros(se...

[View in documentation](modeling_janus.py_docs.md)

### `quant_conv`

Occurrences: 2

Context: ... = JanusVQVAEVectorQuantizer(config)         self.quant_conv = torch.nn.Conv2d(config.latent_channels, config....

[View in documentation](modeling_janus.py_docs.md)

### `quant_state_dims`

Occurrences: 6

Context: ....num_embeddings, self.embedding_dim)         self.quant_state_dims = [config.num_patches] * 2      def forward(self,...

[View in documentation](modeling_janus.py_docs.md)

### `query_states`

Occurrences: 15

Context: ..._size, seq_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_janus.py_docs.md)

### `raw_logits`

Occurrences: 3

Context: ..._in_generate and output_scores) else None         raw_logits = () if (return_dict_in_generate and output_logit...

[View in documentation](modeling_janus.py_docs.md)

### `raw_scores`

Occurrences: 2

Context: ...eneration_config.return_dict_in_generate          raw_scores = () if (return_dict_in_generate and output_score...

[View in documentation](modeling_janus.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_janus.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_janus.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...ngs + pos_embeds          return embeddings   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_janus.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...ias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))             self.qkv.bias = nn.P...

[View in documentation](modeling_janus.py_docs.md)

### `return_dict_in_generate`

Occurrences: 8

Context: ..._logits = generation_config.output_logits         return_dict_in_generate = generation_config.return_dict_in_generate      ...

[View in documentation](modeling_janus.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...     hidden_states = F.interpolate(hidden_states, scale_factor=2.0, mode="nearest")         hidden_states = self...

[View in documentation](modeling_janus.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn = JanusVisionAttention(config)         self.layer...

[View in documentation](modeling_janus.py_docs.md)

### `seq_len`

Occurrences: 12

Context: ...k[TransformersKwargs],     ):         batch_size, seq_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_janus.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_janus.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_janus.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_janus.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_janus.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_janus.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["LlamaDecoderLaye...

[View in documentation](modeling_janus.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ... _, _, height, width = pixel_values.shape         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_janus.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...guage_model = AutoModel.from_config(config=config.text_config)          self.gradient_checkpointing = False    ...

[View in documentation](modeling_janus.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...ut shape: Batch x Time x Channel"""          bsz, tgt_len, embed_dim = hidden_states.size()          mixed_...

[View in documentation](modeling_janus.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...        self.post_init()      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_janus.py_docs.md)

### `torch`

Occurrences: 147

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_janus.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ...activations im...

[View in documentation](modeling_janus.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...wargs, auto_docstring, can_return_tuple, logging, torch_int from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_janus.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_janus.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_janus.py_docs.md)

### `use_conv_shortcut`

Occurrences: 3

Context: ...t_channels is None else out_channels         self.use_conv_shortcut = conv_shortcut          self.norm1 = torch.nn.Gr...

[View in documentation](modeling_janus.py_docs.md)

### `use_qk_norm`

Occurrences: 1

Context: ...onfig.projection_dropout         qk_norm = config.use_qk_norm         self.is_causal = False          # Janus h...

[View in documentation](modeling_janus.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...arameter(torch.zeros(self.embed_dim))             v_bias = nn.Parameter(torch.zeros(self.embed_dim))      ...

[View in documentation](modeling_janus.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.embed_dim, self.num_heads * self...

[View in documentation](modeling_janus.py_docs.md)

### `value_states`

Occurrences: 12

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_janus.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...sion_model = JanusVisionModel._from_config(config.vision_config)         self.aligner = JanusVisionAlignerMLP(sel...

[View in documentation](modeling_janus.py_docs.md)

### `vision_head`

Occurrences: 2

Context: ...ation_fn = ACT2FN[config.hidden_act]         self.vision_head = nn.Linear(config.projection_dim, config.num_emb...

[View in documentation](modeling_janus.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...lity, see SiglipModel initialization         self.vision_model = JanusVisionModel._from_config(config.vision_con...

[View in documentation](modeling_janus.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_janus.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_janus.py_docs.md)

### `vq_config`

Occurrences: 1

Context: ...    self.vqmodel = JanusVQVAE._from_config(config.vq_config)          # Below generation_* modules are used f...

[View in documentation](modeling_janus.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...:             qkv_bias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))           ...

[View in documentation](modeling_janus.py_docs.md)

