# Keywords: modular_emu3.py

**File**: `src/transformers/models/emu3/modular_emu3.py`
**Keywords extracted**: 246

---

## Keyword Index

### `AutoEncoder`

Occurrences: 1

Context: ...d in     the VQ-VAE (Vector Quantized Variational AutoEncoder) paper. It quantizes continuous     input vectors...

[View in documentation](modular_emu3.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: .... Image sizes can be obtained using             [`AutoImageProcessor`]. See [`Emu3ImageProcessor.__call__`] for detail...

[View in documentation](modular_emu3.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...initialization as init from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modular_emu3.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 4

Context: ...t GenerationMixin from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_emu3.py_docs.md)

### `ChameleonPreTrainedModel`

Occurrences: 2

Context: ... from ..chameleon.modeling_chameleon import (     ChameleonPreTrainedModel,     ChameleonVQVAEEncoderConvDownsample, ) from ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3Attention`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Emu3Attention(LlamaAttention):     pass   # Has extra dropout w...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3Config`

Occurrences: 3

Context: ...t SiglipAttention from .configuration_emu3 import Emu3Config, Emu3TextConfig, Emu3VQVAEConfig   logger = loggi...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3DecoderLayer`

Occurrences: 4

Context: ...out which no other model in the library has class Emu3DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3ForCausalLM`

Occurrences: 3

Context: ...ange(config.num_hidden_layers)]         )   class Emu3ForCausalLM(LlamaForCausalLM, Emu3PreTrainedModel, Generation...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3ForConditionalGeneration`

Occurrences: 5

Context: ...      >>> from transformers import Emu3Processor, Emu3ForConditionalGeneration         >>> import torch         >>> import reque...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3ImageVocabularyMapping`

Occurrences: 2

Context: ...return video[:, 0] if is_image else video   class Emu3ImageVocabularyMapping:     """     A class for mapping discrete image t...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3Model`

Occurrences: 3

Context: ...         ```"""         super().forward()   class Emu3Model(Emu3PreTrainedModel):     _checkpoint_conversion_...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3PreTrainedModel`

Occurrences: 6

Context: ...u")]         return img_tokens.to(device)   class Emu3PreTrainedModel(ChameleonPreTrainedModel, Emu3VQVAE):     _no_spl...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3Processor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import Emu3Processor, Emu3ForConditionalGeneration         >>> import ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3TextModel`

Occurrences: 4

Context: ...ue     _supports_attention_backend = True   class Emu3TextModel(LlamaModel, Emu3PreTrainedModel):     _can_record...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAE`

Occurrences: 4

Context: ...uggingface.co/papers/2203.13131).     """ ) class Emu3VQVAE(PreTrainedModel):     config: Emu3VQVAEConfig    ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEAttentionBlock`

Occurrences: 5

Context: ...          return residual + hidden_states   class Emu3VQVAEAttentionBlock(SiglipAttention):     def __init__(self, config: ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEConv3d`

Occurrences: 7

Context: ...dden_states)         return hidden_states   class Emu3VQVAEConv3d(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEDecoder`

Occurrences: 2

Context: ...2, 1, 3, 4)          return hidden_states   class Emu3VQVAEDecoder(nn.Module):     def __init__(self, config: Emu3VQ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEDownBlock`

Occurrences: 2

Context: ...uant_states)         return hidden_states   class Emu3VQVAEDownBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEEncoder`

Occurrences: 2

Context: ...den_states)          return hidden_states   class Emu3VQVAEEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEEncoderConvDownsample`

Occurrences: 2

Context: ...idth)         return min_encoding_indices   class Emu3VQVAEEncoderConvDownsample(ChameleonVQVAEEncoderConvDownsample):     pass   ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEEncoderConvUpsample`

Occurrences: 2

Context: ...leonVQVAEEncoderConvDownsample):     pass   class Emu3VQVAEEncoderConvUpsample(nn.Module):     def __init__(self, in_channels): ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEGroupNorm`

Occurrences: 2

Context: ...ace         self.num_key_value_groups = 1   class Emu3VQVAEGroupNorm(nn.GroupNorm):     """     Same as the torch Grou...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEMiddleBlock`

Occurrences: 3

Context: ...groups, self.weight, self.bias, self.eps)   class Emu3VQVAEMiddleBlock(nn.Module):     def __init__(self, config, in_cha...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEResnetBlock`

Occurrences: 6

Context: ...          return residual + hidden_states   class Emu3VQVAEResnetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAESpatialNorm`

Occurrences: 6

Context: ...dden_states)         return hidden_states   class Emu3VQVAESpatialNorm(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAETemporalDownsample`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Emu3VQVAETemporalDownsample(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAETemporalResnetBlock`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class Emu3VQVAETemporalResnetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAETemporalUpsample`

Occurrences: 2

Context: ...uant_states)         return hidden_states   class Emu3VQVAETemporalUpsample(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEUpBlock`

Occurrences: 2

Context: ...den_states)          return hidden_states   class Emu3VQVAEUpBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_emu3.py_docs.md)

