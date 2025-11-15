# Keywords: modular_dia.py

**File**: `src/transformers/models/dia/modular_dia.py`
**Keywords extracted**: 184

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_dia.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modular_dia.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modular_dia.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...yTorch Dia model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_dia.py_docs.md)

### `DenseGeneral`

Occurrences: 1

Context: ...nedModel):     """Transformer Decoder Stack using DenseGeneral."""      def __init__(self, config: DiaDecoderCon...

[View in documentation](modular_dia.py_docs.md)

### `DiaConfig`

Occurrences: 4

Context: ...hi3 import Phi3MLP from .configuration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from .generat...

[View in documentation](modular_dia.py_docs.md)

### `DiaCrossAttention`

Occurrences: 2

Context: ...f.head_dim, self.hidden_size, bias=False)   class DiaCrossAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_dia.py_docs.md)

### `DiaDecoder`

Occurrences: 2

Context: ...es, self_attn_weights, cross_attn_weights   class DiaDecoder(DiaPreTrainedModel):     """Transformer Decoder S...

[View in documentation](modular_dia.py_docs.md)

### `DiaDecoderConfig`

Occurrences: 6

Context: ...Phi3MLP from .configuration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from .generation_dia import Dia...

[View in documentation](modular_dia.py_docs.md)

### `DiaDecoderLayer`

Occurrences: 3

Context: ...ids"     _no_split_modules = ["DiaEncoderLayer", "DiaDecoderLayer"]   class DiaMultiChannelEmbedding(nn.Module):   ...

[View in documentation](modular_dia.py_docs.md)

### `DiaEncoder`

Occurrences: 2

Context: ...  return hidden_states, self_attn_weights   class DiaEncoder(DiaPreTrainedModel):     def __init__(self, confi...

[View in documentation](modular_dia.py_docs.md)

### `DiaEncoderConfig`

Occurrences: 4

Context: ...iguration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from .generation_dia import DiaGenerationMixin   ...

[View in documentation](modular_dia.py_docs.md)

### `DiaEncoderLayer`

Occurrences: 3

Context: ...nput_name = "input_ids"     _no_split_modules = ["DiaEncoderLayer", "DiaDecoderLayer"]   class DiaMultiChannelEmbed...

[View in documentation](modular_dia.py_docs.md)

### `DiaForConditionalGeneration`

Occurrences: 2

Context: ...er with a prediction head on top.     """ ) class DiaForConditionalGeneration(DiaPreTrainedModel, DiaGenerationMixin):     base...

[View in documentation](modular_dia.py_docs.md)

### `DiaGenerationMixin`

Occurrences: 2

Context: ...fig, DiaEncoderConfig from .generation_dia import DiaGenerationMixin   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](modular_dia.py_docs.md)

### `DiaMLP`

Occurrences: 3

Context: ...en_size)         return embeds.sum(dim=2)   class DiaMLP(Phi3MLP):     pass   class DiaRMSNorm(LlamaRMSNor...

[View in documentation](modular_dia.py_docs.md)

### `DiaModel`

Occurrences: 3

Context: ...without any specific head on top.     """ ) class DiaModel(DiaPreTrainedModel):     def __init__(self, confi...

[View in documentation](modular_dia.py_docs.md)

### `DiaMultiChannelEmbedding`

Occurrences: 2

Context: ... = ["DiaEncoderLayer", "DiaDecoderLayer"]   class DiaMultiChannelEmbedding(nn.Module):     """In order to efficiently comput...

[View in documentation](modular_dia.py_docs.md)

### `DiaPreTrainedModel`

Occurrences: 6

Context: ...ging.get_logger(__name__)   @auto_docstring class DiaPreTrainedModel(PreTrainedModel):     config: DiaConfig     base_...

[View in documentation](modular_dia.py_docs.md)

### `DiaProcessor`

Occurrences: 4

Context: ..._codebooks)`. Indices can be obtained using the [`DiaProcessor`]. See             [`DiaProcessor.__call__`] for ...

[View in documentation](modular_dia.py_docs.md)

### `DiaRMSNorm`

Occurrences: 8

Context: ...(dim=2)   class DiaMLP(Phi3MLP):     pass   class DiaRMSNorm(LlamaRMSNorm):     pass   class DiaRotaryEmbeddin...

[View in documentation](modular_dia.py_docs.md)

### `DiaRotaryEmbedding`

Occurrences: 3

Context: ... class DiaRMSNorm(LlamaRMSNorm):     pass   class DiaRotaryEmbedding(LlamaRotaryEmbedding):     pass   class DiaSelfAt...

[View in documentation](modular_dia.py_docs.md)

### `DiaSelfAttention`

Occurrences: 3

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class DiaSelfAttention(LlamaAttention):     """Multi-headed attention fr...

[View in documentation](modular_dia.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import DynamicCache, EncoderDecoderCache from ...masking_utils import...

[View in documentation](modular_dia.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 8

Context: ...port nn  from ...cache_utils import DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional...

[View in documentation](modular_dia.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_dia.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...ne,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional...

[View in documentation](modular_dia.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The Nari Labs and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_dia.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_dia.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...mport (     LlamaAttention,     LlamaRMSNorm,     LlamaRotaryEmbedding,     eager_attention_forward, ) from ..phi3.model...

[View in documentation](modular_dia.py_docs.md)

### `LongTensor`

Occurrences: 24

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_dia.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList(             [DiaEncoderLayer(config, layer_idx) ...

[View in documentation](modular_dia.py_docs.md)

### `Optional`

Occurrences: 50

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_dia.py_docs.md)

### `Phi3MLP`

Occurrences: 2

Context: ...ntion_forward, ) from ..phi3.modeling_phi3 import Phi3MLP from .configuration_dia import DiaConfig, DiaDeco...

[View in documentation](modular_dia.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_dia.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Dia model."""  from collections.abc import Callab...

[View in documentation](modular_dia.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modular_dia.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ne and encoder_outputs is None:             raise ValueError(                 "You should either provide text ...

[View in documentation](modular_dia.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...mbedding layer for all channels.     """      def __init__(self, config: DiaDecoderConfig):         super()....

[View in documentation](modular_dia.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modular_dia.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modular_dia.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_dia.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modular_dia.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ....num_heads)         self.scaling = 1         self.attention_dropout = 0.0         self.is_causal = is_causal         ...

[View in documentation](modular_dia.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_dia.py_docs.md)

### `attention_mask`

Occurrences: 30

Context: ...    cross_attention_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_dia.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_dia.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_dia.py_docs.md)

### `audio_codes`

Occurrences: 6

Context: ...= 3     We would have offsets = [0, 8, 16]     If audio_codes = [0, 1, 2, 3], [1, 3, 4, 7], [5, 6, 7, 8],     t...

[View in documentation](modular_dia.py_docs.md)

### `audio_logits`

Occurrences: 3

Context: ...es it necessary to prioritize channel dim         audio_logits = (             self.logits_dense(last_hidden_sta...

[View in documentation](modular_dia.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, is_torchdynamo_compiling, logg...

[View in documentation](modular_dia.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...Model(PreTrainedModel):     config: DiaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_dia.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length, num_codebooks)`):             T...