### `Emu3VQVAEVectorQuantizer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class Emu3VQVAEVectorQuantizer(nn.Module):     """     A module for vector quant...

[View in documentation](modular_emu3.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ...    )      def forward(self, hidden_states: torch.FloatTensor, quant_states: Optional[torch.FloatTensor] = None...

[View in documentation](modular_emu3.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modular_emu3.py_docs.md)

### `GroupNorm`

Occurrences: 9

Context: ...  super().__init__()         self.norm_layer = nn.GroupNorm(             num_channels=out_channels,          ...

[View in documentation](modular_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_emu3.py_docs.md)

### `Image`

Occurrences: 6

Context: ...  >>> import requests         >>> from PIL import Image          >>> model = Emu3ForCausalLM.from_pretrai...

[View in documentation](modular_emu3.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...vDownsample, ) from ..llama.modeling_llama import LlamaAttention, LlamaDecoderLayer, LlamaForCausalLM, LlamaModel,...

[View in documentation](modular_emu3.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...rom ..llama.modeling_llama import LlamaAttention, LlamaDecoderLayer, LlamaForCausalLM, LlamaModel, TransformersKwargs...

[View in documentation](modular_emu3.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...maAttention, LlamaDecoderLayer, LlamaForCausalLM, LlamaModel, TransformersKwargs from ..siglip.modeling_siglip...

[View in documentation](modular_emu3.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_emu3.py_docs.md)

### `ModuleList`

Occurrences: 13

Context: ...er = in_channel_multiplier         self.down = nn.ModuleList()         for i_level in range(self.num_resolutio...

[View in documentation](modular_emu3.py_docs.md)

### `Optional`

Occurrences: 30

Context: ...nctools import cached_property from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modular_emu3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_emu3.py_docs.md)

### `SiglipAttention`

Occurrences: 2

Context: ...ormersKwargs from ..siglip.modeling_siglip import SiglipAttention from .configuration_emu3 import Emu3Config, Emu3T...

[View in documentation](modular_emu3.py_docs.md)

### `SpatialNorm`

Occurrences: 1

Context: ...s not used. This class makes it easier to     use SpatialNorm or GroupNorm without conditionals     """      de...

[View in documentation](modular_emu3.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ... LlamaDecoderLayer, LlamaForCausalLM, LlamaModel, TransformersKwargs from ..siglip.modeling_siglip import SiglipAttent...

[View in documentation](modular_emu3.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modular_emu3.py_docs.md)

### `VQGAN`

Occurrences: 4

Context: ...   A class for mapping discrete image tokens from VQGAN to BPE tokens.     """      def __init__(self, vo...

[View in documentation](modular_emu3.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...el() != image_features.numel():             raise ValueError(                 f"Image features and image token...

[View in documentation](modular_emu3.py_docs.md)

### `__init__`

Occurrences: 43

Context: ...lass Emu3DecoderLayer(LlamaDecoderLayer):     def __init__(self, config: Emu3Config, layer_idx: int):       ...

[View in documentation](modular_emu3.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...orQuantizer",     ]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, (nn....

[View in documentation](modular_emu3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...mpt = processor.apply_chat_template(conversation, add_generation_prompt=True)         >>> image = Image.open(requests.get...

[View in documentation](modular_emu3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> prompt = processor.apply_chat_template(conversation, add_generation_prompt=True)        ...

[View in documentation](modular_emu3.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...yer_idx)         self.dropout = nn.Dropout(config.attention_dropout)      def forward(         self,         hidden_s...

[View in documentation](modular_emu3.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_emu3.py_docs.md)

### `attn_norm`

Occurrences: 3

Context: ...      if quant_channels is None:             self.attn_norm = Emu3VQVAEGroupNorm(num_channels=in_channels, nu...

[View in documentation](modular_emu3.py_docs.md)

### `attn_norms`

Occurrences: 10

Context: ...()             attn = nn.ModuleList()             attn_norms = nn.ModuleList()             block_in = base_cha...

[View in documentation](modular_emu3.py_docs.md)

### `attn_resolutions`

Occurrences: 3

Context: ...   block_in = block_out                 if config.attn_resolutions is not None and i_level in config.attn_resolution...

[View in documentation](modular_emu3.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, logging from ..chameleon.model...

[View in documentation](modular_emu3.py_docs.md)

### `base_channels`

Occurrences: 12

Context: ...lf.num_res_blocks = config.num_res_blocks         base_channels = config.base_channels         channel_multiplier...

[View in documentation](modular_emu3.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...PreTrainedModel):     config: Emu3VQVAEConfig     base_model_prefix = "emuvideovq"     main_input_name = "pixel_value...

[View in documentation](modular_emu3.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...okens=100, do_sample=False)         >>> processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modular_emu3.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...orward(self, hidden_state: torch.Tensor):         batch_size, temporal, channels, height, width = hidden_state...

[View in documentation](modular_emu3.py_docs.md)

### `block_in`

Occurrences: 20

Context: ...         attn_norms = nn.ModuleList()             block_in = base_channels * in_channel_multiplier[i_level] ...

[View in documentation](modular_emu3.py_docs.md)

### `block_out`

Occurrences: 6

Context: ...nels * in_channel_multiplier[i_level]             block_out = base_channels * channel_multiplier[i_level]    ...

[View in documentation](modular_emu3.py_docs.md)

### `bpe2img`

Occurrences: 3

Context: ...f.image_tokens_str}      @cached_property     def bpe2img(self):         return {v: k for k, v in self.img2...

[View in documentation](modular_emu3.py_docs.md)

### `bpe2img_mapping_tensor`

Occurrences: 2

Context: ...lf.img2bpe.items()}      @cached_property     def bpe2img_mapping_tensor(self):         mapping = torch.zeros(max(self.bpe...

[View in documentation](modular_emu3.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...latten() for tokens in image_tokens_list]         bpe_tokens = torch.cat(bpe_tokens_list)         return bpe_t...

[View in documentation](modular_emu3.py_docs.md)

### `bpe_tokens_list`

Occurrences: 2

Context: ...vqmodel.encode(pixel_values, image_sizes)         bpe_tokens_list = [self.vocabulary_mapping.convert_img2bpe(tokens...

[View in documentation](modular_emu3.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_emu3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...F  from ... import initialization as init from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modular_emu3.py_docs.md)

### `cached_property`

Occurrences: 7

Context: ...r the License.  import math from functools import cached_property from typing import Optional, Union  import torch ...

[View in documentation](modular_emu3.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, logging from ..chameleon.modeling_chameleon impo...

[View in documentation](modular_emu3.py_docs.md)

### `channel_multiplier`

Occurrences: 15

Context: ...it__()          self.num_resolutions = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blo...

[View in documentation](modular_emu3.py_docs.md)

### `codebook_size`

Occurrences: 3

Context: ...__()         self.embedding = nn.Embedding(config.codebook_size, config.embed_dim)         self.embedding.weight....

[View in documentation](modular_emu3.py_docs.md)

### `conv_b`

Occurrences: 2

Context: ...=1,             padding=0,         )         self.conv_b = nn.Conv2d(             in_channels,            ...

[View in documentation](modular_emu3.py_docs.md)

### `conv_in`

Occurrences: 4

Context: ...e_channels * channel_multiplier[-1]          self.conv_in = torch.nn.Conv2d(in_channels, base_channels, ker...

[View in documentation](modular_emu3.py_docs.md)

### `conv_out`

Occurrences: 4

Context: ...els=block_in, eps=1e-6, affine=True)         self.conv_out = torch.nn.Conv2d(             block_in,         ...

[View in documentation](modular_emu3.py_docs.md)

### `conv_y`

Occurrences: 2

Context: ...             affine=True,         )          self.conv_y = nn.Conv2d(             in_channels,            ...

[View in documentation](modular_emu3.py_docs.md)

### `convert_bpe2img`

Occurrences: 2

Context: ...-1)         return img_tokens.to(device)      def convert_bpe2img(self, img_batch: torch.Tensor) -> torch.Tensor:  ...

[View in documentation](modular_emu3.py_docs.md)

### `convert_img2bpe`

Occurrences: 2

Context: ...   mapping[k] = v         return mapping      def convert_img2bpe(self, img_batch: list[torch.Tensor]) -> torch.Ten...

[View in documentation](modular_emu3.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...      return hidden_states   @auto_docstring(     custom_intro="""     The VQ-VAE model used in Emu3 for encodin...

[View in documentation](modular_emu3.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.text_model(             a...

[View in documentation](modular_emu3.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...e_embeds)          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_emu3.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.text_model(    ...

[View in documentation](modular_emu3.py_docs.md)

### `decode`

Occurrences: 2

Context: ...)         ]          return image_tokens      def decode(self, hidden_states: torch.Tensor):         is_im...

[View in documentation](modular_emu3.py_docs.md)

### `decode_image_tokens`

Occurrences: 3

Context: ...turn image_features      @torch.no_grad()     def decode_image_tokens(self, image_tokens: torch.LongTensor, height: int...

[View in documentation](modular_emu3.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ds = model.generate(**inputs, max_new_tokens=100, do_sample=False)         >>> processor.batch_decode(generat...

[View in documentation](modular_emu3.py_docs.md)

### `double_latent`

Occurrences: 3

Context: ...         in_channels = config.in_channels         double_latent = config.double_latent         latent_channels = ...

[View in documentation](modular_emu3.py_docs.md)

### `down_block`

Occurrences: 2

Context: ... kernel_size=3, stride=1, padding=1)         self.down_block = Emu3VQVAEDownBlock(config)         self.middle_...

[View in documentation](modular_emu3.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...dding = nn.Embedding(config.codebook_size, config.embed_dim)         self.embedding.weight.data.uniform_(-1.0...

[View in documentation](modular_emu3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"}     _checkpoint_conversion_mapping = {  ...

[View in documentation](modular_emu3.py_docs.md)

### `embedding_sum`

Occurrences: 2

Context: ..._state_flattened**2, dim=1, keepdim=True)         embedding_sum = torch.sum(self.embedding.weight**2, dim=1)     ...

[View in documentation](modular_emu3.py_docs.md)

### `encode`

Occurrences: 2

Context: ...odel is frozen          self.post_init()      def encode(self, pixel_values: torch.Tensor, image_sizes: to...

[View in documentation](modular_emu3.py_docs.md)

### `eol_row`

Occurrences: 2

Context: ...Tensor:         device = img_batch.device         eol_row = torch.ones((img_batch.shape[0], 1), dtype=torch...

[View in documentation](modular_emu3.py_docs.md)

### `eol_token_id`

Occurrences: 2

Context: ...:         self.vocab_map = vocab_map         self.eol_token_id = vocab_map.get("<|extra_200|>")         self.ima...

[View in documentation](modular_emu3.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modular_emu3.py_docs.md)

### `fan_in`

Occurrences: 5

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modular_emu3.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")             if module.bias...

[View in documentation](modular_emu3.py_docs.md)

### `forward`

Occurrences: 20

Context: ...t = nn.Dropout(config.attention_dropout)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_emu3.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...import Image          >>> model = Emu3ForCausalLM.from_pretrained("BAAI/Emu3-Chat-hf", dtype=torch.bfloat16)       ...

[View in documentation](modular_emu3.py_docs.md)

### `functools`

Occurrences: 1

Context: ... limitations under the License.  import math from functools import cached_property from typing import Optiona...

[View in documentation](modular_emu3.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...eturn_tensors="pt").to(model.device)          >>> generated_ids = model.generate(**inputs, max_new_tokens=100, do...

[View in documentation](modular_emu3.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...oder):         self.text_model = decoder      def get_decoder(self):         return self.text_model      def ge...

[View in documentation](modular_emu3.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...e_tokens_list)         return bpe_tokens      def get_image_features(self, pixel_values: torch.FloatTensor, image_size...

[View in documentation](modular_emu3.py_docs.md)

### `get_image_tokens`

Occurrences: 2

Context: ...er(self):         return self.text_model      def get_image_tokens(self, pixel_values: torch.FloatTensor, image_size...

[View in documentation](modular_emu3.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.text_model.get_input_e...

[View in documentation](modular_emu3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mu3TextConfig, Emu3VQVAEConfig   logger = logging.get_logger(__name__)   class Emu3Attention(LlamaAttention): ...

[View in documentation](modular_emu3.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modular_emu3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...ecode(image_tokens)         return image      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modular_emu3.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...self, input, quant_states=None):         return F.group_norm(input, self.num_groups, self.weight, self.bias, s...

[View in documentation](modular_emu3.py_docs.md)

### `hidden_quant_states`

Occurrences: 12

Context: ...orch.Tensor, quant_states: torch.Tensor):         hidden_quant_states = torch.cat((hidden_states, quant_states), dim=0)...

[View in documentation](modular_emu3.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...      self.lm_head = nn.Linear(config.text_config.hidden_size, config.text_config.vocab_size, bias=False)      ...

[View in documentation](modular_emu3.py_docs.md)

### `hidden_state`

Occurrences: 5

Context: ....0 / config.codebook_size)      def forward(self, hidden_state: torch.Tensor):         batch_size, temporal, cha...

[View in documentation](modular_emu3.py_docs.md)

### `hidden_state_flattened`

Occurrences: 3

Context: ...state.permute(0, 1, 3, 4, 2).contiguous()         hidden_state_flattened = hidden_state.view(-1, channels)          # dist...

[View in documentation](modular_emu3.py_docs.md)

### `hidden_state_sum`

Occurrences: 2

Context: ...dings e_j (z - e)^2 = z^2 + e^2 - 2 e * z         hidden_state_sum = torch.sum(hidden_state_flattened**2, dim=1, kee...

[View in documentation](modular_emu3.py_docs.md)

### `hidden_states`

Occurrences: 198

Context: ..._dropout)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_emu3.py_docs.md)

### `i_block`

Occurrences: 10

Context: ...els * channel_multiplier[i_level]             for i_block in range(self.num_res_blocks):                 bl...

[View in documentation](modular_emu3.py_docs.md)

### `i_level`

Occurrences: 13

Context: ...r         self.down = nn.ModuleList()         for i_level in range(self.num_resolutions):             block...

[View in documentation](modular_emu3.py_docs.md)

### `image_embeds`

Occurrences: 5

Context: ...         if pixel_values is not None:             image_embeds = self.get_image_features(pixel_values, image_siz...

[View in documentation](modular_emu3.py_docs.md)

### `image_features`

Occurrences: 9

Context: ...or height, width in image_sizes         ]         image_features = self.get_input_embeddings()(image_tokens)      ...

[View in documentation](modular_emu3.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modular_emu3.py_docs.md)

### `image_sizes`

Occurrences: 13

Context: ...     def encode(self, pixel_values: torch.Tensor, image_sizes: torch.Tensor):         is_image = pixel_values.n...

[View in documentation](modular_emu3.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ..._id = vocab_map.get("<|extra_200|>")         self.image_token_id = vocab_map.get("<image>")      @cached_property ...

[View in documentation](modular_emu3.py_docs.md)

### `image_tokens`

Occurrences: 12

Context: ...    codes = self.quantize(hidden_states)          image_tokens = codes.squeeze(1) if is_image else codes        ...

[View in documentation](modular_emu3.py_docs.md)

### `image_tokens_list`

Occurrences: 2

Context: ...eight, width) for each image.         """         image_tokens_list = self.vqmodel.encode(pixel_values, image_sizes) ...

[View in documentation](modular_emu3.py_docs.md)

### `image_tokens_str`

Occurrences: 2

Context: ..."<|visual token")])      @cached_property     def image_tokens_str(self):         return sorted([name for name, val ...

[View in documentation](modular_emu3.py_docs.md)

### `img2bpe`

Occurrences: 4

Context: ..."<|visual token")])      @cached_property     def img2bpe(self):         return {int(token[-8:-2]): self.vo...

[View in documentation](modular_emu3.py_docs.md)

### `img2bpe_mapping_tensor`

Occurrences: 2

Context: ...     return mapping      @cached_property     def img2bpe_mapping_tensor(self):         mapping = torch.zeros(max(self.img...

[View in documentation](modular_emu3.py_docs.md)

### `img_batch`

Occurrences: 9

Context: ...    return mapping      def convert_img2bpe(self, img_batch: list[torch.Tensor]) -> torch.Tensor:         dev...

[View in documentation](modular_emu3.py_docs.md)

### `img_tokens`

Occurrences: 6

Context: ... 1), dtype=torch.int) * self.eol_token_id         img_tokens = self.img2bpe_mapping_tensor[img_batch.to("cpu")...

[View in documentation](modular_emu3.py_docs.md)

### `in_channel`

Occurrences: 6

Context: ....Module):     def __init__(         self,         in_channel: int,         out_channel: int,         kernel_si...

[View in documentation](modular_emu3.py_docs.md)

### `in_channel_multiplier`

Occurrences: 4

Context: ...l_multiplier = config.channel_multiplier          in_channel_multiplier = (1,) + tuple(channel_multiplier)         self.i...

[View in documentation](modular_emu3.py_docs.md)

### `in_channels`

Occurrences: 41

Context: ...erConvUpsample(nn.Module):     def __init__(self, in_channels):         super().__init__()         self.conv = ...

[View in documentation](modular_emu3.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modular_emu3.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...mage      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modular_emu3.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.input_layernorm(hidden_states)          hidden_states, _ = self.s...

[View in documentation](modular_emu3.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...videovq"     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdpa = True     _supports...

[View in documentation](modular_emu3.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modular_emu3.py_docs.md)

### `is_image`

Occurrences: 6

Context: ...torch.Tensor, image_sizes: torch.Tensor):         is_image = pixel_values.ndim == 4         if is_image:    ...

[View in documentation](modular_emu3.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...module, (nn.Conv2d, nn.Conv3d)):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modular_emu3.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modular_emu3.py_docs.md)

### `kernel_size`

Occurrences: 20

Context: ...  self.conv = nn.Conv2d(in_channels, in_channels, kernel_size=3, stride=1, padding=1)      def forward(self, hi...

[View in documentation](modular_emu3.py_docs.md)

### `language`

Occurrences: 3

Context: ...ss or implied. # See the License for the specific language governing permissions and # limitations under the...

[View in documentation](modular_emu3.py_docs.md)

### `latent_channels`

Occurrences: 11

Context: ...     double_latent = config.double_latent         latent_channels = config.latent_channels         channel_multipli...

[View in documentation](modular_emu3.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...ayer):     def __init__(self, config: Emu3Config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_emu3.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.tex...

[View in documentation](modular_emu3.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...es = ["image", "text"]     _tied_weights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"} ...

[View in documentation](modular_emu3.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...abels: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_emu3.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_emu3.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...AEConfig     base_model_prefix = "emuvideovq"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_emu3.py_docs.md)

### `makes`

Occurrences: 1

Context: ...warg `quant_states` which is not used. This class makes it easier to     use SpatialNorm or GroupNorm wit...

[View in documentation](modular_emu3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_embeds)          # deco...

[View in documentation](modular_emu3.py_docs.md)

### `math`

Occurrences: 6

Context: ...ions and # limitations under the License.  import math from functools import cached_property from typing...

[View in documentation](modular_emu3.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=100, do_sample=False)         >>> processor.batch...

[View in documentation](modular_emu3.py_docs.md)

### `middle_block`

Occurrences: 4

Context: ...n_block = Emu3VQVAEDownBlock(config)         self.middle_block = Emu3VQVAEMiddleBlock(config, block_in)         ...

[View in documentation](modular_emu3.py_docs.md)

### `min_encoding_indices`

Occurrences: 4

Context: ...en_state_sum + embedding_sum - distances          min_encoding_indices = torch.argmin(distances, dim=1)         min_enco...

[View in documentation](modular_emu3.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_emu3.py_docs.md)

### `modeling_chameleon`

Occurrences: 1

Context: ...tring, can_return_tuple, logging from ..chameleon.modeling_chameleon import (     ChameleonPreTrainedModel,     Chamel...

[View in documentation](modular_emu3.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...ameleonVQVAEEncoderConvDownsample, ) from ..llama.modeling_llama import LlamaAttention, LlamaDecoderLayer, LlamaFo...

[View in documentation](modular_emu3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_ut...

[View in documentation](modular_emu3.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...lLM, LlamaModel, TransformersKwargs from ..siglip.modeling_siglip import SiglipAttention from .configuration_emu3 i...

[View in documentation](modular_emu3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_emu3.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modular_emu3.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ...= self.vocabulary_mapping.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_emu3.py_docs.md)

### `nin_shortcut`

Occurrences: 4

Context: ...n_channels != self.out_channels:             self.nin_shortcut = nn.Conv3d(                 in_channels,        ...

[View in documentation](modular_emu3.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    "Emu3VQVAEVectorQuantizer",     ]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modular_emu3.py_docs.md)

### `norm_args`

Occurrences: 3

Context: ...channels: Optional[torch.Tensor] = None):         norm_args = () if self.quant_channels is None else (quant_c...

[View in documentation](modular_emu3.py_docs.md)

### `norm_layer`

Occurrences: 2

Context: ...t,     ):         super().__init__()         self.norm_layer = nn.GroupNorm(             num_channels=out_chan...

[View in documentation](modular_emu3.py_docs.md)

### `norm_out`

Occurrences: 4

Context: ...3VQVAEMiddleBlock(config, block_in)          self.norm_out = torch.nn.GroupNorm(num_groups=32, num_channels=...

[View in documentation](modular_emu3.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...      self.norm_layer = nn.GroupNorm(             num_channels=out_channels,             num_groups=32,         ...

[View in documentation](modular_emu3.py_docs.md)

### `num_groups`

Occurrences: 7

Context: ...           num_channels=out_channels,             num_groups=32,             eps=1e-6,             affine=True...

[View in documentation](modular_emu3.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )   class Emu3ForCausalLM(LlamaForCausa...

[View in documentation](modular_emu3.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...ibility with the attention interface         self.num_key_value_groups = 1   class Emu3VQVAEGroupNorm(nn.GroupNorm):    ...

[View in documentation](modular_emu3.py_docs.md)

### `num_of_tokens`

Occurrences: 1

Context: ...tokens (`torch.LongTensor` of shape `(batch_size, num_of_tokens)`):                 The tensors corresponding to ...

[View in documentation](modular_emu3.py_docs.md)

### `num_res_blocks`

Occurrences: 10

Context: ...ons = len(config.channel_multiplier)         self.num_res_blocks = config.num_res_blocks         base_channels = c...

[View in documentation](modular_emu3.py_docs.md)

### `num_resolutions`

Occurrences: 6

Context: ...config):         super().__init__()          self.num_resolutions = len(config.channel_multiplier)         self.num...

[View in documentation](modular_emu3.py_docs.md)

### `one_kernel`

Occurrences: 2

Context: ...     super().__init__()          padding_sizes = [one_kernel - one_stride for one_kernel, one_stride in zip(ke...

[View in documentation](modular_emu3.py_docs.md)

### `one_stride`

Occurrences: 2

Context: ...__init__()          padding_sizes = [one_kernel - one_stride for one_kernel, one_stride in zip(kernel_size[1:]...

[View in documentation](modular_emu3.py_docs.md)

### `out_channel`

Occurrences: 6

Context: ..._(         self,         in_channel: int,         out_channel: int,         kernel_size: tuple[int],         st...

[View in documentation](modular_emu3.py_docs.md)

### `out_channels`

Occurrences: 43

Context: ...(         self,         in_channels: int,         out_channels: int,     ):         super().__init__()         s...

[View in documentation](modular_emu3.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ... GenerationMixin):     base_model_prefix = ""     output_modalities = ["image", "text"]     _tied_weights_keys = {"lm...

[View in documentation](modular_emu3.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...tride[1:])]         self.padding = ()         for pad_size in padding_sizes[::-1]:             self.padding ...

[View in documentation](modular_emu3.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modular_emu3.py_docs.md)

### `padding_sizes`

Occurrences: 2

Context: ...[int],     ):         super().__init__()          padding_sizes = [one_kernel - one_stride for one_kernel, one_st...

[View in documentation](modular_emu3.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modular_emu3.py_docs.md)

### `pixel_values`

Occurrences: 28

Context: ...tack.append(time_res_conv)      def forward(self, pixel_values: torch.LongTensor):         temporal_dim = pixel_...

[View in documentation](modular_emu3.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_emu3.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_emu3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.post_attention_layernorm(hidden_states)         hidden_states = self.mlp(h...

[View in documentation](modular_emu3.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...eval()  # Emu3's VQ model is frozen          self.post_init()      def encode(self, pixel_values: torch.Tenso...

[View in documentation](modular_emu3.py_docs.md)

### `post_quant`

Occurrences: 4

Context: ...nels).permute(0, 4, 1, 2, 3).contiguous()         post_quant = self.post_quant_conv(quant)          quant = qu...

[View in documentation](modular_emu3.py_docs.md)

### `post_quant_conv`

Occurrences: 2

Context: ...3, 1, 1), stride=(1, 1, 1)         )         self.post_quant_conv = Emu3VQVAEConv3d(             config.embed_dim, ...

[View in documentation](modular_emu3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_emu3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_emu3.py_docs.md)

### `quant_channels`

Occurrences: 24

Context: ...      out_channels: Optional[int] = None,         quant_channels: Optional[int] = None,     ):         super().__i...

[View in documentation](modular_emu3.py_docs.md)

### `quant_conv`

Occurrences: 2

Context: ...len(config.channel_multiplier) - 1)          self.quant_conv = Emu3VQVAEConv3d(             config.latent_chan...

[View in documentation](modular_emu3.py_docs.md)

### `quant_states`

Occurrences: 23

Context: ...   def forward(self, hidden_states: torch.Tensor, quant_states: torch.Tensor):         quant_states = F.interpol...

[View in documentation](modular_emu3.py_docs.md)

### `requests`

Occurrences: 3

Context: ...ation         >>> import torch         >>> import requests         >>> from PIL import Image          >>> mo...

[View in documentation](modular_emu3.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...r(text=["Can you write me a poem about winter."], return_tensors="pt").to(model.device)          >>> generated_ids...

[View in documentation](modular_emu3.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...     hidden_states = F.interpolate(hidden_states, scale_factor=2.0, mode="nearest")         hidden_states = self...

[View in documentation](modular_emu3.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...m(hidden_states)          hidden_states, _ = self.self_attn(             hidden_states=hidden_states,        ...

[View in documentation](modular_emu3.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_emu3.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...f.text_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.text_model = decoder...

[View in documentation](modular_emu3.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...n self.text_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.text_model.set_input_e...

[View in documentation](modular_emu3.py_docs.md)

### `single_image`

Occurrences: 2

Context: ... else codes          image_tokens = [             single_image[: int(size[0] / self.vision_spatial_factor), : in...

[View in documentation](modular_emu3.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...        >>> processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         ```"""         super().forward()...

[View in documentation](modular_emu3.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_emu3.py_docs.md)

### `spatial_scale_factor`

Occurrences: 3

Context: ...3, 1, 1), stride=(1, 1, 1)         )         self.spatial_scale_factor = 2 ** (len(config.channel_multiplier) - 1)      ...

[View in documentation](modular_emu3.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_emu3.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...t_image_tokens(pixel_values, image_sizes)         split_sizes = [             (height // self.vqmodel.vision_sp...

[View in documentation](modular_emu3.py_docs.md)

### `super_kwargs`

Occurrences: 1

Context: ....model = Emu3TextModel(config)      def forward(**super_kwargs):         r"""         Example:          ```pytho...

[View in documentation](modular_emu3.py_docs.md)

### `temp_upsample_block_num`

Occurrences: 2

Context: ...elf.time_res_stack.append(time_res_conv)          temp_upsample_block_num = int(math.log2(config.temporal_downsample_factor...

[View in documentation](modular_emu3.py_docs.md)

### `temporal_dim`

Occurrences: 2

Context: ...rd(self, pixel_values: torch.LongTensor):         temporal_dim = pixel_values.shape[1]         pixel_values = pi...

[View in documentation](modular_emu3.py_docs.md)

### `temporal_down_blocks`

Occurrences: 2

Context: ...ride=1,             padding=1,         )          temporal_down_blocks = int(math.log2(config.temporal_downsample_factor...

[View in documentation](modular_emu3.py_docs.md)

### `temporal_downsample_factor`

Occurrences: 4

Context: ...      temporal_down_blocks = int(math.log2(config.temporal_downsample_factor))         self.time_conv = nn.ModuleList()       ...

[View in documentation](modular_emu3.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...lf.text_model = Emu3TextModel._from_config(config.text_config)         self.vqmodel = Emu3VQVAE(config.vq_confi...

[View in documentation](modular_emu3.py_docs.md)

### `text_model`

Occurrences: 14

Context: ...nedModel):     _checkpoint_conversion_mapping = {"text_model.model": "text_model"}      def __init__(self, con...

[View in documentation](modular_emu3.py_docs.md)

### `time_conv`

Occurrences: 6

Context: ...(config.temporal_downsample_factor))         self.time_conv = nn.ModuleList()         self.time_res_stack = n...

[View in documentation](modular_emu3.py_docs.md)

### `time_res_conv`

Occurrences: 4

Context: ...or _ in range(config.num_res_blocks):             time_res_conv = Emu3VQVAETemporalResnetBlock(                 i...

[View in documentation](modular_emu3.py_docs.md)

### `time_res_stack`

Occurrences: 6

Context: ...    self.time_conv = nn.ModuleList()         self.time_res_stack = nn.ModuleList()          for i in range(tempora...

[View in documentation](modular_emu3.py_docs.md)

### `torch`

Occurrences: 103

Context: ...operty from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_emu3.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modular_emu3.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modular_emu3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...     Example:          ```python         >>> from transformers import Emu3Processor, Emu3ForConditionalGeneratio...

[View in documentation](modular_emu3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t math from functools import cached_property from typing import Optional, Union  import torch import torch...

[View in documentation](modular_emu3.py_docs.md)

### `up_block`

Occurrences: 2

Context: ...k_in, quant_channels=quant_channels)         self.up_block = Emu3VQVAEUpBlock(config)          block_in = co...

[View in documentation](modular_emu3.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_emu3.py_docs.md)

### `vision_spatial_factor`

Occurrences: 5

Context: ...e = Emu3VQVAEVectorQuantizer(config)         self.vision_spatial_factor = 2 ** (len(config.channel_multiplier) - 1)      ...

[View in documentation](modular_emu3.py_docs.md)

### `vocab_map`

Occurrences: 8

Context: ...AN to BPE tokens.     """      def __init__(self, vocab_map):         self.vocab_map = vocab_map         self...

[View in documentation](modular_emu3.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...onfig.text_config.hidden_size, config.text_config.vocab_size, bias=False)          self.post_init()      def g...

[View in documentation](modular_emu3.py_docs.md)

### `vocabulary_map`

Occurrences: 1

Context: ...ulary_mapping = Emu3ImageVocabularyMapping(config.vocabulary_map)          # Initialize weights and apply final pr...

[View in documentation](modular_emu3.py_docs.md)

### `vocabulary_mapping`

Occurrences: 7

Context: ...qmodel = Emu3VQVAE(config.vq_config)         self.vocabulary_mapping = Emu3ImageVocabularyMapping(config.vocabulary_ma...

[View in documentation](modular_emu3.py_docs.md)

### `vq_config`

Occurrences: 1

Context: ...t_config)         self.vqmodel = Emu3VQVAE(config.vq_config)         self.vocabulary_mapping = Emu3ImageVocab...

[View in documentation](modular_emu3.py_docs.md)

### `vqmodel`

Occurrences: 9

Context: ...del._from_config(config.text_config)         self.vqmodel = Emu3VQVAE(config.vq_config)         self.vocabu...

[View in documentation](modular_emu3.py_docs.md)