[View in documentation](modular_dia.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...ut_ids` are provided, it will create a tensor of `bos_token_id` with shape             `(batch_size, 1, num_code...

[View in documentation](modular_dia.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ...es: Optional[EncoderDecoderCache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_dia.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import DynamicCache, EncoderDecoderCache from ......

[View in documentation](modular_dia.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from ..llama.m...

[View in documentation](modular_dia.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...under the License. """PyTorch Dia model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_dia.py_docs.md)

### `configuration_dia`

Occurrences: 1

Context: ... ) from ..phi3.modeling_phi3 import Phi3MLP from .configuration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderCon...

[View in documentation](modular_dia.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ... EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modular_dia.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_dia.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...n(config, layer_idx, is_causal=True)         self.cross_attention = DiaCrossAttention(config, layer_idx)         se...

[View in documentation](modular_dia.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...tentions             key_states = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_sta...

[View in documentation](modular_dia.py_docs.md)

### `cross_attention_states`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         cross_attention_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_dia.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = past_key_values.cross_at...

[View in documentation](modular_dia.py_docs.md)

### `cross_attn_weights`

Occurrences: 2

Context: ....pre_ca_norm(hidden_states)         cross_states, cross_attn_weights = self.cross_attention(             normed_states...

[View in documentation](modular_dia.py_docs.md)

### `cross_head_dim`

Occurrences: 1

Context: ...um_key_value_heads         self.head_dim = config.cross_head_dim         self.scaling = 1         self.attention_d...

[View in documentation](modular_dia.py_docs.md)

### `cross_hidden_size`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.cross_hidden_size = config.cross_hidden_size         self.num_heads...

[View in documentation](modular_dia.py_docs.md)

### `cross_num_attention_heads`

Occurrences: 1

Context: ..._hidden_size         self.num_heads = self.config.cross_num_attention_heads         self.num_key_value_heads = self.config.cr...

[View in documentation](modular_dia.py_docs.md)

### `cross_num_key_value_heads`

Occurrences: 1

Context: ...ds         self.num_key_value_heads = self.config.cross_num_key_value_heads         self.num_key_value_groups = self.num_head...

[View in documentation](modular_dia.py_docs.md)

### `cross_shape`

Occurrences: 3

Context: ...shape = (*input_shape, -1, self.head_dim)         cross_shape = (*cross_attention_states.shape[:-1], -1, self.h...

[View in documentation](modular_dia.py_docs.md)

### `cross_states`

Occurrences: 2

Context: ..._states = self.pre_ca_norm(hidden_states)         cross_states, cross_attn_weights = self.cross_attention(      ...

[View in documentation](modular_dia.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The bare Dia model outputting raw hidden-...

[View in documentation](modular_dia.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...n_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modular_dia.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modular_dia.py_docs.md)

### `decoder_config`

Occurrences: 8

Context: ..._config)         self.decoder = DiaDecoder(config.decoder_config)         self.post_init()      def get_encoder(se...

[View in documentation](modular_dia.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modular_dia.py_docs.md)

### `decoder_input_ids`

Occurrences: 15

Context: ...ngth, num_codebooks)`):             The original `decoder_input_ids` in 3D shape to facilitate more efficient computa...

[View in documentation](modular_dia.py_docs.md)

### `decoder_outputs`

Occurrences: 6

Context: ...(bsz, channels, seq_len).transpose(1, 2)          decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modular_dia.py_docs.md)

### `decoder_position_ids`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_position_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_dia.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     eager_attention_forward, ) from ..phi3.modeling_phi3 import Phi3MLP from ...

[View in documentation](modular_dia.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...dx: int):         super().__init__()         self.embed_dim = config.hidden_size         self.self_attention ...

[View in documentation](modular_dia.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_dia.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modular_dia.py_docs.md)

### `encoder_config`

Occurrences: 1

Context: ...= config         self.encoder = DiaEncoder(config.encoder_config)         self.decoder = DiaDecoder(config.decoder...

[View in documentation](modular_dia.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modular_dia.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs[0],             encoder_hidden_st...

[View in documentation](modular_dia.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modular_dia.py_docs.md)

### `encoder_outputs`

Occurrences: 20

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[Union[BaseModelOutput, tuple]] = None, ...

[View in documentation](modular_dia.py_docs.md)

### `encoder_states`

Occurrences: 5

Context: ...idden_states, position_ids=position_ids)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modular_dia.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...ch.full(                 size=(bsz, 1, channels), fill_value=self.config.bos_token_id, device=self.device     ...

[View in documentation](modular_dia.py_docs.md)

### `forward`

Occurrences: 8

Context: ...er("offsets", offsets, persistent=False)      def forward(self, audio_codes: torch.Tensor) -> torch.Tensor:...

[View in documentation](modular_dia.py_docs.md)

### `generation_dia`

Occurrences: 1

Context: ...aConfig, DiaDecoderConfig, DiaEncoderConfig from .generation_dia import DiaGenerationMixin   logger = logging.get_...

[View in documentation](modular_dia.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modular_dia.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...decoder_config)         self.post_init()      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modular_dia.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._dia import DiaGenerationMixin   logger = logging.get_logger(__name__)   @auto_docstring class DiaPreTrainedMo...

[View in documentation](modular_dia.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modular_dia.py_docs.md)

### `head_dim`

Occurrences: 13

Context: ...um_heads // self.num_key_value_heads         self.head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](modular_dia.py_docs.md)

### `hidden_shape`

Occurrences: 2

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)         cross...

[View in documentation](modular_dia.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...g(config.vocab_size * config.num_channels, config.hidden_size)         self.hidden_size = config.hidden_size   ...

[View in documentation](modular_dia.py_docs.md)

### `hidden_states`

Occurrences: 48

Context: ...as=False)      def forward(         self,         hidden_states: torch.Tensor,         cross_attention_states: to...

[View in documentation](modular_dia.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modular_dia.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...n_compile_fullgraph = True     main_input_name = "input_ids"     _no_split_modules = ["DiaEncoderLayer", "Dia...

[View in documentation](modular_dia.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_dia.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ...EncoderConfig, DiaDecoderConfig], layer_idx: int, is_causal: bool = False):         nn.Module.__init__(self) ...

[View in documentation](modular_dia.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ... None else self.config.use_cache          if self.is_gradient_checkpointing and self.training:             if use_cache:     ...

[View in documentation](modular_dia.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ......utils import auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from ..llama.modeling_llama import (    ...

[View in documentation](modular_dia.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ates).view(hidden_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modular_dia.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...m_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modular_dia.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...        # reuse k,v, cross_attentions             key_states = past_key_values.cross_attention_cache.layers[se...

[View in documentation](modular_dia.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modular_dia.py_docs.md)

### `layer_idx`

Occurrences: 20

Context: ...onfig: Union[DiaEncoderConfig, DiaDecoderConfig], layer_idx: int, is_causal: bool = False):         nn.Module...

[View in documentation](modular_dia.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ... = encoder_states + (hidden_states,)              layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modular_dia.py_docs.md)

### `logits_dense`

Occurrences: 2

Context: ...e = config.decoder_config.vocab_size         self.logits_dense = nn.Linear(             config.decoder_config.hi...

[View in documentation](modular_dia.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=audio_logits, labels=labels, vocab_size=se...

[View in documentation](modular_dia.py_docs.md)

### `loss_type`

Occurrences: 1

Context: ...lf.vocab_size), bias=False         )         self.loss_type = "ForMaskedLM"          # Initialize weights and...

[View in documentation](modular_dia.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...attn = True     _can_compile_fullgraph = True     main_input_name = "input_ids"     _no_split_modules = ["DiaEncode...

[View in documentation](modular_dia.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modular_dia.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... import DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modular_dia.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ... position embeddings up to `config.decoder_config.max_position_embeddings`.              [What are position IDs?](../glossa...

[View in documentation](modular_dia.py_docs.md)

### `mlp_out`

Occurrences: 4

Context: ...states = self.post_sa_norm(hidden_states)         mlp_out = self.mlp(normed_states)         hidden_states =...

[View in documentation](modular_dia.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_dia.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_dia.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...e, is_torchdynamo_compiling, logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaRMSNorm,   ...

[View in documentation](modular_dia.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_dia.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_dia.py_docs.md)

### `norm_eps`

Occurrences: 7

Context: ..._norm = DiaRMSNorm(config.hidden_size, eps=config.norm_eps)         self.self_attention = DiaSelfAttention(c...

[View in documentation](modular_dia.py_docs.md)

### `normed_states`

Occurrences: 10

Context: ...ensor]]:         residual = hidden_states         normed_states = self.pre_sa_norm(hidden_states)         self_at...

[View in documentation](modular_dia.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ....hidden_size         self.num_heads = self.config.num_attention_heads         self.num_key_value_heads = self.config.nu...

[View in documentation](modular_dia.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...:     - num_embeds = 4     - vocab_size = 8     - num_channels = 3     We would have offsets = [0, 8, 16]     If...

[View in documentation](modular_dia.py_docs.md)

### `num_codebooks`

Occurrences: 12

Context: ...ngTensor` of shape `(batch_size, sequence_length, num_codebooks)`):             The original `decoder_input_ids` ...

[View in documentation](modular_dia.py_docs.md)

### `num_embeds`

Occurrences: 1

Context: ...embedding layer and an offset.     Example:     - num_embeds = 4     - vocab_size = 8     - num_channels = 3  ...

[View in documentation](modular_dia.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = self.config.num_attention_heads         self.nu...

[View in documentation](modular_dia.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = DiaRMSNorm(config...

[View in documentation](modular_dia.py_docs.md)

### `num_key_value_groups`

Occurrences: 2

Context: ...um_key_value_heads or self.num_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modular_dia.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ds = self.config.num_attention_heads         self.num_key_value_heads = self.config.num_key_value_heads or self.num_hea...

[View in documentation](modular_dia.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modular_dia.py_docs.md)

### `output_attentions`

Occurrences: 19

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         output_hidden_st...

[View in documentation](modular_dia.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         **kwargs: Unpack...

[View in documentation](modular_dia.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...rationMixin):     base_model_prefix = "model"     output_modalities = "audio"      def __init__(self, config: DiaConf...

[View in documentation](modular_dia.py_docs.md)

### `past_key_values`

Occurrences: 34

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[EncoderDecoderCache] = None,         **...

[View in documentation](modular_dia.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ..._size, seq_length = input_ids.size()[:-1]         past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_dia.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_dia.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...on the fly to reduce preparation overhead         position_ids = torch.arange(input_ids.shape[-1], device=input_...

[View in documentation](modular_dia.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... = DiaDecoder(config.decoder_config)         self.post_init()      def get_encoder(self):         return self...

[View in documentation](modular_dia.py_docs.md)

### `post_sa_norm`

Occurrences: 2

Context: ...(config, layer_idx, is_causal=False)         self.post_sa_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modular_dia.py_docs.md)

### `pre_ca_norm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.pre_ca_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modular_dia.py_docs.md)

### `pre_mlp_norm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.pre_mlp_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modular_dia.py_docs.md)

### `pre_sa_norm`

Occurrences: 4

Context: ...dx: int):         super().__init__()         self.pre_sa_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modular_dia.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_dia.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...         self.is_causal = is_causal          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modular_dia.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...on_states.shape[:-1], -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_dia.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...ch.long) * config.vocab_size  # (C,)         self.register_buffer("offsets", offsets, persistent=False)      def fo...

[View in documentation](modular_dia.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...ig.hidden_size, eps=config.norm_eps)         self.rotary_emb = DiaRotaryEmbedding(config=config)      @auto_do...

[View in documentation](modular_dia.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...ig.hidden_size, eps=config.norm_eps)         self.self_attention = DiaSelfAttention(config, layer_idx, is_causal=F...

[View in documentation](modular_dia.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...e):             self_attn_cache = self_attn_cache.self_attention_cache          residual = hidden_states         normed_...

[View in documentation](modular_dia.py_docs.md)

### `self_attn_cache`

Occurrences: 5

Context: ...l[torch.Tensor], Optional[torch.Tensor]]:         self_attn_cache = past_key_values         if isinstance(self_attn...

[View in documentation](modular_dia.py_docs.md)

### `self_attn_output`

Occurrences: 4

Context: ..._states = self.pre_sa_norm(hidden_states)         self_attn_output, self_attn_weights = self.self_attention(        ...

[View in documentation](modular_dia.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ..._sa_norm(hidden_states)         self_attn_output, self_attn_weights = self.self_attention(             normed_states,...

[View in documentation](modular_dia.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ... tokens if nothing has been provided         bsz, seq_len, channels = (encoder_outputs[0].shape[0], -1, sel...

[View in documentation](modular_dia.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...ssary#input-ids)         """          batch_size, seq_length = input_ids.size()[:-1]         past_key_values_l...

[View in documentation](modular_dia.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length, num_codebooks)`):             The original `deco...

[View in documentation](modular_dia.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: DiaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_dia.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ongTensor` of shape `(batch_size * num_codebooks, target_sequence_length)         or (batch_size, target_sequence_length, ...

[View in documentation](modular_dia.py_docs.md)

### `torch`

Occurrences: 59

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_dia.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_dia.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ...es: Optional[EncoderDecoderCache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_dia.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modular_dia.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...ion_cache.layers[self.layer_idx].keys             value_states = past_key_values.cross_attention_cache.layers[se...

[View in documentation](modular_dia.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...n offset.     Example:     - num_embeds = 4     - vocab_size = 8     - num_channels = 3     We would have offs...

[View in documentation](modular_dia.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modular_dia.py_docs.md)

